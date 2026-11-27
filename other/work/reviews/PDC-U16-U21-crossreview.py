"""Independent numerical cross-review of PDC-40 to PDC-53 (U16-U21).

Written by the cross-reviewer from the source equations; does not import or
copy the author's verify_ch3_5.py. Output: PDC-U16-U21-crossreview.json.
"""
import itertools
import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import brentq, minimize_scalar

out = {}

# ---------- PDC-40: dynamic FF example ----------
# G_FF = -(1/2) e^{-3s} (20s+1)/(10s+1): high-frequency (initial, after delay) gain
Kff = -1 / 2
out["PDC40"] = {
    "K_FF": Kff,
    "t_FF": 5 - 2,
    "initial_output_after_delay": Kff * 20 / 10,
    "ratio_initial_to_final": (Kff * 20 / 10) / Kff,
}

# ---------- PDC-41: static FF + P feedback ----------
def tf_eval(num, den, s):
    return np.polyval(num, s) / np.polyval(den, s)

# partial-fraction checks at sample points
pts = [0.37, 1.3 + 0.4j, -2.1, 5.0]
pf_ok = []
for s in pts:
    lhs = 10 / ((10 * s + 1) * (20 * s + 3))
    rhs = 10 / (10 * s + 1) - 20 / (20 * s + 3)
    lhs2 = (20 * s + 1) / (s * (10 * s + 1) * (20 * s + 3))
    rhs2 = 1 / (3 * s) + 10 / (10 * s + 1) - (4 / 3) * 20 / (20 * s + 3)
    # combined parallel path
    lhs3 = -0.5 * 2 / (20 * s + 1) + 1 / (10 * s + 1)
    rhs3 = 10 * s / ((10 * s + 1) * (20 * s + 1))
    # closing the loop
    lhs4 = rhs3 / (1 + 2 / (20 * s + 1))
    rhs4 = 10 * s / ((10 * s + 1) * (20 * s + 3))
    pf_ok.append(all(abs(a - b) < 1e-12 for a, b in [(lhs, rhs), (lhs2, rhs2), (lhs3, rhs3), (lhs4, rhs4)]))

y_ff = lambda t: math.exp(-t / 10) - math.exp(-3 * t / 20)
y_fb = lambda t: 1 / 3 + math.exp(-t / 10) - (4 / 3) * math.exp(-3 * t / 20)
r1 = minimize_scalar(lambda t: -y_ff(t), bounds=(0, 50), method="bounded", options={"xatol": 1e-10})
r2 = minimize_scalar(lambda t: -y_fb(t), bounds=(0, 50), method="bounded", options={"xatol": 1e-10})
out["PDC41"] = {
    "partial_fractions_ok": all(pf_ok),
    "K_FF": -0.5 * (0 * 20 + 1) / (0 * 10 + 1),
    "ff_peak_t": r1.x, "ff_peak_t_analytic": math.log(1.5) / 0.05, "ff_peak_y": y_ff(r1.x),
    "fb_peak_t": r2.x, "fb_peak_t_analytic": math.log(2) / 0.05, "fb_peak_y": y_fb(r2.x),
    "fb_offset": y_fb(1e4), "ff_offset": y_ff(1e4),
    "fb_y_at_50": y_fb(50), "ff_y_at_50": y_ff(50),
    "Kd_over_1_plus_KcKp": 1 / (1 + 1 * 2),
    "closed_loop_pole": -3 / 20,
    "initial_values": [y_ff(0), y_fb(0)],
}

# ---------- PDC-42: ratio loop gain ----------
FW = np.array([1.0, 0.5])
out["PDC42"] = {"dR_dFM_full": 1 / FW[0], "dR_dFM_half": 1 / FW[1], "gain_ratio_half_to_full": (1 / FW[1]) / (1 / FW[0])}

# ---------- PDC-43: level control ----------
A, dq0, dh = 2.0, 0.2, 0.5
Kc = dq0 / dh
# closed-loop TF check at sample s: h = q0/(As+Kc) + Kc/(As+Kc) hsp from As h = q0 - Kc(h - hsp)
s = 0.73 + 0.2j
h_q0 = 1 / (A * s + Kc)
h_sp = Kc / (A * s + Kc)
# check servo step final value and regulator offset by FVT (s->0)
eps = 1e-9
reg_offset = eps * (1 / eps) * 1 / (A * eps + Kc)
servo_final = eps * (1 / eps) * Kc / (A * eps + Kc)
# PI damping: A s^2 + Kc s + Kc/tauI = 0  -> zeta = 0.5 sqrt(Kc tauI / A)
zeta_checks = []
rng = np.random.default_rng(1)
for _ in range(200):
    Aa, Kk, ti = rng.uniform(0.1, 10, 3)
    roots = np.roots([Aa, Kk, Kk / ti])
    wn = math.sqrt(Kk / (ti * Aa))
    zeta_from_poly = Kk / Aa / (2 * wn)
    zeta_formula = 0.5 * math.sqrt(Kk * ti / Aa)
    zeta_checks.append(abs(zeta_from_poly - zeta_formula) < 1e-12 and all(r.real < 0 for r in roots))
out["PDC43"] = {
    "Kc_m2_per_min": Kc, "time_constant_min": A / Kc,
    "regulator_offset_per_unit_q0": reg_offset, "servo_final": servo_final,
    "pi_zeta_formula_and_stability_ok_random200": all(zeta_checks),
}

# ---------- PDC-44: pH ----------
MA, MB, Kw = 0.1, 1.0, 1e-14

