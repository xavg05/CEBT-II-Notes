"""Independent cross-review numerics for PDC-33 to PDC-39 (units U13-U15).

Written from scratch by the cross-reviewer; does not import the author's
verify_ch3_5.py. Run with the scratchpad venv python (numpy + scipy).
Output: PDC-U13-U15-crossreview.json beside this script.
"""
import json
import os

import numpy as np
from scipy import optimize, signal

OUT = {}
deg = np.degrees


def wrap_unwrap_phase(fun, w):
    """Unwrapped phase (rad) of complex response fun over frequency grid w."""
    return np.unwrap(np.angle(fun(w)))


def margins(L, wmin=1e-4, wmax=50.0, n=100000):
    """Gain margin, phase margin, phase-crossover and gain-crossover frequencies
    of open-loop L(iw), by dense log sweep with unwrapped phase and root refinement."""
    w = np.logspace(np.log10(wmin), np.log10(wmax), n)
    ph = wrap_unwrap_phase(L, w)
    mag = np.abs(L(w))
    # first phase crossover of -pi
    idx = np.where((ph[:-1] > -np.pi) & (ph[1:] <= -np.pi))[0][0]
    # refine with exact phase near crossover (continuous branch)
    base = ph[idx]
    def phase_exact(x):
        p = np.angle(L(x))
        # move to same branch as base
        return p + 2 * np.pi * np.round((base - p) / (2 * np.pi))
    wpc = optimize.brentq(lambda x: phase_exact(x) + np.pi, w[idx], w[idx + 1])
    gm = 1.0 / abs(L(wpc))
    jdx = np.where((mag[:-1] > 1) & (mag[1:] <= 1))[0]
    pm = wgc = None
    if len(jdx):
        j = jdx[0]
        wgc = optimize.brentq(lambda x: abs(L(x)) - 1, w[j], w[j + 1])
        pm = 180 + deg(np.interp(wgc, w, ph))
    return dict(wpc=wpc, GM=gm, wgc=wgc, PM_deg=pm)


# ---------------------------------------------------------------- PDC-33
dr = 0.25
zeta = np.log(1 / dr) / np.sqrt(4 * np.pi ** 2 + np.log(1 / dr) ** 2)
OUT["PDC-33"] = dict(
    zeta_quarter_decay=zeta,
    overshoot=np.exp(-np.pi * zeta / np.sqrt(1 - zeta ** 2)),
    decay_ratio_check=np.exp(-2 * np.pi * zeta / np.sqrt(1 - zeta ** 2)),
)

# ---------------------------------------------------------------- PDC-34
Gex = lambda w: np.exp(-3j * w) / ((5j * w + 1) * (2j * w + 1))
phi = lambda w: -3 * w - np.arctan(5 * w) - np.arctan(2 * w) + np.pi
wc = optimize.brentq(phi, 0.1, 1.0)
AR = 1 / (np.sqrt(25 * wc ** 2 + 1) * np.sqrt(4 * wc ** 2 + 1))
Ku = 1 / AR
Pu = 2 * np.pi / wc
Kc_zn, tI_zn = Ku / 2.2, Pu / 1.2
PI = lambda Kc, tI: (lambda w: Kc * (1 + 1 / (1j * w * tI)))
L_zn = lambda w: PI(Kc_zn, tI_zn)(w) * Gex(w)
m_zn = margins(L_zn, 1e-3, 5)
L_zn_r = lambda w: PI(1.43, 12.1)(w) * Gex(w)
m_zn_r = margins(L_zn_r, 1e-3, 5)
OUT["PDC-34 ZN example"] = dict(wc=wc, Pu=Pu, AR=AR, Ku=Ku, Kc=Kc_zn, tauI=tI_zn,
                                margins_unrounded=m_zn, margins_rounded_1p43_12p1=m_zn_r)

# three tanks: Gp = 0.038/(5s+1)^3, Gd = 0.98/(5s+1)^3
Kp, Kd, tau = 0.038, 0.98, 5.0
wu3 = np.sqrt(3) / 5
Ku3 = (np.sqrt(1 + (tau * wu3) ** 2) ** 3) / Kp
Pu3 = 2 * np.pi / wu3
Kc3, tI3 = Ku3 / 2.2, Pu3 / 1.2
tank3 = np.poly1d([125, 75, 15, 1])


