# Process Dynamics and Control: chapters 3–5 production record

27 November 2026. Author: Claude. PDC-U9–U21 written and author-verified as **PDC-23–53** in topic folders 09–21, with equation labels 72–140 continuing the reviewed PDC-01–22 numbering. **Independent cross-review (AGENTS.md) has not yet been done.** Short notes remain separate; no complete-section merge was requested. Detailed page-by-page visual reading: [PDC-chapters3-5-source-reading.md](PDC-chapters3-5-source-reading.md).

## Sources and coverage

Added by Xavier on 27 November 2026, unchanged in `other/sources/Process Dynamics and Control/`: `PDC MT26 Ch3 v1.pdf` (40 pp, feedback control), `Ch4 v1.pdf` (28 pp, advanced control), `Ch5 v1.pdf` (17 pp, process control strategy) and `Nichols chart.pdf` (1-page rotated scan). All 86 pages were read visually from page images; the text layer was used only for locating content. The Nichols chart belongs to the chapter 4 cascade-tuning example.

| Unit | Topic folder | Source pages | Notes |
|---|---|---|---|
| U9 | 09 Feedback loops and proportional control | Ch3 p1–6, 10–11, 20–21 | PDC-23 closed-loop algebra; PDC-24 P control, offset, ultimate gain |
| U10 | 10 Integral and derivative action | Ch3 p7–15 | PDC-25 PI; PDC-26 PID, derivative kick, windup; PDC-27 gain units, PB, direct/reverse |
| U11 | 11 Frequency response and Bode plots | Ch3 p15–20 | PDC-28 frequency response theorem; PDC-29 Bode plots |
| U12 | 12 Frequency-domain stability | Ch3 p20–26, 34 | PDC-30 Bode criterion; PDC-31 margins; PDC-32 Nyquist |
| U13 | 13 Controller tuning | Ch3 p27–34 | PDC-33 performance criteria; PDC-34 Ziegler–Nichols; PDC-35 Cohen–Coon |
| U14 | 14 Control-loop hardware | Ch3 p35–40 | PDC-36 loop anatomy, sensors; PDC-37 valves, controllers, P&ID letters |
| U15 | 15 Cascade control | Ch4 p1–7 + Nichols chart | PDC-38 structure and algebra; PDC-39 tuning with the Nichols chart |
| U16 | 16 Feedforward and ratio control | Ch4 p7–16 | PDC-40 dynamic FF; PDC-41 static FF + feedback; PDC-42 ratio control, FF criteria |
| U17 | 17 Level control and nonlinear processes | Ch4 p16–20 | PDC-43 level control; PDC-44 pH and gain scheduling |
| U18 | 18 Loop interaction and the RGA | Ch4 p20–28 | PDC-45 gain matrix; PDC-46 RGA, pairing, predictive control |
| U19 | 19 Control degrees of freedom | Ch5 p1–5 | PDC-47 DOF and vaporiser; PDC-48 three-phase separator |
| U20 | 20 Flash drum control | Ch5 p6–11 | PDC-49 adiabatic flash; PDC-50 non-adiabatic flash |
| U21 | 21 Control strategies for units and plants | Ch5 p11–17 | PDC-51 absorber, exchangers; PDC-52 distillation; PDC-53 plantwide guidelines |

Not turned into notes: chapter 1's administration; the sensor-type catalogue is condensed; the 4.11 RGA proof (marked non-examinable) is included in condensed form within PDC-46.

## Gaps filled (blank spaces and "exercise" prompts in the source)

- Ch3 p6 "check the steady states": offsets and valve endpoints for $K_c$ = 0, 10, 50, 100 computed (4.98/4.71/4.34/4.20 %; 50.0/42.9/33.1/29.6 % open) and matched to the plotted curves.
- Ch3 p15 derivative-on-measurement transfer functions derived.
- Ch3 p16 tank-temperature question answered with $10/\sqrt{1+\omega^2\tau^2}$ °C (9.95, 7.07, 1.0 °C at $\omega\tau$ = 0.1, 1, 10).
- Ch3 p24 graphical Bode exercise completed analytically ($\mathrm{AR}/K_c$ = 0.00475 at 0.3464 rad/min).
- Ch3 p32–33 Cohen–Coon examples (blank) fully worked from the generating models: tangent parameters, CC PI settings, comparison with ZN, margins on the true process.
- Ch4 p6 Nichols-formula exercise derived; p18 "physical explanation" of zero servo offset under P level control given; p24–25 gain-matrix and RGA tables filled; p27 hydrocracker pairings answered by enumerating all permutations.
- Ch5 p3 "or …" alternative vaporiser assignments given with reasons.
- Added interpretation throughout: amplitude ratio per cycle and periods from root tables, slowest-mode decay rates for PI/PID settings, phase-margin dead-time tolerance (2.3 min), inner-loop phase removed by cascade (46° → 10°), pH gain variation (≈9 to ≈1.9×10⁶), exchanger process-flow gain reduction (illustrative numbers, stated as such).

## Corrections and qualifications (reported to Xavier)