def pH(r):
    z = (r * MB - MA) / (1 + r)
    # numerically stable positive root of H^2 + zH - Kw = 0
    if z <= 0:
        H = 0.5 * (-z + math.sqrt(z * z + 4 * Kw))
    else:
        H = 2 * Kw / (z + math.sqrt(z * z + 4 * Kw))
    return -math.log10(H)

def dpH(r, h=1e-9):
    return (pH(r + h) - pH(r - h)) / (2 * h)

table_r = [0.05, 0.09, 0.099, 0.100, 0.101, 0.11, 0.20]
gains = {str(r): dpH(r) for r in [0.0, 0.05, 0.099, 0.1, 0.101, 0.2]}
# charge-balance residual check
res = []
for r in table_r:
    H = 10 ** (-pH(r))
    z = (r * MB - MA) / (1 + r)
    res.append(abs(H - Kw / H + z) / max(abs(z), 1e-7))
out["PDC44"] = {
    "pH_table": {str(r): round(pH(r), 3) for r in table_r},
    "pH_r0": pH(0.0),
    "local_gains": gains,
    "gain_ratio_neutral_to_r0.05": dpH(0.1) / dpH(0.05),
    "log10_gain_ratio": math.log10(dpH(0.1) / dpH(0.05)),
    "dpH_1pct_at_r0.1": pH(0.101) - pH(0.1),
    "dpH_1pct_at_r0.05": pH(0.0505) - pH(0.05),
    "charge_balance_rel_residual_max": max(res),
}

# ---------- PDC-46: RGA ----------
def rga(K):
    K = np.asarray(K, float)
    return K * np.linalg.inv(K).T

K2 = [[2, 4], [1, 3]]
L2 = rga(K2)
Kd = np.array([[0.5, -0.07], [0.04, -0.2]])
Ld = rga(Kd)
det_d = np.linalg.det(Kd)
closed_gain = Kd[0, 0] - Kd[0, 1] * Kd[1, 0] / Kd[1, 1]
H = np.array([[0.931, 0.150, 0.080, -0.164],
              [-0.011, -0.429, 0.286, 1.154],
              [-0.135, 3.314, -0.270, -1.910],
              [0.215, -2.03, 0.900, 1.919]])
perms = []
for p in itertools.permutations(range(4)):
    vals = [H[i, p[i]] for i in range(4)]
    perms.append({"pairing": [f"y{i+1}-u{p[i]+1}" for i in range(4)], "lambdas": vals,
                  "all_positive": all(v > 0 for v in vals),
                  "sum_abs_dev": sum(abs(v - 1) for v in vals),
                  "max_abs_log": max(abs(math.log(v)) if v > 0 else float("inf") for v in vals)})
pos = [q for q in perms if q["all_positive"]]
out["PDC46"] = {
    "2x2_det": float(np.linalg.det(np.array(K2, float))), "2x2_RGA": L2.round(10).tolist(),
    "2x2_closed_gain_11": 2 - 4 * 1 / 3, "2x2_open_over_closed": 2 / (2 - 4 / 3),
    "dist_detK": det_d, "dist_RGA": Ld.tolist(), "dist_lambda11": Ld[0, 0],
    "dist_closed_gain_reflux_xD": closed_gain,
    "dist_rowsums": Ld.sum(1).tolist(), "dist_colsums": Ld.sum(0).tolist(),
    "hydrocracker_rowsums": H.sum(1).tolist(), "hydrocracker_colsums": H.sum(0).tolist(),
    "hydrocracker_n_all_positive_permutations": len(pos),
    "hydrocracker_all_positive": [{k: q[k] for k in ("pairing", "lambdas", "sum_abs_dev", "max_abs_log")} for q in pos],
    "best_by_sum_abs_dev": min(pos, key=lambda q: q["sum_abs_dev"])["pairing"],
    "best_by_max_abs_log": min(pos, key=lambda q: q["max_abs_log"])["pairing"],
}

# ---------- PDC-47/49/50: DOF counts ----------
out["DOF"] = {
    "gibbs_single_component_2phase": 1 - 2 + 2,
    "vaporiser": 7 - 1 - 2 - 1,
    "adiabatic_binary_flash": 9 - 3 - 3,
    "adiabatic_ternary_flash": (9 + 2) - (3 + 1) - (3 + 1),
    "non_adiabatic_flash": 9 + 1 - 3 - 3,
    "non_adiabatic_permutations": math.factorial(4),
}

# ---------- PDC-51: exchanger illustration ----------
Tsat, Tin, N = 150.0, 20.0, 1.5
Tout = lambda N: Tsat - (Tsat - Tin) * math.exp(-N)

def sens(expo):  # N proportional to m^expo ; dT/dln m
    h = 1e-6
    return (Tout(N * math.exp(expo * h)) - Tout(N * math.exp(-expo * h))) / (2 * h)

s_constU = sens(-1.0)
s_08 = sens(-0.2)
out["PDC51"] = {"T_out": Tout(N), "dT_dlnm_constant_U": s_constU, "dT_dlnm_U_prop_m0.8": s_08,
                "gain_reduction_factor": s_constU / s_08,
                "analytic_constU": -(Tsat - Tin) * math.exp(-N) * N,
                "analytic_0.8": -(Tsat - Tin) * math.exp(-N) * 0.2 * N}

path = Path(__file__).with_name("PDC-U16-U21-crossreview.json")

def conv(o):
    if isinstance(o, (np.floating,)):
        return float(o)
    if isinstance(o, (np.bool_,)):
        return bool(o)
    if isinstance(o, np.ndarray):
        return o.tolist()
    raise TypeError(type(o))

path.write_text(json.dumps(out, indent=1, default=conv))
print(json.dumps(out, indent=1, default=conv))
