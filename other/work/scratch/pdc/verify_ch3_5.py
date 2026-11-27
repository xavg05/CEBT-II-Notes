"""Numerical verification for PDC chapters 3-5 notes (PDC-23 onward).

Every number quoted in the notes is produced here. Run with numpy/scipy available:
    python other/work/scratch/pdc/verify_ch3_5.py
Writes numerical-verification-ch3-5.json beside this script.
"""
import json, cmath, math
from pathlib import Path
import numpy as np
from scipy.optimize import brentq

R = {}
def rec(key, value):
    R[key] = value
    return value

# ---------------------------------------------------------------- three tanks
Kp, Kd, tau = 0.038, 0.98, 5.0
def char_poly_P(Kc):
    # 125 s^3 + 75 s^2 + 15 s + (1 + 0.038 Kc)  from (5s+1)^3 + 0.038 Kc
    return [125, 75, 15, 1 + Kp * Kc]
rec('three_tank_expand', list(np.poly1d([5, 1]) ** 3))
wu = math.sqrt(3) / 5
Ku = (75 * wu**2 - 1) / Kp
rec('three_tank_wu', wu); rec('three_tank_Ku', Ku); rec('three_tank_Pu', 2 * math.pi / wu)
roots = {}
for Kc in [125, 150, 210.5, 250, Ku]:
    r = np.roots(char_poly_P(Kc))
    roots[str(Kc)] = sorted([[round(z.real, 4), round(z.imag, 4)] for z in r])
rec('three_tank_roots', roots)
# decay per cycle of the dominant pair: exp(2*pi*Re/|Im|)
dec = {}
for Kc in [125, 150, 250]:
    r = [z for z in np.roots(char_poly_P(Kc)) if z.imag > 0][0]
    dec[str(Kc)] = {'period_min': 2 * math.pi / r.imag, 'amplitude_ratio_per_cycle': math.exp(2 * math.pi * r.real / r.imag)}
rec('three_tank_dominant_pairs', dec)
# P-control offsets: regulator dx_B = 1 % (2->3 %); x3 final = 4 + 0.98/(1+0.038Kc)
offs = {}
for Kc in [0, 10, 50, 100, 125, 150, 210.5]:
    x3 = 0.98 / (1 + Kp * Kc)
    offs[str(Kc)] = {'x3_final_%': 4 + x3, 'valve_final_%open': 50 - Kc * x3}
rec('three_tank_P_offsets', offs)
rec('three_tank_servo_offset_Kc50_per_unit_sp', 1 / (1 + Kp * 50))
# PI: steady valve for regulator, exact rejection: 0.038 v' = -0.98 * 1
rec('three_tank_PI_valve_final', 50 - 0.98 / Kp)
rec('three_tank_PI_servo_valve_final', 50 + 1 / Kp)

# Simulation of the three-tank loop (P, PI, PID with derivative on error or on measurement)
def sim_three_tank(Kc, tauI=None, tauD=0.0, dB=1.0, dsp=0.0, t_end=200.0, dt=0.002, deriv_on='error', t0=10.0):
    # states: x1, x2, x3 deviations; tau x_i' = x_{i-1} - x_i with input u = 0.98 dB + 0.038 v' into tank 1
    x = np.zeros(3); integ = 0.0; out_t = []; out_y = []; out_v = []
    prev_e = 0.0; prev_y = 0.0
    n = int(t_end / dt)
    for k in range(n + 1):
        t = k * dt
        sp = dsp if t >= t0 else 0.0
        d = dB if t >= t0 else 0.0
        y = x[2]; e = sp - y
        if k == 0: prev_e, prev_y = e, y
        de = (e - prev_e) / dt; dy = (y - prev_y) / dt
        v = Kc * (e + (integ / tauI if tauI else 0.0) + tauD * (de if deriv_on == 'error' else -dy))
        if k % int(0.5 / dt) == 0:
            out_t.append(t); out_y.append(4 + y); out_v.append(50 + v)
        u = Kd * d + Kp * v
        dx = np.array([u - x[0], x[0] - x[1], x[1] - x[2]]) / tau
        x = x + dt * dx; integ += dt * e; prev_e, prev_y = e, y
    return np.array(out_t), np.array(out_y), np.array(out_v)

