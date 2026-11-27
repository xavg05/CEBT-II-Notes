# Cross-review: PDC-33 to PDC-39 (units U13 to U15)

Date: 27 November 2026. Reviewer: independent cross-review agent (no edits made to notes, drafts, scripts or published files).

## Scope

Canonical drafts in `other/work/drafts/Process Dynamics and Control/`:

- PDC-33 Dynamic performance criteria
- PDC-34 Ziegler–Nichols ultimate-gain tuning
- PDC-35 Cohen–Coon tuning from the process reaction curve
- PDC-36 Anatomy of a control loop and process sensors
- PDC-37 Control valves, controllers and instrumentation diagrams
- PDC-38 Cascade control: structure and closed-loop algebra
- PDC-39 Tuning a cascade with the Nichols chart

Sources read visually from page images: `PDC MT26 Ch3 v1.pdf` pages 27–40, `PDC MT26 Ch4 v1.pdf` pages 1–7. The Nichols chart was checked through the cropped figure `PDC-39-nichols-chart.png` (the full one-page chart, upright).

## Method

1. Read each draft in full and compared with the source pages.
2. Re-derived: the quarter-decay damping ratio; the ISE/IAE/ITAE definitions; the ZN phase-crossover equations; the Cohen–Coon tangent construction ($t_d=t_i-y_i/m$, $\tau=K/m$) and both inflexion points analytically; the orifice equation; the thermowell lag; the equal-percentage law; the cascade closed-loop transfer functions (108)–(111); the Nichols relations for $A_c$ and $\phi_c$.
3. Recomputed every quoted number with an independent script, `other/work/reviews/PDC-U13-U15-crossreview.py`, output `PDC-U13-U15-crossreview.json`. The author's `verify_ch3_5.py` was not opened or imported. Methods: root finding for crossovers; dense log-frequency sweeps with unwrapped phase for margins; exact closed-loop polynomial roots for the delay-free three-tank loops; `scipy.signal.step` for the regulator responses; an explicit time-domain simulation with an exact 3-min delay buffer for the CC loop on the dead-time example; and a direct comparison of the Nichols formula with complex $G/(1+G)$.
4. Opened all 14 referenced figures and checked that each caption matches its figure. Every link resolves to `notes/03 - Process Dynamics and Control/figs/`.
5. Checked the six-section structure, `\tag` continuity (101 in PDC-32; 102–113 in this range; 114 in PDC-40), forbidden references (lecture, slide, course, PDF, Moodle, wikilinks, callouts) and the inline-maths checker (`check_inline_math.py`: passed, 803 files). Compared the drafts with the Obsidian copies: each differs only by its 6 navigation lines.

## Findings