def pi_char_poly(Kc, tI):
    # tI s (5s+1)^3 + Kp Kc (tI s + 1)
    return np.poly1d([tI, 0]) * tank3 + np.poly1d([Kp * Kc * tI, Kp * Kc])


def tank_report(Kc, tI, tend=400.0):
    roots = np.roots(pi_char_poly(Kc, tI).coeffs)
    cplx = roots[np.abs(roots.imag) > 1e-9]
    dom = cplx[np.argmax(cplx.real)]
    period = 2 * np.pi / abs(dom.imag)
    amp_ratio = np.exp(dom.real * period)
    # regulator response x3'/xB' = Kd tI s / charpoly
    num = np.poly1d([Kd * tI, 0])
    den = pi_char_poly(Kc, tI)
    t = np.linspace(0, tend, 40001)
    _, y = signal.step(signal.lti(num.coeffs, den.coeffs), T=t)
    pk = signal.find_peaks(y)[0]
    pos = [(t[i], y[i]) for i in pk if y[i] > 0][:3]
    L = lambda w: PI(Kc, tI)(w) * Kp / (5j * w + 1) ** 3
    return dict(roots=[complex(r) for r in sorted(roots, key=lambda r: r.real)],
                dominant=complex(dom), period=period, amp_ratio_per_cycle=amp_ratio,
                first_peaks=pos,
                ratio_second_to_first=(pos[1][1] / pos[0][1]) if len(pos) > 1 else None,
                margins=margins(L, 1e-4, 5))


OUT["PDC-34 three tanks"] = dict(wu=wu3, Ku=Ku3, Pu=Pu3, Kc=Kc3, tauI=tI3,
                                 unrounded=tank_report(Kc3, tI3),
                                 rounded_95p7_15p1=tank_report(95.7, 15.1))

# ---------------------------------------------------------------- PDC-35
def cc_pi(K, td, ta):
    return (1 / K) * (1 / 12 + 0.9 * ta / td), td * (30 * ta + 3 * td) / (9 * ta + 20 * td)


# Example 1: y(t') = 1 - (5 e^{-t'/5} - 2 e^{-t'/2})/3
y1 = lambda tp: 1 - (5 * np.exp(-tp / 5) - 2 * np.exp(-tp / 2)) / 3
dy1 = lambda tp: (np.exp(-tp / 5) - np.exp(-tp / 2)) / 3
d2y1 = lambda tp: (-np.exp(-tp / 5) / 5 + np.exp(-tp / 2) / 2) / 3
tpi = optimize.brentq(d2y1, 0.5, 10)
ti1 = 3 + tpi
yi1, m1 = y1(tpi), dy1(tpi)
td1 = ti1 - yi1 / m1
ta1 = 1 / m1
Kc_cc1, tI_cc1 = cc_pi(1.0, td1, ta1)
L_cc1 = lambda w: PI(Kc_cc1, tI_cc1)(w) * Gex(w)
L_cc1r = lambda w: PI(2.24, 6.92)(w) * Gex(w)
# Closed-loop check by time-domain simulation with exact delay (Euler, small step)
def sim_delay_loop(Kc, tI, tend=300.0, dt=0.005):
    n = int(tend / dt)
    nd = int(round(3.0 / dt))
    x1 = x2 = 0.0  # states of 1/(5s+1) then 1/(2s+1)
    integ = 0.0
    ybuf = np.zeros(n + nd + 1)
    out = np.zeros(n)
    for k in range(n):
        ym = ybuf[k]  # measured y delayed by 3
        e = 1.0 - ym  # unit setpoint step
        integ += e * dt
        u = Kc * (e + integ / tI)
        x1 += dt * (u - x1) / 5
        x2 += dt * (x1 - x2) / 2
        ybuf[k + nd] = x2
        out[k] = x2
    return np.arange(n) * dt, out