sims = {}
for Kc in [0, 10, 50, 100]:
    t, y, v = sim_three_tank(Kc, dB=1.0, t_end=100)
    sims[f'P{Kc}'] = {'y_end': float(y[-1]), 'v_end': float(v[-1]), 'y_max': float(y.max())}
for tauI in [50, 20, 10, 7.5]:
    t, y, v = sim_three_tank(50, tauI=tauI, dB=1.0)
    sims[f'PI_reg_{tauI}'] = {'y_max': float(y.max()), 't_at_max': float(t[y.argmax()]), 'y_end': float(y[-1]), 'v_end': float(v[-1]), 'v_min': float(v.min())}
    t, y, v = sim_three_tank(50, tauI=tauI, dB=0.0, dsp=1.0)
    sims[f'PI_servo_{tauI}'] = {'y_max': float(y.max()), 'v_max': float(v.max()), 'y_end': float(y[-1]), 'v_end': float(v[-1])}
for tauD in [0, 5, 10, 20]:
    t, y, v = sim_three_tank(50, tauI=7.5, tauD=tauD, dB=1.0)
    sims[f'PID_reg_tauD{tauD}'] = {'y_max': float(y.max()), 'y_end': float(y[-1]), 'v_min': float(v.min())}
rec('three_tank_simulations', sims)
# derivative kick: the ideal derivative of a setpoint step is an impulse; on a sampled controller the spike height is Kc*tauD*dsp/dt
rec('derivative_kick_spike_example', {'Kc': 50, 'tauD': 5, 'dsp': 0.5, 'dt_min': 1/60, 'spike_%open': 50 * 5 * 0.5 / (1/60)})

# PI characteristic equation coefficients: (5s+1)^3 s + 0.038 Kc (s + 1/tauI)
rec('three_tank_PI_char_coeffs_Kc50_tauI7.5', [125, 75, 15, 1 + Kp * 50, Kp * 50 / 7.5])
rec('three_tank_PI_roots_Kc50_tauI7.5', sorted([[round(z.real, 4), round(z.imag, 4)] for z in np.roots([125, 75, 15, 1 + Kp * 50, Kp * 50 / 7.5])]))
for tauI in [50, 20, 10, 7.5]:
    r = np.roots([125, 75, 15, 1 + Kp * 50, Kp * 50 / tauI])
    R.setdefault('three_tank_PI_max_real_part', {})[str(tauI)] = float(max(z.real for z in r))
# PID with derivative: Gc = Kc(1 + 1/(tauI s) + tauD s) => s(5s+1)^3 + 0.038Kc(tauD s^2 + s + 1/tauI)
for tauD in [0, 5, 10, 20]:
    r = np.roots([125, 75, 15 + Kp * 50 * tauD, 1 + Kp * 50, Kp * 50 / 7.5])
    R.setdefault('three_tank_PID_max_real_part', {})[str(tauD)] = float(max(z.real for z in r))

# ---------------------------------------------------------------- units, PB
Kc_dimless = 1.0 * (120 / 100) * (100 / 40)
rec('heater_Kc_dimensionless', Kc_dimless); rec('heater_PB', 100 / Kc_dimless)

# ---------------------------------------------------------------- frequency response
w = 0.2
G = 10 * cmath.exp(-2j * w) / ((10j * w + 1) * (5j * w + 1))
phi = -2 * w - math.atan(10 * w) - math.atan(5 * w)
rec('fr_example_AR', abs(G)); rec('fr_example_phi_rad', phi); rec('fr_example_cmath_phase', cmath.phase(G))
rec('fr_example_time_lag_min', -phi / w)
# tank inlet sine 20-40 C: amplitude 10 C, outlet amplitude 10/sqrt(1+(w tau)^2)
for wt in [0.1, 1, 10]:
    R.setdefault('tank_outlet_amplitude_C', {})[str(wt)] = 10 / math.sqrt(1 + wt**2)
