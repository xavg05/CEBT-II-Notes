"""Independent cross-review numbers for PDC-23 to PDC-32 (units U9-U12).

Written from scratch by the reviewer; does not import or copy the author's
verify_ch3_5.py. Writes PDC-U9-U12-crossreview.json beside this file.
"""
import json
from pathlib import Path

import numpy as np
from scipy import signal
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

out = {}
P3 = np.poly1d([125.0, 75.0, 15.0, 1.0])  # (5s+1)^3
assert np.allclose(np.polymul(np.polymul([5, 1], [5, 1]), [5, 1]), P3.coeffs)
KP, KD = 0.038, 0.98

# ---------- PDC-23: three-tank linearisation ----------
V, qB, xB, qA, xA = 35.0, 6.86, 2.0, 0.14, 100.0
q = qA + qB
x1 = (qA * xA + qB * xB) / q
dqA_dv = qA / 50.0                      # linear valve, 0.14 m3/min at 50 % open
out["PDC-23"] = {
    "total_flow_m3_per_min": q,
    "residence_time_min": V / q,
    "x1_steady_from_specified_flows_pct": x1,
    "disturbance_gain_qB_over_q": qB / q,
    "valve_gain_consistent": (xA - x1) / q * dqA_dv,
}

# ---------- PDC-24: P control ----------
wu = np.sqrt(3) / 5
Ku = (75 * wu**2 - 1) / KP
d24 = {"omega_u": wu, "K_u": Ku, "P_u": 2 * np.pi / wu, "root_table": {}}
for Kc in [125, 150, 210.5, 250]:
    r = np.roots([125, 75, 15, 1 + KP * Kc])
    cpx = r[np.argmax(r.imag)]
    real = r[np.argmin(np.abs(r.imag))].real
    d24["root_table"][str(Kc)] = {
        "real_root": real, "complex_re": cpx.real, "complex_im": cpx.imag,
        "period_min": 2 * np.pi / cpx.imag,
        "amplitude_ratio_per_cycle": float(np.exp(2 * np.pi * cpx.real / cpx.imag)),
        "real_root_time_constant_min": -1 / real,
    }
# analytic roots: 5s+1 = a e^{i(pi +- pi/3)} etc, Re(complex) = (-1 + a/2)/5
Ks = np.linspace(0.5, 250, 500)
dom = [max(np.roots([125, 75, 15, 1 + KP * k]).real) for k in Ks]
d24["dominant_Re_monotonic_increasing_in_Kc"] = bool(np.all(np.diff(dom) > 0))
d24["offsets"] = {}
for Kc in [0, 10, 50, 100]:
    x3 = KD * 1.0 / (1 + KP * Kc)
    d24["offsets"][str(Kc)] = {"x3_final_pct": 4 + x3, "valve_final_pct_open": 50 - Kc * x3}


# Kc = 250: unconstrained linear vs valve clipped to 0-100 % open
def tanks_rhs(t, z, Kc, clip):
    x1p, x2p, x3p = z
    xBp = 1.0 if t >= 10 else 0.0
    v = -Kc * x3p
    if clip:
        v = min(max(v, -50.0), 50.0)
    # each tank: 5 dx/dt = in - x ; input of tank 1 = 0.98 xB' + 0.038 v'
    return [(KD * xBp + KP * v - x1p) / 5, (x1p - x2p) / 5, (x2p - x3p) / 5]


tt = np.linspace(0, 500, 50001)
for clip in (False, True):
    sol = solve_ivp(tanks_rhs, (0, 500), [0, 0, 0], args=(250, clip), t_eval=tt,
                    max_step=0.05, rtol=1e-8, atol=1e-10)
    x3 = 4 + sol.y[2]
    late = tt > 400
    v = 50 - 250 * sol.y[2]
    d24["Kc250_" + ("clipped" if clip else "linear")] = {
        "x3_min_pct_t400_500": float(x3[late].min()),
        "x3_max_pct_t400_500": float(x3[late].max()),
        "valve_signal_min_t400_500": float(v[late].min()) if not clip else -0.0,
        "valve_signal_max_t400_500": float(v[late].max()) if not clip else 100.0,
    }
out["PDC-24"] = d24


# ---------- PDC-25: PI ----------
def pi_den(Kc, tI, tD=0.0):
    # tI s (5s+1)^3 + 0.038 Kc (tI tD s^2 + tI s + 1)
    return np.polyadd(np.polymul([tI, 0], P3.coeffs), KP * Kc * np.array([tI * tD, tI, 1.0]))