1. **Ch3 p26 margin example:** with the printed gain $0.01e^{-2s}/((0.3s+1)(0.2s+1))$, $|G_{OL}(i\omega_c)|$ = 0.050 (GM ≈ 20), not 0.5. Both printed results (AR 0.5 at 0.876 rad/min; phase −2.243 rad at 0.391 rad/min) are reproduced exactly with gain **0.1**, so 0.01 is a typo. The note uses 0.1: GM = 2.0, $\omega_{gc}$ = 0.389 rad/min, PM = 51.6° (source 0.391 and 51.5° from rounding).
2. **Cohen–Coon is unsafe on these examples.** CC PI on the p29 process gives GM 1.05 / PM 3°; on the three tanks it gives GM 0.97 (dominant poles +0.0016 ± 0.263i, slowly growing). Stated in PDC-35 as a computed result; consistent with the source's own warning and with external sources.
3. **ZN on the three tanks is not quarter decay:** dominant-pair amplitude ratio per cycle 0.56; simulated first two peaks ratio 0.42.
4. Second-order phase formula given with `atan2`; the plain $-\tan^{-1}(2T\omega\zeta/(1-T^2\omega^2))$ is in the wrong quadrant above $\omega T=1$.
5. ZN example rounding: $K_u$ = 3.14, $P_u$ = 14.57 min → PI $K_c$ = 1.43, $\tau_I$ = 12.1 min (source 1.4, 12.2). Three-tank ZN $K_c$ = 95.7 (source 95). Cascade primary $K_u$ = 9.42 (source 9.43 from table interpolation).
6. Three-tank valve gain kept at the design value 0.038, with a note that the consistent linearisation gives 0.0384 (PDC-22).
7. Distillation scheme naming: the source's "energy balance" scheme (levels on D and B) is what Skogestad calls LV and labels the "material balance" configuration. PDC-52 compares structures and flags the naming conflict. The source's King guidance agrees with Skogestad's largest-flow rule.
8. The source's linear-valve guidance (valve ΔP a large share of system ΔP) was checked and is correct; no change.
9. Direct/reverse naming conventions differ between texts; PDC-27 states the physical sign test.

## External sources actually opened

| Source | Used for |
|---|---|
| [Wikipedia: Ziegler–Nichols method](https://en.wikipedia.org/wiki/Ziegler%E2%80%93Nichols_method) | ultimate-gain procedure, quarter-decay target, aggressiveness |
| [Wikipedia: Relative gain array](https://en.wikipedia.org/wiki/Relative_gain_array) | Hadamard-product formula, row/column sums, scale invariance |
| [Wikipedia: Nichols plot](https://en.wikipedia.org/wiki/Nichols_plot) | axes and closed-loop contours |
| [Wikipedia: Nyquist stability criterion](https://en.wikipedia.org/wiki/Nyquist_stability_criterion) | Z = N + P, argument principle, delays, open-loop unstable case |
| [Wikipedia: Integral windup](https://en.wikipedia.org/wiki/Integral_windup) | windup mechanism; conditional integration, clamping, back-calculation |
| [Wikipedia: Bode plot](https://en.wikipedia.org/wiki/Bode_plot) | asymptote rules, corner −3 dB/−45°, margin definitions |
| [APMonitor: Cascade control](https://apmonitor.com/pdc/index.php/Main/CascadeControl) | inner loop faster; when cascade helps |
| [LibreTexts (Woolf): PID tuning via classical methods](https://eng.libretexts.org/Bookshelves/Industrial_and_Systems_Engineering/Chemical_Process_Dynamics_and_Controls_(Woolf)/09%3A_Proportional-Integral-Derivative_(PID)_Control/9.03%3A_PID_Tuning_via_Classical_Methods) | Cohen–Coon tangent construction, quarter-decay aim, instability risk |
| [Spirax Sarco: Control valve characteristics](https://www.spiraxsarco.com/learn-about-steam/control-hardware-electric-pneumatic-actuation/control-valve-characteristics) | equal-percentage law $R^{v-1}$, rangeability, installed characteristic |
| [Ponton, Edinburgh control course: adiabatic flash answer](https://www.homepages.ed.ac.uk/jwp/control06/controlcourse/restricted/course/answers/third/answer3.html) | flash DOF and pairing verdicts (agrees with PDC-49) |
| [Skogestad, "The dos and don'ts of distillation column control" (2006)](https://skoge.folk.ntnu.no/prost/proceedings/distillation06/CD-proceedings/paper003.pdf) | LV/DV naming, largest-flow rule for level, temperature loop |

Not retrieved: three guessed LibreTexts URLs (control valves, P&ID notation, degrees of freedom) returned 404 and were not used. The Skogestad PDF returned binary to the fetch tool and was read by local text extraction in an isolated process. Search-result lists were not treated as sources.

## Verification

- `other/work/scratch/pdc/verify_ch3_5.py` recomputes every number quoted (results in `numerical-verification-ch3.json`, `-ch4.json`, `-extra.json`). Includes polynomial roots, Euler simulations of the three-tank loop under P/PI/PID, analytical tangent construction cross-checked numerically, margins by frequency sweep with phase unwrapping, cascade crossover by direct complex arithmetic (Nichols formula asserted equal to $G/(1+G)$), partial-fraction identities asserted at sample points, pH curve and RGA by matrix inversion.
- Figures: 54 crops from chapters 3–5 plus the Nichols chart rotated upright (`crop_ch3_5.py`, rectangles in `crops-ch3-5.json`); every crop opened and checked visually, five recropped (clipped labels or stray text). 55 figures used, none unused.
- Equation labels 1–140 continuous across PDC-01–53; no dangling references.
- Publication: `publish_pdc.py` (extended to 21 topics with per-topic review status) wrote both editions: 75 Markdown files each, 620 links resolving, 65 figures decoded, relocation test passed. Previously reviewed PDC-01–21 unchanged; PDC-22 and topic 08 README gained only Next links.
- Repository checks: `check_inline_math.py` (803 files), `check_all_subject_math.mjs` (11,575 formulas, 0 errors, native/GitHub parity), `check_all_reading_notes.mjs` (325 pages, 5,919 links, 0 failures).
- Not done: independent cross-review; browser or Obsidian runtime rendering (static KaTeX/marked checks only).