# integrator subtlety: G = 1/s, input sin(wt) -> y = (1 - cos wt)/w: mean 1/w
rec('integrator_sine_mean_offset_note', '(1-cos wt)/w')
# second-order resonance peak for zeta=0.2: AR_max/K = 1/(2 zeta sqrt(1-zeta^2)) at wT = sqrt(1-2zeta^2)
z = 0.2
rec('second_order_peak_zeta0.2', {'wT': math.sqrt(1 - 2 * z**2), 'AR_over_K': 1 / (2 * z * math.sqrt(1 - z**2))})
rec('second_order_no_peak_threshold_zeta', 1 / math.sqrt(2))

# ---------------------------------------------------------------- Bode criterion three tanks
rec('bode_three_tank_ARoverKc_at_wc', 0.038 / (25 * wu**2 + 1) ** 1.5)
rec('bode_three_tank_phase_at_0.1', -3 * math.degrees(math.atan(0.5)))

# ---------------------------------------------------------------- margins example (PI on 0.01 e^{-2s}/((0.3s+1)(0.2s+1)))
def GOL_margin(w, Kc=3.0, tauI=0.8):
    return Kc * (1 + 1 / (tauI * 1j * w)) * 0.01 * cmath.exp(-2j * w) / ((0.3j * w + 1) * (0.2j * w + 1))
def phase_margin_ex(w):
    return -math.atan(1 / (0.8 * w)) - math.atan(0.3 * w) - math.atan(0.2 * w) - 2 * w
wc_m = brentq(lambda w: phase_margin_ex(w) + math.pi, 0.1, 3)
rec('margin_example_wc', wc_m); rec('margin_example_AR_at_wc', abs(GOL_margin(wc_m)))
# magnitude crossing |GOL| = 1
mags = {str(w): abs(GOL_margin(w)) for w in [0.01, 0.02, 0.0391, 0.1, 0.391]}
rec('margin_example_mag_samples', mags)
wca = brentq(lambda w: abs(GOL_margin(w)) - 1, 1e-3, 5)
rec('margin_example_wCA', wca); rec('margin_example_phase_at_wCA', phase_margin_ex(wca))
rec('margin_example_PM_deg', math.degrees(math.pi + phase_margin_ex(wca)))
# what the source values imply: at w = 0.391 the magnitude is
rec('margin_example_mag_at_0.391', abs(GOL_margin(0.391)))
rec('margin_example_phase_at_0.391', phase_margin_ex(0.391))
# Kc needed for AR=0.5 at w=0.876
rec('margin_example_Kc_for_GM2', 3 * 0.5 / abs(GOL_margin(wc_m)))
# variant with gain 1.0 instead of 0.01 (possible intended process gain)
def GOL_var(w, K=1.0):
    return 3 * (1 + 1 / (0.8j * w)) * K * cmath.exp(-2j * w) / ((0.3j * w + 1) * (0.2j * w + 1))
rec('margin_variant_K1_AR_at_wc', abs(GOL_var(wc_m)))
try:
    wca_v = brentq(lambda w: abs(GOL_var(w)) - 1, 1e-3, 50)
    rec('margin_variant_K1_wCA', wca_v); rec('margin_variant_K1_phase', phase_margin_ex(wca_v))
except Exception as e:
    rec('margin_variant_K1_wCA', str(e))
for K in [0.05, 0.1, 0.167, 0.2]:
    R.setdefault('margin_variant_AR_at_wc', {})[str(K)] = abs(GOL_var(wc_m, K))

# ---------------------------------------------------------------- ZN example p29
f = lambda w: -3 * w - math.atan(5 * w) - math.atan(2 * w) + math.pi
wc_zn = brentq(f, 0.05, 2)
Gzn = 1 / (math.sqrt(25 * wc_zn**2 + 1) * math.sqrt(4 * wc_zn**2 + 1))
rec('zn_example', {'wc': wc_zn, 'Pu': 2 * math.pi / wc_zn, 'AR': Gzn, 'Ku': 1 / Gzn,
                   'PI_Kc': 1 / Gzn / 2.2, 'PI_tauI': 2 * math.pi / wc_zn / 1.2,
                   'PID_Kc': 1 / Gzn / 1.7, 'PID_tauI': 2 * math.pi / wc_zn / 2, 'PID_tauD': 2 * math.pi / wc_zn / 8})