tt, yy = sim_delay_loop(Kc_cc1, tI_cc1)
late = np.abs(yy[tt > 200] - 1).max()
early = np.abs(yy[(tt > 20) & (tt < 60)] - 1).max()
OUT["PDC-35 example 1"] = dict(tprime_inflexion=tpi, t_inflexion=ti1, y_inflexion=yi1, slope=m1,
                               td=td1, tau=ta1, Kc=Kc_cc1, tauI=tI_cc1,
                               margins_unrounded=margins(L_cc1, 1e-3, 5),
                               margins_rounded=margins(L_cc1r, 1e-3, 5),
                               sim_servo_maxdev_20_60=early, sim_servo_maxdev_after_200=late)

# Three tanks
t3 = 2 * tau
yi3 = 1 - (1 + 2 + 2) * np.exp(-2)
m3 = (t3 ** 2 / (2 * tau ** 3)) * np.exp(-t3 / tau)
td3 = t3 - yi3 / m3
ta3 = 1 / m3
Kc_cc3, tI_cc3 = cc_pi(Kp, td3, ta3)
# FOPDT model ultimate gain
fphi = lambda w: -td3 * w - np.arctan(ta3 * w) + np.pi
w_f = optimize.brentq(fphi, 0.01, 2)
Ku_f = np.sqrt(1 + (ta3 * w_f) ** 2) / Kp
# gain response at step 50 -> 60 % open
OUT["PDC-35 three tanks"] = dict(gain_from_curve=(4.38 - 4.0) / 10, y_inflexion=yi3, slope=m3,
                                 td=td3, tau=ta3, Kc=Kc_cc3, tauI=tI_cc3,
                                 unrounded=tank_report(Kc_cc3, tI_cc3, 2000),
                                 rounded_111_9p2=tank_report(111, 9.2, 2000),
                                 FOPDT_wu=w_f, FOPDT_Ku=Ku_f)

# ---------------------------------------------------------------- PDC-37
R = 50
OUT["PDC-37"] = dict(f_half=R ** (0.5 - 1), f_0p8=R ** (0.8 - 1), f_0=R ** -1.0)

# ---------------------------------------------------------------- PDC-39
ph2 = lambda w: -0.2 * w - np.arctan(w) + np.pi
w2 = optimize.brentq(ph2, 1, 20)
Ku2 = np.sqrt(w2 ** 2 + 1)
Kc2 = Ku2 / 2
Kc2_used = 4.25
G = lambda w: Kc2_used * np.exp(-0.2j * w) / (1j * w + 1)
T = lambda w: G(w) / (1 + G(w))


def nichols(AO, phO):
    Ac = AO / np.sqrt(1 + 2 * AO * np.cos(phO) + AO ** 2)
    phc = np.arctan2(np.sin(phO), AO + np.cos(phO))
    return Ac, phc


rows = []
for w in [0.5, 0.6, 0.7, 0.8]:
    phO = -0.2 * w - np.arctan(w)
    AO = Kc2_used / np.sqrt(w ** 2 + 1)
    Ac, phc = nichols(AO, phO)
    assert abs(Ac - abs(T(w))) < 1e-12 and abs(phc - np.angle(T(w))) < 1e-12
    phI = phc - 2 * w - np.arctan(10 * w)
    ARI = Ac / np.sqrt(100 * w ** 2 + 1)
    rows.append(dict(w=w, phO_deg=deg(phO), phO_rad=phO, AO=AO, phc_deg=deg(phc), phc_rad=phc,
                     Ac=Ac, phI_deg=deg(phI), phI_rad=phI, ARI_over_KcI=ARI))