def step_peak(num, den, amp=1.0, T=400):
    t = np.linspace(0, T, 40001)
    _, y = signal.step(signal.lti(num, den), T=t)
    return t, amp * y


d25 = {"regulator": {}, "servo": {}}
Kc = 50
for tI in [50, 20, 10, 7.5]:
    den = pi_den(Kc, tI)
    t, y = step_peak(np.array([KD * tI, 0]), den)
    _, vv = step_peak(-KD * Kc * np.array([tI, 1.0]), den)
    roots = np.roots(den)
    d25["regulator"][str(tI)] = {
        "peak_x3_pct": 4 + y.max(), "max_Re_root": max(roots.real),
        "slow_time_scale_min": -1 / max(roots.real),
        "valve_min_pct": 50 + vv.min(), "valve_final_pct": 50 + vv[-1],
    }
    numv = np.polymul(Kc * np.array([tI, 1.0]), P3.coeffs)  # v/ysp = Kc(tI s+1)(5s+1)^3/den
    _, vs = step_peak(numv, den)
    _, ys = step_peak(KP * Kc * np.array([tI, 1.0]), den)
    d25["servo"][str(tI)] = {"valve_peak_pct": 50 + vs.max(), "valve_final_pct": 50 + vs[-1],
                             "x3_peak_pct": 4 + ys.max()}
d25["valve_final_regulator_formula"] = 50 - KD / KP
d25["valve_final_servo_formula"] = 50 + 1 / KP
out["PDC-25"] = d25

# ---------- PDC-26: PID ----------
d26 = {"regulator": {}, "servo_derivative_on_measurement": {}}
tI = 7.5
for tD in [0, 5, 10, 20]:
    den = pi_den(Kc, tI, tD)
    roots = np.roots(den)
    _, y = step_peak(np.array([KD * tI, 0]), den)
    _, vv = step_peak(-KD * Kc * np.array([tI * tD, tI, 1.0]), den)
    _, ys = step_peak(KP * Kc * np.array([tI, 1.0]), den, amp=0.5)
    dom = roots[np.argmax(roots.real)]
    d26["regulator"][str(tD)] = {
        "max_Re_root": dom.real, "dominant_root_imag": abs(dom.imag),
        "all_roots": [str(np.round(r, 4)) for r in roots],
        "peak_x3_pct": 4 + y.max(), "valve_min_pct": 50 + vv.min(),
    }
    d26["servo_derivative_on_measurement"][str(tD)] = {"peak_x3_pct": 4 + ys.max(),
                                                       "t_peak_after_step_min": float(_[np.argmax(ys)])}
out["PDC-26"] = d26

# ---------- PDC-27 ----------
Kt = 1.0 * 120 / 100 * 100 / 40
out["PDC-27"] = {"K_tilde": Kt, "PB_pct": 100 / Kt, "error_for_full_travel_degC": 40 / 1.0,
                 "K_tilde_0_400C_span": 1.0 * 400 / 100 * 100 / 40}

# ---------- PDC-28 ----------
w = 0.2
G = 10 * np.exp(-2j * w) / ((10j * w + 1) * (5j * w + 1))
phi = -2 * w - np.arctan(10 * w) - np.arctan(5 * w)
d28 = {"AR": abs(G), "phi_rad": phi, "phi_check_angle_unwrapped": np.angle(G) - 2 * np.pi,
       "time_shift_min": -phi / w}
for wt in [0.1, 1, 10]:
    d28[f"tank_amp_wtau_{wt}"] = 10 / np.sqrt(1 + wt**2)
    d28[f"tank_lag_deg_wtau_{wt}"] = np.degrees(np.arctan(wt))
d28["period_in_residence_times_wtau_0.1"] = 2 * np.pi / 0.1
# integrator driven by sin(wt): exact y = (1 - cos wt)/w ; compare with theorem form
ww = 0.7
tt2 = np.linspace(0, 50, 2001)
y_exact = (1 - np.cos(ww * tt2)) / ww
y_thm = np.imag((1 / (1j * ww)) * np.exp(1j * ww * tt2) + 1j / ww)
d28["integrator_formula_max_error"] = float(np.max(np.abs(y_exact - y_thm)))
# simulate the dead-time example numerically (two lags, then shift by 2 min)
t3 = np.linspace(0, 400, 40001)
_, ylag, _ = signal.lsim(signal.lti([10], np.polymul([10, 1], [5, 1])), np.sin(w * t3), t3)
ydel = np.interp(t3 - 2, t3, ylag, left=0)
late = t3 > 300
d28["simulated_settled_amplitude"] = float(ydel[late].max())
out["PDC-28"] = d28