rec('zn_three_tank', {'PI_Kc': Ku / 2.2, 'PI_tauI': 2 * math.pi / wu / 1.2, 'P_Kc': Ku / 2,
                      'PID_Kc': Ku / 1.7, 'PID_tauI': 2 * math.pi / wu / 2, 'PID_tauD': 2 * math.pi / wu / 8})
# closed-loop roots with ZN PI on three tanks: s(5s+1)^3 + 0.038 Kc (s + 1/tauI)
KcZ, tIZ = Ku / 2.2, 2 * math.pi / wu / 1.2
rz = np.roots([125, 75, 15, 1 + Kp * KcZ, Kp * KcZ / tIZ])
pair = [z for z in rz if z.imag > 1e-9]
rec('zn_three_tank_PI_roots', sorted([[round(z.real, 4), round(z.imag, 4)] for z in rz]))
dom = max(pair, key=lambda z: z.real)
rec('zn_three_tank_PI_decay_ratio', math.exp(2 * math.pi * dom.real / dom.imag))
t, y, v = sim_three_tank(KcZ, tauI=tIZ, dB=1.0, t_end=200)
peaks = [(t[i], y[i]) for i in range(1, len(y) - 1) if y[i] > y[i - 1] and y[i] >= y[i + 1] and y[i] > 4.001]
rec('zn_three_tank_PI_sim_peaks', peaks[:4])
if len(peaks) >= 2:
    rec('zn_three_tank_PI_sim_decay_ratio', (peaks[1][1] - 4) / (peaks[0][1] - 4))
# P-only ZN on three tanks: GM = 2 check
rec('zn_three_tank_P_GM', Ku / (Ku / 2))

# ---------------------------------------------------------------- reaction curves and Cohen-Coon
def step_response_fopdt_cascade(t, lags, delay, gain=1.0):
    # exact step response of gain * e^{-delay s} / prod(tau_i s + 1) for distinct or repeated lags (numerical via ODE)
    y = np.zeros_like(t)
    dt = t[1] - t[0]
    x = np.zeros(len(lags))
    for k in range(1, len(t)):
        u = gain if t[k] >= delay else 0.0
        inp = u
        for i, tl in enumerate(lags):
            # RK-free exact discretisation for a lag with piecewise-constant input
            a = math.exp(-dt / tl)
            x[i] = a * x[i] + (1 - a) * inp
            inp = x[i]
        y[k] = x[-1]
    return y

def inflexion_tangent(t, y):
    dy = np.gradient(y, t)
    i = int(np.argmax(dy))
    slope = dy[i]; K = y[-1]
    td = t[i] - y[i] / slope
    tau_ = K / slope
    return {'K': float(K), 't_inflexion': float(t[i]), 'y_inflexion': float(y[i]), 'slope': float(slope), 'td': float(td), 'tau': float(tau_)}

def cohen_coon(K, tau_, td):
    return {'P_Kc': (1 / K) * (1 / 3 + tau_ / td),
            'PI_Kc': (1 / K) * (1 / 12 + 0.9 * tau_ / td), 'PI_tauI': td * (30 * tau_ + 3 * td) / (9 * tau_ + 20 * td),
            'PID_Kc': (1 / K) * (1 / 4 + 4 * tau_ / (3 * td)), 'PID_tauI': td * (32 * tau_ + 6 * td) / (13 * tau_ + 8 * td),
            'PID_tauD': td * 4 * tau_ / (11 * tau_ + 2 * td)}

