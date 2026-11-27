[Previous](<PDC-38 - Cascade control - structure and closed-loop algebra.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<../16 - Feedforward and ratio control/PDC-40 - Dynamic feedforward control.md>)

<!-- note-content:start -->
# PDC-39: Tuning a cascade with the Nichols chart

## Overview

Assumed: cascade closed-loop algebra, the Bode criterion and Ziegler–Nichols tuning.

A cascade is tuned from the inside out. The inner loop is tuned on its own. The outer loop then sees the inner loop's closed-loop response $`G/(1+G)`$, which the Nichols chart reads directly from the inner open-loop amplitude and phase. In the worked example the inner loop takes proportional gain 4.25. The outer loop then has ultimate gain 9.42 and ultimate period 8.2 s, giving Ziegler–Nichols PID settings $`K_c=5.5`$, $`\tau_I=4.1`$ s and $`\tau_D=1.0`$ s. The closed inner loop strips about 36° of phase lag from the outer loop's critical frequency, which is why cascade allows a faster outer loop.

## Intuition

Seen from the primary controller, the closed inner loop is a box that converts a requested setpoint into the secondary variable. A well-tuned inner loop follows slow requests almost exactly, with nearly unit gain and very little lag. The outer loop therefore sees the slow primary process plus an almost transparent inner element, rather than the full lag and delay of the inner process. Evaluating that box at each frequency is the job of the Nichols chart.

## Derivation

**Step 1: the process.** Primary and secondary processes are


```math
G_{pI}=\frac{e^{-2s}}{10s+1},\qquad G_{pII}=\frac{e^{-0.2s}}{s+1},
```


with time in seconds, perfect measurements ($`G_{mI}=G_{mII}=1`$) and an ideal valve. The secondary loop uses P control and the primary loop full PID, both tuned by Ziegler–Nichols.

![Cascade with secondary and primary loops for the worked example](../figs/PDC-39-cascade-example.png)

**Step 2: tune the secondary loop.** Its open loop is $`G_{OLII}=K_ce^{-0.2s}/(s+1)`$. The phase crossover satisfies


```math
-\pi=-0.2\omega_c-\tan^{-1}\omega_c\ \Rightarrow\ \omega_c=8.443\ \mathrm{rad/s},\qquad K_u=\sqrt{\omega_c^2+1}=8.50.
```


*Reason:* the lag's amplitude ratio is $`1/\sqrt{\omega^2+1}`$ per unit gain; setting $`K_u/\sqrt{\omega_c^2+1}=1`$ gives $`K_u`$. Ziegler–Nichols P control uses a gain margin of 2, so $`K_{cII}=4.25`$.

**Step 3: write the primary open loop.** For Ziegler–Nichols design, the primary controller is first a pure gain $`K_{cI}`$:


**Equation (112)**

```math
G_{OLI}=K_{cI}\left(\frac{G}{1+G}\right)\frac{e^{-2s}}{10s+1},\qquad G=G_{OLII}=\frac{4.25e^{-0.2s}}{s+1}.
```


**Step 4: derive the Nichols relations.** Let $`G(i\omega)=A_Oe^{i\phi_O}`$ and $`G/(1+G)=A_ce^{i\phi_c}`$. Then


```math
A_c=\frac{A_O}{|1+A_Oe^{i\phi_O}|}=\frac{A_O}{\sqrt{1+2A_O\cos\phi_O+A_O^2}},\qquad\phi_c=\phi_O-\arg(1+A_Oe^{i\phi_O}).
```


*Reason:* $`|1+A_Oe^{i\phi_O}|^2=(1+A_O\cos\phi_O)^2+A_O^2\sin^2\phi_O=1+2A_O\cos\phi_O+A_O^2`$. For the phase, multiply numerator and denominator by $`e^{-i\phi_O}`$: $`G/(1+G)=A_O/(e^{-i\phi_O}+A_O)=A_O/((A_O+\cos\phi_O)-i\sin\phi_O)`$. The argument of this expression is minus the argument of its denominator:


**Equation (113)**

```math
\phi_c=\tan^{-1}\!\left(\frac{\sin\phi_O}{A_O+\cos\phi_O}\right).
```


The inverse tangent must be taken in the quadrant of the point $`(A_O+\cos\phi_O,\ \sin\phi_O)`$, that is $`\phi_c=\operatorname{atan2}(\sin\phi_O,\ A_O+\cos\phi_O)`$. When $`A_O<-\cos\phi_O`$ (small gain near $`-180°`$) the closed-loop phase lies below $`-90°`$, which the principal value would miss. In this example $`A_O+\cos\phi_O>0`$, so the principal value is correct.

