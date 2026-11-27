# PDC-U16 to U21 cross-review (PDC-40 to PDC-53)

27 November 2026. Independent reviewer: Claude (separate session from the author). No note, draft, script or published file was edited.

## Scope

Canonical drafts `other/work/drafts/Process Dynamics and Control/PDC-40 …` to `PDC-53 …` (equation labels 114–140), their 25 figures in `notes/03 - Process Dynamics and Control/figs/PDC-4*.png` and `PDC-5*.png`, against `PDC MT26 Ch4 v1.pdf` pages 7–28 and `PDC MT26 Ch5 v1.pdf` pages 1–17.

## Method

- All 39 source pages read visually as page images (Read tool, `pages` parameter). The text layer was not used.
- Every equation re-derived by hand: the feedforward compensator and FOPDT lead–lag (114–116); static FF gain, parallel path, closed loop and both partial-fraction inversions (117–120); ratio-loop gain (122); level-loop transfer functions, step responses, PI quadratic and $\zeta=\tfrac12\sqrt{K_c\tau_I/A}$ (123–126); pH charge balance and positive root (127); gain matrix and controllability (129–130); 2×2 RGA, $\lambda_{12}=1-\lambda_{11}$, general $\lambda_{ij}=K_{ij}(K^{-1})_{ji}$ and the row/column-sum proof (131–133); vaporiser balances and product-rule reduction (134–136); flash balances and DOF counts (137–139); exchanger outlet temperature (140).
- Every number recomputed with an independent script, `other/work/reviews/PDC-U16-U21-crossreview.py`, output `PDC-U16-U21-crossreview.json` (numpy/scipy; author's `verify_ch3_5.py` not imported or consulted). Partial fractions were checked at complex sample points; peaks found by numerical optimisation and analytically; the PI damping formula and stability checked on 200 random $(A,K_c,\tau_I)$; pH evaluated with a cancellation-free root; all 24 hydrocracker pairings enumerated.
- All 25 figures opened (montaged) and compared with the source and with the note's description of each controller-to-valve connection.
- Rule checks by grep: six headings in order in all 14 notes; no mention of lecture/slides/PDF/lecturer/course/handout or named textbooks; no callouts, wikilinks or exam cues; tags 114–140 continuous after PDC-39's (113); every "equation (n)" reference resolves; unit superscripts inside maths; link sections are 1–2 prose sentences.
- Draft-vs-published comparison for all 14 notes: differences are only navigation lines and GitHub maths formatting.
- External check for the distillation naming claim: Skogestad, "The dos and don'ts of distillation column control" (local text extraction of the PDF already in the session scratchpad): it calls LV the "material balance" configuration and DV/LB "energy balance", which confirms the PDC-52 naming-conflict statement.

## Findings

No algebra, sign or numerical errors were found. All equations and quoted numbers are correct. The findings concern explanation, internal consistency and notation.

| # | Note | Quote / location | Severity | Finding | Suggested fix |
|---|---|---|---|---|---|
| 1 | PDC-43 | Motivation, "Tight versus averaging control", last sentence: "PI control with low gain and long integral time is used for both objectives, with different settings." | should-fix | Contradicts the paragraph's opening ("Tight level control, with high gain") and the source (high gain for tight control). Low gain with long integral time is the averaging setting only. | "PI control is used for both objectives with different settings: high gain for tight control, and low gain with a long integral time for averaging control." |
| 2 | PDC-49 | Motivation, "Interaction is not always fatal": "Interaction is harmful when it reverses or dominates the direct effect, as in the liquid-rate scheme (b)." | should-fix | Overstates the conclusion. The Derivation (correctly following the source) says scheme (b) "might work with a different strategy, but needs detailed analysis", and the source calls it "harder to assess" because the level loop's action can either oppose or help the pressure loop. | "Interaction is harmful when it can reverse or dominate the direct effect, as it may in the liquid-rate scheme (b), whose outcome depends on how the two loops' actions combine and so needs detailed analysis." |
| 3 | PDC-51 | Step 1, *Poor* bullet: "The change must pass up the whole column before it is measured. Gas has little holdup and moves quickly, so the delay is moderate, but the response is still indirect." | should-fix | Incomplete mechanism. The gas transit is quick, but the outlet gas leaves the lean end close to equilibrium with the entering liquid, so its composition shifts fully only once the liquid composition on every tray has changed. That is slow and gives a small gain. As written, the bullet implies that the delay is short and does not explain why the scheme is poor. | "The gas reaches the analyser quickly, so a small part of the response appears soon. But the gas leaves the top close to equilibrium with the entering liquid, so its composition changes fully only after the liquid on every tray has changed composition. The response is therefore slow, with a small gain." |
| 4 | PDC-52 | Motivation, second bullet: "If the reflux ratio $R/D$ is large …" and "For low $R/D$" | should-fix | Notation clash. Step 1 defines reflux as $L$ ("reflux $L$ (or reflux ratio)") and the naming paragraph uses "LV". $R$ is undefined here, and in PDC-42 $R$ is the flow ratio $F_M/F_W$. | Replace both with "$L/D$": "If the reflux ratio $L/D$ is large …" and "For low $L/D$ …". |
| 5 | PDC-47 | Step 1: "($F=C-P+2=1-2+2$)" | minor | $F$ is also the feed mass flow in (134)–(135), defined in the next step. | Write "(phase-rule degrees of freedom $C-P+2=1-2+2=1$)" or use $F_{\text{Gibbs}}$. |
| 6 | PDC-44 | Overview: "slope at neutrality is about $10^5$ times its slope far from neutrality"; Step 2: "about $1.9\times10^6$ at $r=0.1$" | minor | Computed slopes: 9.10 at $r=0.05$, 1.974×10⁶ at $r=0.1$, ratio 2.17×10⁵. The value "1.9×10⁶" truncates the computed 1.97×10⁶, which rounds to 2.0×10⁶. | Overview: "about $2\times10^5$ times its slope at $r=0.05$". Step 2: "about $2.0\times10^6$ at $r=0.1$". |
| 7 | PDC-44 | Step 3 heading "**Step 3: gain scheduling.**" followed by "When only $K_c$ is varied, the scheme is called gain scheduling." | minor | The heading names the whole scheme (all three settings scheduled) "gain scheduling" and then reserves the term for the $K_c$-only case. | Heading: "**Step 3: scheduled tuning.**" |
| 8 | PDC-51 | Step 3: "If the coefficient scales as $\dot m^{0.8}$, the number of transfer units varies only as $\dot m^{-0.2}$" | minor | The $\dot m^{-0.2}$ result assumes $U$ is set by the tube-side coefficient alone (condensing-steam resistance negligible). This assumption is not stated. | "If the tube-side film controls $U$ (condensing steam has a much higher coefficient) and it scales as $\dot m^{0.8}$, the number of transfer units varies only as $\dot m^{-0.2}$ …" |
| 9 | PDC-51 | Motivation, "Exchanger choice": "The mixed outlet still receives exactly the duty it needs; the price is the larger exchanger area, which is why the scheme is attractive mainly where that area already exists." | minor | Unclear wording ("the mixed outlet receives duty"). | "No energy is wasted: the exchanger simply transfers heat to a smaller flow. The price is the extra area needed for the heated stream to approach $T_{sat}$, so the scheme is attractive mainly where that area already exists." |
| 10 | PDC-41 | Motivation, "Stability is unchanged": "Both cases share the characteristic equation $20s+3=0$, a single pole at $-0.15$." | minor | Both responses also contain $e^{-t/10}$. That mode comes from the disturbance lag, which is outside the loop. Without saying so, a reader may think the system has a second closed-loop pole. | Add: "The $(10s+1)$ factor, and the $e^{-t/10}$ term, belong to the disturbance path outside the loop, so they are the same with or without feedback." |
| 11 | PDC-43 | Overview: "A tank with a pumped or valve-controlled outflow is an integrator" | minor | A gravity-drained tank with a fixed valve is self-regulating. The integrator needs an outflow that is independent of level. | "A tank whose outflow is set independently of level (pumped, or flow-controlled) is an integrator …" |
| 12 | PDC-49 | Liquid rate (a): "To lower $p$, open $G$; the level then drops" | minor | The note gives no mechanism for the level drop. Opening $G$ removes vapour, not liquid, so a reader may ask why the level falls. | "To lower $p$, open $G$; the lower pressure flashes some liquid, so the level drops …" |
| 13 | PDC-53 | Guideline 2: "Each flow needs a control valve, a pump or a continuity path that determines it." | minor | A centrifugal pump does not set the flow; only a valve (or a positive-displacement pump) or continuity does. | "Each flow needs a control valve (or a metering, positive-displacement pump) or a continuity path that determines it." |
| 14 | PDC-40 | Step 4: "its initial output is $-\tfrac12\times\tfrac{20}{10}=-1$ per unit disturbance" | minor | "Initial" means just after the 3-unit delay. | "its output just after the 3-unit delay is …" |
| 15 | PDC-45 | Coverage | minor | The source's motivating question (top-column pressure by condenser coolant or by vapour product) is not mentioned. It is optional, because PDC-52 states that pressure is normally controlled by condenser duty. | Optional: one sentence in the Overview. |

## Figures

All 25 crops are clean and match the source and the note text. Connections checked against the note:

- **PDC-51 absorber.** Good: FC on liquid in, PC on gas out, LC on liquid out, AC on liquid out to the gas-in valve. Poor: AC on gas out to the gas-in valve. Bad: AC on liquid out to the liquid-in valve, FC on gas in. All three match the note.
- **PDC-50 schemes.** (a) FC on vapour, PC to the feed valve, TC on liquid outlet to steam. (b) FC on feed, PC to steam, RC from FI on liquid to FC on vapour. (c) PC on vapour, RC from FI on vapour to FC on feed, TC to steam. The inventory valve is shaded on the liquid line in all three. All match.
- **PDC-49 pairs.** The variants and the shaded inventory valves match.
- **PDC-52.** In the energy-balance scheme, the drum LC goes to the distillate FC, the base LC to the bottoms FC, the column signals to the reflux and steam FCs, and PC to coolant. In the material-balance scheme, the drum LC goes to the reflux FC and a column signal to the distillate FC. Both match.
- **Others.** PDC-48, PDC-45, the PDC-42 ratio schemes, the PDC-43 loop with the −1 block and the PDC-41 response curves all match. The plotted values at $t=50$ (≈0.34 and ≈0.006) agree with the computed 0.3393 and 0.0062.

## Confirmed numbers (from the JSON)

| Quantity | Note | Recomputed |
|---|---|---|
| FF compensator: gain, delay, output after delay | −1/2, 3, −1 | −0.5, 3, −1.0 (2× final) |
| Static FF peak | 0.148 at 8.1 | 0.14815 at 8.1093 ($\ln1.5/0.05$) |
| Feedback-only peak | 0.417 at 13.9 | 0.41667 at 13.863 ($\ln2/0.05$) |
| Offsets | 1/3; 0 | 0.33333 = $K_d/(1+K_cK_p)$; 0 |
| Closed-loop pole | −0.15 | −0.15 |
| Ratio-loop gain at half throughput | 2× | 2.0 |
| Level example $K_c$, $A/K_c$ | 0.4 $\mathrm{m^2/min}$, 5 min | 0.4, 5.0 |
| PI damping and stability | $\zeta=\tfrac12\sqrt{K_c\tau_I/A}$, stable | confirmed (200 random cases) |
| pH at r = 0.05, 0.09, 0.099, 0.100, 0.101, 0.11, 0.20 | 1.32, 2.04, 3.04, 7.00, 10.96, 11.95, 12.92 | 1.322, 2.037, 3.041, 7.000, 10.958, 11.955, 12.921 |
| Local pH gains at r = 0.05, 0.099, 0.101, 0.1 | ≈9, ≈430, ≈430, ≈1.9×10⁶ | 9.10, 434.7, 433.9, 1.974×10⁶ (see finding 6) |
| 1 % base-flow change, at r = 0.1 and 0.05 | "several units", "< 0.01" | 3.96, 0.0046 |
| 2×2 example: det, Λ, closed gain | 2, [[3,−2],[−2,3]], ⅓ of open | 2, [[3,−2],[−2,3]], 2/3 vs 2 |
| Distillation det K, λ11, closed reflux gain | −0.0972, 1.029, 0.486 | −0.0972, 1.02881, 0.486 |
| Hydrocracker: number of all-positive permutations | 3 | 3: (u1,u3,u2,u4), (u1,u4,u2,u3), (u3,u4,u2,u1) |
| Hydrocracker best pairing | y1–u1, y2–u4, y3–u2, y4–u3 | same (best by Σ\|λ−1\| = 2.637 and by max\|ln λ\|) |
| DOF: Gibbs, vaporiser, binary/ternary adiabatic flash, heated flash, 4! | 1, 3, 3, 3, 4, 24 | 1, 3, 3, 3, 4, 24 |
| Exchanger outlet; sensitivities; ratio | 121 °C; −43.5, −8.7 K; ≈5 | 120.99; −43.51, −8.70; 5.00 |

## Verdict

**PASS after fixes.** The equations, numbers, figures, structure and rules are all correct. Apply findings 1–4 (should-fix). Findings 5–15 are minor improvements at the author's discretion. Then re-publish both editions so that the drafts and the published notes stay identical.