t = np.linspace(0, 60, 60001)
y = step_response_fopdt_cascade(t, [5, 2], 3)
it = inflexion_tangent(t, y)
rec('cc_example_tangent', it); rec('cc_example_settings', cohen_coon(it['K'], it['tau'], it['td']))
# check analytical inflexion for 1/((5s+1)(2s+1)) after delay 3: y = 1 - (5 e^{-t/5} - 2 e^{-t/2})/3, y'' = 0
ta = brentq(lambda s: -(1 / 15) * math.exp(-s / 5) + (1 / 6) * math.exp(-s / 2), 0.1, 20)
rec('cc_example_analytic_inflexion_after_delay', ta)
# PI closed-loop check: margins with CC and ZN PI settings on the true process
def GOL_true(w, Kc, tI):
    return Kc * (1 + 1 / (tI * 1j * w)) * cmath.exp(-3j * w) / ((5j * w + 1) * (2j * w + 1))
def margins(Gf):
    ph = lambda w: cmath.phase(Gf(w))
    ws = np.logspace(-3, 1.5, 200000)
    G_ = np.array([Gf(w) for w in ws])
    unwrapped = np.unwrap(np.angle(G_))
    i = np.where(unwrapped < -math.pi)[0][0]
    wcx = ws[i]
    gm = 1 / abs(G_[i])
    j = np.where(np.abs(G_) < 1)[0][0]
    pm = math.degrees(math.pi + unwrapped[j])
    return {'w180': float(wcx), 'GM': float(gm), 'w_gc': float(ws[j]), 'PM_deg': float(pm)}
cc = R['cc_example_settings']; zn = R['zn_example']
rec('cc_example_margins_CC_PI', margins(lambda w: GOL_true(w, cc['PI_Kc'], cc['PI_tauI'])))
rec('cc_example_margins_ZN_PI', margins(lambda w: GOL_true(w, zn['PI_Kc'], zn['PI_tauI'])))
# three-tank reaction curve: valve 50->60 %: 0.038*10/(5s+1)^3
t3 = np.linspace(0, 150, 150001)
y3 = step_response_fopdt_cascade(t3, [5, 5, 5], 0.0, gain=0.038 * 10)
it3 = inflexion_tangent(t3, y3)
rec('cc_three_tank_tangent_raw', it3)
K3 = it3['K'] / 10  # % per % open
cc3 = cohen_coon(K3, it3['tau'], it3['td'])
rec('cc_three_tank_K_per_%open', K3); rec('cc_three_tank_settings', cc3)
# analytic inflexion of (5s+1)^-3 step: y'' = 0 at t = 2 tau = 10 min; y(10) = 1 - e^{-2}(1+2+2) ; slope = t^2/(2 tau^3) e^{-t/tau}
ti = 10.0
y_i = 1 - math.exp(-2) * (1 + 2 + 2)
sl = ti**2 / (2 * 5**3) * math.exp(-2)
rec('cc_three_tank_analytic', {'t_infl': ti, 'y_infl_frac': y_i, 'slope_frac_per_min': sl, 'td': ti - y_i / sl, 'tau': 1 / sl})
def GOL3(w, Kc, tI):
    return Kc * (1 + 1 / (tI * 1j * w)) * 0.038 / (5j * w + 1) ** 3
rec('cc_three_tank_margins_CC_PI', margins(lambda w: GOL3(w, cc3['PI_Kc'], cc3['PI_tauI'])))
rec('cc_three_tank_margins_ZN_PI', margins(lambda w: GOL3(w, Ku / 2.2, 2 * math.pi / wu / 1.2)))
# closed-loop roots with CC PI on three tanks
rcc = np.roots([125, 75, 15, 1 + Kp * cc3['PI_Kc'], Kp * cc3['PI_Kc'] / cc3['PI_tauI']])
rec('cc_three_tank_PI_roots', sorted([[round(z.real, 4), round(z.imag, 4)] for z in rcc]))
# FOPDT approximation quality: AR and phase at w180 of approximation vs true for three tanks
def fopdt(w, K, tau_, td):
    return K * cmath.exp(-1j * w * td) / (1j * w * tau_ + 1)
rec('cc_three_tank_fopdt_ultimate', (lambda: (lambda w180: {'w180': w180, 'Ku_fopdt': 1 / abs(fopdt(w180, K3, it3['tau'], it3['td']))})(
    brentq(lambda w: -w * it3['td'] - math.atan(w * it3['tau']) + math.pi, 0.01, 2)))())