phIfun = lambda w: np.angle(T(w)) - 2 * w - np.arctan(10 * w) + np.pi
w1 = optimize.brentq(phIfun, 0.5, 1.0)
AR1 = abs(T(w1)) / np.sqrt(100 * w1 ** 2 + 1)
Ku1 = 1 / AR1
Pu1 = 2 * np.pi / w1
open_inner_phase = deg(-0.2 * w1 - np.arctan(w1))
closed_inner_phase = deg(np.angle(T(w1)))
# single loop without cascade
sphi = lambda w: -2.2 * w - np.arctan(w) - np.arctan(10 * w) + np.pi
ws = optimize.brentq(sphi, 0.1, 2)
Pus = 2 * np.pi / ws
Kus = np.sqrt(ws ** 2 + 1) * np.sqrt(100 * ws ** 2 + 1)
# plain arctan branch problem demo: AO=0.5, phiO=-170 deg
AOd, phd = 0.5, np.radians(-170)
OUT["PDC-39"] = dict(inner_wc=w2, inner_Ku=Ku2, inner_Kc=Kc2, table=rows,
                     primary_wc=w1, primary_AR_over_Kc=AR1, primary_Ku=Ku1, primary_Pu=Pu1,
                     ZN_PID=dict(Kc=Ku1 / 1.7, tauI=Pu1 / 2, tauD=Pu1 / 8,
                                 Kc_from_rounded_0p106=(1 / 0.106) / 1.7),
                     open_inner_phase_at_wc_deg=open_inner_phase,
                     closed_inner_phase_at_wc_deg=closed_inner_phase,
                     closed_inner_gain_at_wc=abs(T(w1)),
                     phase_saved_deg=closed_inner_phase - open_inner_phase,
                     steady_inner_gain=4.25 / 5.25,
                     single_loop_wc=ws, single_loop_Pu=Pus, single_loop_Ku=Kus,
                     arctan_branch_demo=dict(AO=AOd, phiO_deg=-170,
                                             plain_arctan_deg=deg(np.arctan(np.sin(phd) / (AOd + np.cos(phd)))),
                                             atan2_deg=deg(np.arctan2(np.sin(phd), AOd + np.cos(phd)))))


def clean(o):
    if isinstance(o, dict):
        return {k: clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [clean(v) for v in o]
    if isinstance(o, complex):
        return [round(o.real, 6), round(o.imag, 6)]
    if isinstance(o, (float, np.floating)):
        return round(float(o), 6)
    return o


res = clean(OUT)
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "PDC-U13-U15-crossreview.json")
with open(path, "w") as fh:
    json.dump(res, fh, indent=1)
print(json.dumps(res, indent=1))


# ---------------------------------------------------------------- extra: CC PI on its own FOPDT fit
def fopdt(K, td, ta):
    return lambda w: K * np.exp(-1j * w * td) / (1j * w * ta + 1)


extra = {}
for name, (K, td, ta, Kc, tI, Gtrue) in {
        "example1": (1.0, td1, ta1, Kc_cc1, tI_cc1, Gex),
        "three_tanks": (Kp, td3, ta3, Kc_cc3, tI_cc3, lambda w: Kp / (5j * w + 1) ** 3)}.items():
    Lf = lambda w, K=K, td=td, ta=ta, Kc=Kc, tI=tI: PI(Kc, tI)(w) * fopdt(K, td, ta)(w)
    mf = margins(Lf, 1e-4, 5)
    extra[name] = dict(margins_on_FOPDT_fit=mf,
                       true_Pu_vs_fopdt=None)
# FOPDT-fit ultimate period vs true for both examples
w_f1 = optimize.brentq(lambda w: -td1 * w - np.arctan(ta1 * w) + np.pi, 0.01, 2)
extra["example1"]["FOPDT_Pu"] = 2 * np.pi / w_f1
extra["example1"]["FOPDT_Ku"] = np.sqrt(1 + (ta1 * w_f1) ** 2)
extra["example1"]["true_Pu"] = Pu
extra["example1"]["true_Ku"] = Ku
extra["three_tanks"]["FOPDT_Pu"] = 2 * np.pi / w_f
extra["three_tanks"]["true_Pu"] = Pu3
for v in extra.values():
    v.pop("true_Pu_vs_fopdt")
# integral-action phase lag at true phase crossover for CC vs ZN (three tanks)
extra["three_tanks"]["PI_lag_deg_CC_at_0.2604"] = deg(np.arctan(1 / (0.260444 * tI_cc3)))
extra["three_tanks"]["PI_lag_deg_ZN_at_0.2940"] = deg(np.arctan(1 / (0.293987 * tI3)))
OUT["extra CC on own FOPDT fit"] = extra
res = clean(OUT)
with open(path, "w") as fh:
    json.dump(res, fh, indent=1)
print(json.dumps(clean(extra), indent=1))