The Nichols chart plots contours of $`A_c`$ and $`\phi_c`$ against axes of $`A_O`$ (logarithmic) and $`\phi_O`$, so both can be read at once.

![Nichols chart: open-loop gain A_O against open-loop phase with contours of closed-loop gain A_c and phase phi_c](../figs/PDC-39-nichols-chart.png)

**Step 5: evaluate at one frequency.** At $`\omega=0.5\ \mathrm{rad/s}`$: $`\phi_O=-0.2\omega-\tan^{-1}\omega=-0.5636\ \mathrm{rad}=-32.3°`$ and $`A_O=4.25/\sqrt{\omega^2+1}=3.80`$. The chart, or equation (113), gives $`\phi_c=-6.6°`$ and $`A_c=0.813`$. Adding the primary factors gives the primary open-loop phase $`\phi_I`$ and amplitude ratio $`\mathrm{AR}_I`$ of $`G_{OLI}`$:


```math
\phi_I=\phi_c-2\omega-\tan^{-1}(10\omega)=-143°,\qquad\frac{\mathrm{AR}_I}{K_{cI}}=\frac{A_c}{\sqrt{100\omega^2+1}}=0.159.
```


**Step 6: repeat and locate the crossover.**

| $`\omega`$ (rad/s) | $`\phi_O`$ (°) | $`A_O`$ | $`\phi_c`$ (°) | $`A_c`$ | $`\phi_I`$ (°) | $`\mathrm{AR}_I/K_{cI}`$ |
|---|---|---|---|---|---|---|
| 0.5 | −32.3 | 3.80 | −6.6 | 0.813 | −143 | 0.159 |
| 0.6 | −37.8 | 3.64 | −7.9 | 0.814 | −157 | 0.134 |
| 0.7 | −43.0 | 3.48 | −9.2 | 0.816 | −171 | 0.115 |
| 0.8 | −47.8 | 3.32 | −10.5 | 0.818 | −185 | 0.101 |

Solving $`\phi_I=-180°`$ numerically gives $`\omega_c=0.763\ \mathrm{rad/s}`$ with $`\mathrm{AR}_I/K_{cI}=0.106`$, so


```math
K_u=\frac{1}{0.106}=9.42,\qquad P_u=\frac{2\pi}{0.763}=8.2\ \mathrm{s}.
```


Ziegler–Nichols PID settings for the primary controller are $`K_c=K_u/1.7=5.5`$, $`\tau_I=P_u/2=4.1`$ s and $`\tau_D=P_u/8=1.0`$ s.

## Motivation and explanation

**What the inner loop does to the outer loop.** At the primary critical frequency of 0.763 rad/s, the open inner path $`e^{-0.2s}/(s+1)`$ alone would add 46° of lag. Closed under proportional control, the inner loop contributes only 10°, with gain 0.82. The 36° saved lets the outer loop reach a higher frequency before its phase reaches −180°. Without cascade, a single controller on the whole path $`e^{-2.2s}/((s+1)(10s+1))`$ would have ultimate period 11.2 s; with cascade it is 8.2 s. The outer loop can therefore act faster, in addition to the inner loop rejecting secondary disturbances directly.

**Reading the chart.** Near the origin of phase and at large $`A_O`$, the contours show $`A_c\to1`$ and $`\phi_c\to0`$: high inner-loop gain makes the inner loop transparent. Near $`A_O=1`$ and $`\phi_O=-180°`$ the contours crowd together and $`A_c`$ becomes large, which is the closed-loop resonance of a loop close to instability. The inner loop here operates where $`A_O\approx3`$–4 and $`\phi_O\approx-30°`$ to $`-50°`$, comfortably away from that region. The closed-loop gain stays close to its steady value $`4.25/(1+4.25)=0.81`$, below 1 because proportional control leaves a steady inner offset.

**Precision.** Readings from a printed chart carry a few percent uncertainty; computing equation (113) directly is more precise. The chart is valuable because it shows the whole map at once, including how close the inner loop is to the resonant region.

**Assumptions.** Both loops are linear with perfect measurements and valve. The Ziegler–Nichols settings are first estimates and inherit the method's aggressiveness, so the outer loop should be checked by simulation or margins before use.

## Link to other topics

The calculation is the Bode criterion applied to a loop containing a closed loop. The same closed-loop relation $`G/(1+G)`$ appears in every servo transfer function.

## Conclusion

Tune the inner loop first, convert it to its closed-loop form with the Nichols relations, then find the outer loop's ultimate gain and period. A good inner loop removes lag that the outer loop would otherwise have to fight.
<!-- note-content:end -->

[Previous](<PDC-38 - Cascade control - structure and closed-loop algebra.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<../16 - Feedforward and ratio control/PDC-40 - Dynamic feedforward control.md>)