# ---------------------------------------------------------------- performance criteria for a reference response
z = 0.215; wn = 1.0  # quarter decay second-order: decay ratio = exp(-4 pi zeta / sqrt(1-zeta^2)) ... overshoot^2
qd = brentq(lambda z: math.exp(-2 * math.pi * z / math.sqrt(1 - z**2)) - 0.25, 0.01, 0.9)
rec('quarter_decay_zeta', qd); rec('quarter_decay_overshoot', math.exp(-math.pi * qd / math.sqrt(1 - qd**2)))

# ---------------------------------------------------------------- valve characteristics
for Rg in [20, 50]:
    R.setdefault('equal_percentage_flow_fraction', {})[str(Rg)] = {str(v): Rg ** (v - 1) for v in [0, 0.5, 0.8, 1.0]}


# ---------------------------------------------------------------- margins example corrected gain 0.1
def GOL_m(w): return GOL_var(w, 0.1)
wca01 = brentq(lambda w: abs(GOL_m(w)) - 1, 0.05, 5)
rec('margin_K0.1', {'wc': wc_m, 'AR_at_wc': abs(GOL_m(wc_m)), 'GM': 1 / abs(GOL_m(wc_m)), 'wCA': wca01,
                    'phase_at_wCA': phase_margin_ex(wca01), 'PM_rad': math.pi + phase_margin_ex(wca01),
                    'PM_deg': math.degrees(math.pi + phase_margin_ex(wca01))})

# ---------------------------------------------------------------- cascade example (chapter 4)
wII = brentq(lambda w: -0.2 * w - math.atan(w) + math.pi, 1, 20)
KuII = math.sqrt(wII**2 + 1)
KcII = KuII / 2
rec('cascade_secondary', {'wc': wII, 'Ku': KuII, 'KcII': KcII, 'Kc_used': 4.25})
def nichols(AO, phiO):
    z = AO * cmath.exp(1j * phiO); c = z / (1 + z)
    return abs(c), cmath.phase(c)
def nichols_formula(AO, phiO):
    Ac = AO / math.sqrt(1 + 2 * AO * math.cos(phiO) + AO**2)
    phic = math.atan2(math.sin(phiO), AO + math.cos(phiO))
    return Ac, phic
tab = []
for w in [0.5, 0.6, 0.7, 0.8]:
    phiO = -0.2 * w - math.atan(w); AO = 4.25 / math.sqrt(w**2 + 1)
    Ac, phic = nichols(AO, phiO); Acf, phicf = nichols_formula(AO, phiO)
    assert abs(Ac - Acf) < 1e-12 and abs(phic - phicf) < 1e-12
    phiI = phic - 2 * w - math.atan(10 * w)
    tab.append({'w': w, 'phiO_deg': math.degrees(phiO), 'AO': AO, 'phic_deg': math.degrees(phic), 'Ac': Ac,
                'phiI_deg': math.degrees(phiI), 'ARI_over_KcI': Ac / math.sqrt(100 * w**2 + 1)})
rec('cascade_primary_table', tab)
def inner(w, KcII=4.25):
    G = KcII * cmath.exp(-0.2j * w) / (1j * w + 1)
    return G / (1 + G)
def primary_open(w): return inner(w) * cmath.exp(-2j * w) / (10j * w + 1)
ws = np.linspace(0.3, 1.2, 900001)
ph = np.unwrap(np.angle([primary_open(w) for w in ws]))
i = int(np.where(ph < -math.pi)[0][0])
wcI = ws[i]; ARI = abs(primary_open(wcI))
KuI = 1 / ARI; PuI = 2 * math.pi / wcI
rec('cascade_primary', {'wc': wcI, 'ARI_over_KcI': ARI, 'Ku': KuI, 'Pu': PuI,
                        'ZN_PID': {'Kc': KuI / 1.7, 'tauI': PuI / 2, 'tauD': PuI / 8}})