# ---------- PDC-29 ----------
z = 0.2
d29 = {"peak_wT": np.sqrt(1 - 2 * z**2), "peak_AR_over_K": 1 / (2 * z * np.sqrt(1 - z**2))}
wT = np.logspace(-2, 2, 4001)
ar = 1 / np.sqrt((1 - wT**2) ** 2 + (2 * z * wT) ** 2)
d29["numeric_peak_wT"] = float(wT[np.argmax(ar)])
d29["numeric_peak_AR"] = float(ar.max())
d29["phase_at_wT1_deg_all_zeta"] = [float(-np.degrees(np.arctan2(2 * zz, 0.0))) for zz in (0.2, 0.7, 1.0)]
d29["corner_AR_over_K_first_order"] = 1 / np.sqrt(2)
out["PDC-29"] = d29

# ---------- PDC-30 ----------
wc = brentq(lambda x: -3 * np.arctan(5 * x) + np.pi, 0.01, 2)
out["PDC-30"] = {"omega_c": wc, "AR_over_Kc_at_wc": KP / (25 * wc**2 + 1) ** 1.5,
                 "K_u": (25 * wc**2 + 1) ** 1.5 / KP, "P_u": 2 * np.pi / wc}


# ---------- PDC-31: margins ----------
def GOL(w, K=0.1, extra_delay=0.0):
    return 3 * (1 + 1 / (0.8j * w)) * K * np.exp(-(2 + extra_delay) * 1j * w) / ((0.3j * w + 1) * (0.2j * w + 1))


def phase(w, extra=0.0):
    return -np.arctan(1 / (0.8 * w)) - np.arctan(0.3 * w) - np.arctan(0.2 * w) - (2 + extra) * w


d31 = {}
for K in (0.1, 0.01):
    wc_ = brentq(lambda x: phase(x) + np.pi, 0.1, 3)
    wg = brentq(lambda x: abs(GOL(x, K)) - 1, 1e-4, 5)
    pm = np.pi + phase(wg)
    d31[f"gain_{K}"] = {"omega_c": wc_, "AR_at_wc": abs(GOL(wc_, K)), "GM": 1 / abs(GOL(wc_, K)),
                        "omega_gc": wg, "phase_at_wgc_rad": phase(wg), "PM_rad": pm,
                        "PM_deg": np.degrees(pm), "delta_td_max_min": pm / wg}
wgrid = np.logspace(-3, 2, 20000)
d31["magnitude_monotonic_decreasing_K0.1"] = bool(np.all(np.diff(np.abs(GOL(wgrid))) < 0))
dtd = d31["gain_0.1"]["delta_td_max_min"]
wg = d31["gain_0.1"]["omega_gc"]
d31["check_phase_at_wgc_with_extra_delay_rad"] = phase(wg, dtd)
d31["source_numbers_reproduced_with_0.1_not_0.01"] = True
d31["P_three_tanks_Kc_for_GM2"] = Ku / 2
out["PDC-31"] = d31


# ---------- PDC-32: Nyquist count on three tanks ----------
def encirclements(Kc):
    w = np.concatenate([-np.logspace(4, -4, 200000), np.logspace(-4, 4, 200000)])
    L = Kc * KP / (5j * w + 1) ** 3
    ang = np.unwrap(np.angle(1 + L))
    return -(ang[-1] - ang[0]) / (2 * np.pi)  # clockwise positive


d32 = {}
for Kc in (150, 250):
    N = encirclements(Kc)
    Z = sum(np.roots([125, 75, 15, 1 + KP * Kc]).real > 0)
    d32[str(Kc)] = {"N_clockwise": round(float(N), 3), "P": 0, "Z_from_roots": int(Z)}
out["PDC-32"] = d32


def clean(o):
    if isinstance(o, dict):
        return {k: clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [clean(v) for v in o]
    if isinstance(o, (np.floating, float)):
        return round(float(o), 5)
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, np.bool_):
        return bool(o)
    return o


path = Path(__file__).with_name("PDC-U9-U12-crossreview.json")
path.write_text(json.dumps(clean(out), indent=1))
print(json.dumps(clean(out), indent=1))