| # | Note | Location / exact quote | Severity | Finding | Suggested fix |
|---|---|---|---|---|---|
| 1 | PDC-39 | Step 4, eq. (113): "The argument of this expression is minus the argument of its denominator: $$\phi_c=\tan^{-1}\!\left(\frac{\sin\phi_O}{A_O+\cos\phi_O}\right).$$" | should-fix | The principal-value $\tan^{-1}$ is in the wrong quadrant whenever $A_O+\cos\phi_O<0$, i.e. $A_O<-\cos\phi_O$ (low gain near $-180°$). That region is part of the printed chart, which has contours down to $\phi_c=-180°$. Example: $A_O=0.5$, $\phi_O=-170°$ gives $+19.7°$ from plain $\tan^{-1}$, but the true value is $-160.3°$. The worked values are unaffected because $A_O+\cos\phi_O>0$ there. PDC-29, eq. (95), already uses atan2 for the same reason. | After (113) add: "The inverse tangent must be taken in the quadrant of the point $(A_O+\cos\phi_O,\ \sin\phi_O)$, i.e. $\phi_c=\operatorname{atan2}(\sin\phi_O,\ A_O+\cos\phi_O)$. When $A_O<-\cos\phi_O$ (small gain near $-180°$) the closed-loop phase lies below $-90°$, which the principal value would miss. In the example $A_O+\cos\phi_O>0$, so the principal value is correct." |
| 2 | PDC-38 | Step 4: "It is common to all three responses. Stability of the whole cascade requires both this equation and the inner one to have all roots in the left half-plane." | should-fix | This is imprecise. With both loops closed, the closed-loop poles are the zeros of (111) after clearing fractions, $1+G_{cII}G_{pII}G_{mII}+G_{cI}G_{cII}G_{pII}G_{pI}G_{mI}=0$. The inner characteristic roots are not poles of the fully closed system. The inner loop must still be stable on its own, for two reasons: it runs alone whenever the primary is in manual, and the outer-loop Bode/Nichols analysis assumes a stable open loop $G_{cI}G^*_{II}G_{pI}G_{mI}$. As written, the sentence implies that the inner roots appear in the cascade's response. | Replace with: "It is common to all three responses: clearing fractions, the closed-loop poles of the cascade are the roots of $1+G_{cII}G_{pII}G_{mII}+G_{cI}G_{cII}G_{pII}G_{pI}G_{mI}=0$. The inner equation must also have all its roots in the left half-plane, because the inner loop runs on its own whenever the primary controller is in manual, and because the outer-loop frequency analysis assumes that the block $G^*_{II}$ it contains is stable." |
| 3 | PDC-35 | Motivation, "Why the settings are so aggressive": "When the real process is a chain of lags, the tangent construction makes the apparent dead time short relative to the apparent time constant, and the formulas, which grow as $\tau/t_d$, respond with a large gain and a short integral time. The small margin the method intends for an exact FOPDT process is then used up by the mismatch." | should-fix (explanation) | The conclusion is right but the mechanism is partly misattributed. For the three tanks the CC gain (111) is only $K_u/1.9$, close to the ZN gain $K_u/2.2=95.7$, and the FOPDT fit predicts $K_u$ well (207 vs 210.5), as the note itself says. The decisive differences are the integral time and the fit's crossover frequency. The FOPDT fit puts the ultimate period at 14.9 min against the true 18.1 min, and CC sets $\tau_I=9.2$ min from $t_d$. At the true phase crossover, PI lag is $22.6°$ for CC against $12.7°$ for ZN. Computed: CC PI on its own FOPDT fit has GM 1.50 (PM 22°) for the three tanks and GM 1.55 (PM 27°) for the dead-time example. On the true processes this falls to 0.97 and 1.05. In the dead-time example the fit also overestimates $K_u$ (4.42 vs true 3.14), so the gain does matter there. | Replace the second and third sentences with: "When the real process is a chain of lags, the tangent fit has the right steady gain but the wrong phase curve. For the three tanks it places the ultimate period at 14.9 min instead of 18.1 min, so the integral time, scaled to $t_d$, is short compared with the true loop period. At the true crossover, the Cohen–Coon integral action adds about 23° of lag against about 13° for Ziegler–Nichols. For the dead-time example the fit also overestimates the ultimate gain (4.4 against 3.1). Applied to their own FOPDT fits, the PI settings would leave a gain margin of about 1.5. Applied to the real processes, this mismatch reduces it to 1.05 and 0.97." Also replace "(207 against 210.5 % open/%)" sentence ending with: "…close to the true one (207 against 210.5 % open/%), but its ultimate period (14.9 min against 18.1 min) is wrong, and that is what misleads the integral time." |
| 4 | PDC-33 | Step 2 reason: "the envelope of the oscillation decays as $e^{-\zeta t/T}$." | should-fix | $T$ is not defined in this note. In the adjacent figure, "T" labels the oscillation period, so a reader will take $T$ as the period, and then the envelope expression is wrong. PDC-11, where the step response is set up, calls the second-order time scale $\tau$ (eq. 36); PDC-29 calls it $T$. | Replace with: "the envelope of the oscillation decays as $e^{-\zeta t/\tau}$, where $\tau$ is the second-order time scale of equation (36) (not the oscillation period labelled T in the figure, which is the damped period $2\pi\tau/\sqrt{1-\zeta^2}$)." Optionally add to Step 1: "**Period**: time between successive peaks, labelled T in the figure." |
| 5 | PDC-33 | Motivation: "ITAE ignores early errors, when some error is unavoidable, and heavily penalises slow tails" | minor | "Ignores" is overstated. Early errors are weighted lightly by small $t$, not ignored. | "ITAE weights early errors lightly, when some error is unavoidable, and heavily penalises slow tails…" |
| 6 | PDC-33 | "Minimising IAE treats small and large errors alike" | minor | IAE weights each error in proportion to its size, not "alike". The point is that it does not amplify large errors relative to small ones. | "Minimising IAE weights every error in proportion to its size, so it gives more weight than ISE to the small lingering errors." |
| 7 | PDC-38 | Coverage: chapter 4 introduction (Ch4 p1) | should-fix (coverage) | The opening table of advanced-control enhancements is not covered in PDC-38 or anywhere else in PDC-01–53 (grep for "inferential", "new input measure", "enhancement" finds nothing relevant). The table lists cascade, feedforward, nonlinear-process, inferential, level and predictive control, each with the issue it addresses and what it adds: a new input or output measurement, a process model, standard/modified PID or a new algorithm. Only the sentence about the single-loop drawback is reflected. | Add one paragraph to PDC-38 Overview or Motivation, e.g.: "Cascade is one of several enhancements to single-loop feedback, each answering a specific weakness. Cascade and feedforward address slow feedback dynamics, by a new output measurement and a new input (disturbance) measurement respectively. Gain scheduling handles changing process dynamics. Inferential control substitutes a model-based estimate for a missing on-line sensor. Level control adopts a different objective (averaging rather than tight control). Model-predictive control handles complex multivariable dynamics with a new algorithm. Cascade, nonlinear, inferential and level control keep the standard PID algorithm, while feedforward and predictive control need a new one." |
| 8 | PDC-38 | Motivation: "The secondary controller is often proportional-only." | minor | Overstated as a general practice: industrial secondary flow loops are usually PI. P-only is acceptable, as the next note's example uses. | "The secondary controller may be proportional-only, as in the example of the next note." |
| 9 | PDC-39 | Step 5–6: $\phi_I$ and $\mathrm{AR}_I$ | minor | $\phi_I$ and $\mathrm{AR}_I$ are used without definition. | At first use: "the primary open-loop phase $\phi_I$ and amplitude ratio $\mathrm{AR}_I$ of $G_{OLI}$". |
| 10 | PDC-39 | Motivation: "Closed under proportional control, the inner loop contributes only 10°, with gain 0.82." and later "The closed-loop gain is 0.81 rather than 1 because proportional control leaves a steady inner offset, $4.25/(1+4.25)=0.81$." | minor | Both numbers are right (0.817 at 0.763 rad/s; 0.810 at steady state), but they read as inconsistent. | "The closed-loop gain stays close to its steady value $4.25/(1+4.25)=0.81$, below 1 because proportional control leaves a steady inner offset." |
| 11 | PDC-36 | Eq. (105): "where $A_o$ is the restriction area, $\beta$ the ratio of restriction to pipe diameter and $C_d$ a discharge coefficient for losses." | minor | $\Delta P$ and $\rho$ are not defined. | "…where $\Delta P$ is the measured pressure difference across the restriction, $\rho$ the fluid density, $A_o$ the restriction area…" |
| 12 | PDC-36 | Step 4: "raising $\tau_m$ to the order of tens of seconds" | minor | Thermowell lags commonly range from tens of seconds to a few minutes, depending on wall thickness, fill and velocity. | "to tens of seconds or more" |
| 13 | PDC-36 | Coverage, Steps 3 and 5 | minor | Small omissions from the source sensor list: turbine meters are more accurate than orifices (fiscal metering); capacitance probes can also locate a liquid–liquid interface; radar and radiation level gauges are not always suitable for automatic control. | Optional single clauses in Steps 3 and 5. |
| 14 | PDC-37 | Eq. (107) | minor | The source writes the law as $q\sim k^v$. The note uses $R^{v-1}$ without stating the equivalence, which the notation rule asks for. The law also gives $f(0)=1/R$ (2 % for $R=50$, matching the ≈2–3 % intercept in the figure), so a real valve departs from it at closure. | After the reason add: "Equivalently $q\propto R^{v}$, so the base is the rangeability; at $v=0$ the law gives $f=1/R$, the minimum controllable flow, and a real valve departs from it as it shuts." |
| 15 | PDC-34 | Step 4 | minor (optional) | ZN PI on the three tanks has GM 1.51 but phase margin only 14.4°, which explains the slow, oscillatory decay better than the gain margin does. | Optional: "…gain margin 1.5 but phase margin only 14°, which is why the oscillation lingers." |
| 16 | PDC-39 | Figure `PDC-39-nichols-chart.png` | minor (cosmetic) | The scan keeps a handwritten "N49" chart number in the top-right corner. It is harmless but is a source artefact. | Optionally recrop to exclude it. |