# without cascade: single loop on the whole path G = e^{-2.2 s}/((s+1)(10s+1))
wcS = brentq(lambda w: -2.2 * w - math.atan(w) - math.atan(10 * w) + math.pi, 0.1, 3)
ARS = 1 / (math.sqrt(wcS**2 + 1) * math.sqrt(100 * wcS**2 + 1))
rec('cascade_comparison_single_loop', {'wc': wcS, 'Ku': 1 / ARS, 'Pu': 2 * math.pi / wcS})
# inner closed-loop steady gain with P control (offset in secondary)
rec('cascade_inner_steady_gain', 4.25 / (1 + 4.25))

# ---------------------------------------------------------------- feedforward examples
rec('ff_dynamic', {'KFF': -1 / 2, 'tFF': 5 - 2, 'lead': 20, 'lag': 10})
# static FF example: closed-loop responses
tt = np.linspace(0, 50, 50001)
yff = np.exp(-tt / 10) - np.exp(-3 * tt / 20)
yfb = 1 / 3 + np.exp(-tt / 10) - (4 / 3) * np.exp(-3 * tt / 20)
rec('ff_static_peaks', {'with_FF_max': float(yff.max()), 't_max_FF': float(tt[yff.argmax()]),
                        'FB_only_max': float(yfb.max()), 't_max_FB': float(tt[yfb.argmax()]), 'FB_at_50': float(yfb[-1])})
# symbolic check of partial fractions by evaluating at sample s
for s_ in [0.37, 1.3, 2.9]:
    lhs = (20 * s_ + 1) / (s_ * (10 * s_ + 1) * (20 * s_ + 3)); rhs = 1 / (3 * s_) + 10 / (10 * s_ + 1) - (4 / 3) * 20 / (20 * s_ + 3)
    assert abs(lhs - rhs) < 1e-12
    lhs = 10 / ((10 * s_ + 1) * (20 * s_ + 3)); rhs = 10 / (10 * s_ + 1) - 20 / (20 * s_ + 3)
    assert abs(lhs - rhs) < 1e-12
    lhs = -0.5 * 2 / (20 * s_ + 1) + 1 / (10 * s_ + 1); rhs = 10 * s_ / ((10 * s_ + 1) * (20 * s_ + 1))
    assert abs(lhs - rhs) < 1e-12
rec('ff_partial_fractions_checked', True)
# analytic peak times
tpk_ff = math.log((3 / 20) / (1 / 10)) / (3 / 20 - 1 / 10)
rec('ff_static_peak_time_analytic', tpk_ff)

# ---------------------------------------------------------------- level control
rec('level_PI_damping', 'zeta = (1/2) sqrt(Kc tauI / A)')
# example numbers for illustration A = 2 m2, Kc = 0.5 m2/min, tauI = 4 min
A, Kc, tI = 2.0, 0.5, 4.0
rts = np.roots([A, Kc, Kc / tI])
rec('level_PI_example_roots', [[float(z.real), float(z.imag)] for z in rts])
rec('level_PI_example_zeta', 0.5 * math.sqrt(Kc * tI / A))
rec('level_P_example', {'time_constant_min': A / Kc, 'offset_per_unit_flow_step': 1 / Kc})
# averaging level control: P controller with max level deviation dh_max for a flow step dq: Kc = dq/dh_max
rec('averaging_level_example', {'dq_m3_per_min': 0.2, 'dh_max_m': 0.5, 'Kc_m2_per_min': 0.2 / 0.5, 'A_m2': 2.0, 'tau_min': 2.0 / (0.2 / 0.5)})

# ---------------------------------------------------------------- pH
def pH(r, MA=0.1, MB=1.0, Kw=1e-14):
    z = (r * MB - MA) / (1 + r)
    H = 0.5 * (-z + math.sqrt(z * z + 4 * Kw))
    return -math.log10(H)
pts = {str(r): pH(r) for r in [0.0, 0.05, 0.09, 0.099, 0.1, 0.101, 0.11, 0.15, 0.2]}
rec('pH_curve', pts)
def gain(r, h=1e-7): return (pH(r + h) - pH(r - h)) / (2 * h)
rec('pH_local_gain_dpH_dr', {str(r): gain(r) for r in [0.05, 0.09, 0.099, 0.1, 0.101, 0.11, 0.15]})
rec('pH_gain_ratio_neutral_vs_0.05', gain(0.1) / gain(0.05))