Observation (not a finding): PDC-34 Steps 3–4, PDC-35 Steps 4–5 and PDC-39 Steps 5–6 present the numerical examples as Derivation steps rather than separate "worked example" sections. This matches the convention of the already-reviewed PDC notes (e.g. PDC-24, PDC-25), so I have not flagged it.

No algebra or sign errors were found in eqs. (102)–(113). Every derivation checked:

- Quarter decay: decay ratio = overshoot² for second order.
- Inflexion conditions: example 1, $e^{-0.3t'}=0.4$; three tanks, $y''\propto(2t\tau_t-t^2)e^{-t/\tau_t}$.
- CC table: matches the source.
- Orifice and thermowell equations.
- Equal-percentage integration.
- Cascade algebra (108)–(111): matches the source and the block-diagram reduction.
- $A_c$ modulus identity.
- Phase derivation via $A_O/(e^{-i\phi_O}+A_O)$, apart from the quadrant issue in finding 1.

## Confirmed numbers (independent script)

| Quantity | Note | Computed |
|---|---|---|
| Quarter decay ζ, overshoot | 0.215, 0.5 | 0.21545, 0.5000 |
| ZN example $\omega_c$, $P_u$ | 0.431 rad/min, 14.6 min | 0.43117, 14.572 |
| AR, $K_u$ | 0.319, 3.14 | 0.31867, 3.1380 |
| ZN PI $K_c$, $\tau_I$ | 1.43, 12.1 min | 1.4264, 12.144 |
| ZN PI margins on true process | GM 1.9, PM 55° | GM 1.912, PM 55.4° (rounded settings: 1.906, 55.1°) |
| Three tanks $K_u$, $P_u$ | 210.5, 18.1 min | 210.53, 18.138 |
| ZN PI three tanks | 95.7, 15.1 min | 95.694, 15.115 |
| Closed-loop roots | −0.493, −0.061, −0.023±0.253i | −0.4931, −0.0605, −0.02318±0.2529i |
| Dominant period, amplitude ratio/cycle | 24.8 min, 0.56 | 24.84 min, 0.562 |
| First two peaks, ratio | 0.291, 0.121, 0.42 | 0.2913 (at 12.7 min after step), 0.1208, 0.415 |
| ZN three-tank GM | 1.5 | 1.508 (PM 14.4°) |
| CC ex. 1 inflexion $t'$, $t$, $y$, slope | 3.05, 6.05 min, 0.240, 0.1086 | 3.0543, 6.0543, 0.23996, 0.10858 |
| $t_d$, $\tau$ | 3.84, 9.21 min | 3.8442, 9.2101 |
| CC PI | 2.24, 6.92 min | 2.2396, 6.9254 |
| CC PI margins, ex. 1 | GM 1.05, PM 3° | GM 1.045, PM 3.3° (time-domain simulation with exact delay: slowly decaying oscillation, consistent) |
| Three-tank valve gain | 0.038 | 0.0380 |
| Three-tank inflexion $y$, slope | 0.323, 0.0541 | 0.32332, 0.054134 |
| $t_d$, $\tau$ | 4.03, 18.5 min | 4.0274, 18.473 |
| CC PI three tanks | 111, 9.2 min | 110.83, 9.2404 |
| CC GM, dominant poles | 0.97, +0.0016±0.263i | 0.9705 (PM −0.9°), +0.001605±0.26343i (rounded 111/9.2: GM 0.966, +0.00188±0.2636i). Unstable whether rounded or not; confirmed by exact polynomial roots |
| FOPDT-fit $K_u$ | 207 | 206.69 (ultimate period 14.90 min vs true 18.14) |
| Equal-percentage R = 50 | 14 %, 46 % | 14.14 %, 45.73 % |
| Inner $\omega_c$, $K_u$, $K_{cII}$ | 8.443, 8.50, 4.25 | 8.4434, 8.5024, 4.2512 |
| Table at 0.5/0.6/0.7/0.8 rad/s | see note | φ_O −32.29/−37.84/−43.01/−47.83°; A_O 3.801/3.644/3.482/3.319; φ_c −6.56/−7.88/−9.20/−10.52°; A_c 0.8127/0.8141/0.8158/0.8178; φ_I −142.5/−157.2/−171.3/−185.1°; AR_I/K_cI 0.1594/0.1338/0.1154/0.1014. All agree (the source's 3.65 at 0.6 rad/s is a rounding slip; the note's 3.64 is correct) |
| Primary $\omega_c$, AR/K, $K_u$, $P_u$ | 0.763, 0.106, 9.42, 8.2 s | 0.76301, 0.10617, 9.419, 8.235 |
| ZN PID primary | 5.5, 4.1 s, 1.0 s | 5.541, 4.117, 1.029 |
| Inner phase open vs closed at 0.763 | 46°, 10°, gain 0.82, saved 36° | 46.09°, 10.03°, 0.817, 36.06° |
| Single loop without cascade $P_u$ | 11.2 s | 11.189 s ($K_u$ 6.54) |

## Figures

All 14 figures open and match their captions: servo criteria; ZN three-tank response (first peak ≈4.29 % at ≈23 min, consistent with the simulated 0.291 at 12.7 min after the 10-min step); tangent construction; example reaction curve (dead time ≈3 min, final 1); three-tank reaction curve (4 % → 4.38 %, ≈4.12 % at 10 min, matching $y/y_\infty=0.323$); loop anatomy; control valve; valve characteristics (equal-percentage ≈14–15 % at 50 %, ≈2–3 % at 0 %, consistent with $R\approx50$); PFD/P&ID; cascade reactor; cascade block diagram; reduced cascade; cascade example; Nichols chart.

## Verdict

**PASS after fixes.** Every number quoted in PDC-33 to PDC-39 is confirmed to the stated precision. This includes the author's claim that Cohen–Coon PI is marginally unstable on the three-tank loop (GM 0.97, slowly growing poles), which holds for both rounded and unrounded settings. No algebra or sign errors were found. Findings 1–4 and 7 should be fixed before marking U13–U15 reviewed:

- 1: the atan2 quadrant for eq. (113).
- 2: the cascade stability statement.
- 3: the CC aggressiveness mechanism.
- 4: the undefined $T$ clashing with the figure's period label.
- 7: the missing chapter-4 enhancement table.

The rest are minor.