# ---------------------------------------------------------------- RGA
def rga(K):
    K = np.array(K, float); return K * np.linalg.inv(K).T
Kd_ = [[0.5, -0.07], [0.04, -0.2]]
L = rga(Kd_)
rec('rga_distillation', {'det': float(np.linalg.det(Kd_)), 'Lambda': L.tolist(), 'closed_loop_gain_xD_FR': 0.5 - (-0.07 * 0.04) / (-0.2)})
rec('rga_2x2_example', rga([[2, 4], [1, 3]]).tolist())
H = [[0.931, 0.150, 0.080, -0.164], [-0.011, -0.429, 0.286, 1.154], [-0.135, 3.314, -0.270, -1.910], [0.215, -2.03, 0.900, 1.919]]
Hn = np.array(H)
rec('rga_hydrocracker_row_sums', Hn.sum(1).tolist()); rec('rga_hydrocracker_col_sums', Hn.sum(0).tolist())
from itertools import permutations
best = []
for perm in permutations(range(4)):
    vals = [H[i][perm[i]] for i in range(4)]
    if min(vals) > 0:
        best.append((perm, vals, sum(abs(v - 1) for v in vals)))
best.sort(key=lambda x: x[2])
rec('rga_hydrocracker_positive_pairings', [[list(b[0]), b[1], b[2]] for b in best])

Path(__file__).with_name('numerical-verification-ch4.json').write_text(json.dumps({k: R[k] for k in R if k.startswith(('margin_K0.1','cascade','ff_','level','averaging','pH','rga'))}, indent=1, default=float))

Path(__file__).with_name('numerical-verification-ch3.json').write_text(json.dumps(R, indent=1, default=float))
print(json.dumps(R, indent=1, default=float))

# ---------------------------------------------------------------- extra checks used in PDC-31, 39, 51
R2 = {}
m = R['margin_K0.1']
R2['PM_delay_tolerance_min'] = m['PM_rad'] / m['wCA']
w = R['cascade_primary']['wc']
R2['inner_open_path_phase_deg_at_primary_wc'] = math.degrees(-0.2 * w - math.atan(w))
R2['inner_closed_phase_deg_at_primary_wc'] = math.degrees(cmath.phase(inner(w)))
R2['inner_closed_gain_at_primary_wc'] = abs(inner(w))
# heat exchanger outlet temperature vs process flow: T = Ts - (Ts - Tin) exp(-UA/(m cp)), U ~ m^0.8
Ts, Tin, NTU0 = 150.0, 20.0, 1.5
def Tout(mr, n):  # mr = m/m0, n exponent of U on flow
    return Ts - (Ts - Tin) * math.exp(-NTU0 * mr ** (n - 1))
h = 1e-6
R2['exchanger_dT_dlnm_fixedU'] = (Tout(1 + h, 0) - Tout(1 - h, 0)) / (2 * h)
R2['exchanger_dT_dlnm_U_m0.8'] = (Tout(1 + h, 0.8) - Tout(1 - h, 0.8)) / (2 * h)
R2['exchanger_T_nominal'] = Tout(1, 0.8)
# steam-side: dT/dTs at fixed flow = 1 - exp(-NTU)
R2['exchanger_dT_dTs'] = 1 - math.exp(-NTU0)
# bypass: fraction b bypassed, exchanger outlet Te(flow (1-b)) ; mixed T = (1-b) Te + b Tin
def Tmix(b, n=0.8):
    return (1 - b) * Tout(1 - b, n) + b * Tin
R2['bypass_dT_db_at_0.1'] = (Tmix(0.1 + h) - Tmix(0.1 - h)) / (2 * h)
R2['ratio_loop_gain_note'] = 'dR/dF_M = 1/F_W'
Path(__file__).with_name('numerical-verification-extra.json').write_text(json.dumps(R2, indent=1))
print(json.dumps(R2, indent=1))
