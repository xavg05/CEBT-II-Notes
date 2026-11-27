[Previous](<PDC-43 - Level control of an integrating tank.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<../18 - Loop interaction and the relative gain array/PDC-45 - Loop interaction and the steady-state gain matrix.md>)

<!-- note-content:start -->
# PDC-44: Nonlinear processes: pH control and gain scheduling

## Overview

Assumed: linearisation about an operating point, process gain and PID control.

A linearised model is valid near one operating point. If the process gain changes strongly with operating point, a controller tuned at one condition may be sluggish or unstable at another. Neutralisation is the classic case. Mixing a strong acid with a strong base gives a titration curve whose slope at neutrality is about $`2\times10^5`$ times its slope at $`r=0.05`$. Gain scheduling makes the controller settings functions of a measured variable. Alternatively, a second, deliberate nonlinearity can cancel the first.

## Intuition

Far from neutrality, pH is set by a large excess of acid or base, and adding a little more base barely changes it. Near neutrality the excess is tiny, so the same small addition changes the hydrogen-ion concentration by orders of magnitude, and pH jumps. A controller gain suitable on the flat part of the curve is far too high on the steep part, and one suitable on the steep part is far too low on the flat part.

## Derivation

**Step 1: charge balance after mixing.** Acid of concentration $`M_A`$ (in $`\mathrm{kmol/m^3}`$) is mixed with base of concentration $`M_B`$ in volume ratio $`r`$ (base to acid). Both are strong, so they dissociate completely, and volumes are assumed additive. Per unit volume of mixture, the acid anion is $`M_A/(1+r)`$ and the base cation is $`rM_B/(1+r)`$. Define the net strong-base excess


```math
z=\frac{rM_B-M_A}{1+r}.
```


Electroneutrality, $`[\mathrm{H^+}]+[\text{cation}]=[\mathrm{OH^-}]+[\text{anion}]`$, with $`[\mathrm{OH^-}]=K_w/[\mathrm{H^+}]`$, gives $`[\mathrm{H^+}]-K_w/[\mathrm{H^+}]+z=0`$, a quadratic in $`[\mathrm{H^+}]`$. Taking the positive root,


**Equation (127)**

```math
\mathrm{pH}\approx-\log_{10}[\mathrm{H^+}]=-\log_{10}\left[\tfrac12\left(-z+\sqrt{z^2+4K_w}\right)\right],\qquad K_w=10^{-14}\text{ at }25\ °\mathrm{C}.
```


*Reason:* only the positive root is a physical concentration. The approximation sign records that activities are replaced by concentrations.

**Step 2: evaluate the curve.** For $`M_A=0.1`$ and $`M_B=1.0\ \mathrm{kmol/m^3}`$, neutrality is at $`r=0.1`$.

![pH of the mixture against base-to-acid volume ratio r](../figs/PDC-44-pH-curve.png)

| $`r`$ | 0.05 | 0.09 | 0.099 | 0.100 | 0.101 | 0.11 | 0.20 |
|---|---|---|---|---|---|---|---|
| pH | 1.32 | 2.04 | 3.04 | 7.00 | 10.96 | 11.95 | 12.92 |

The local gain $`d\mathrm{pH}/dr`$ is about 9 at $`r=0.05`$, about 430 at $`r=0.099`$ or 0.101, and about $`2.0\times10^6`$ at $`r=0.1`$. A 1 % change in the base flow near neutrality moves the pH by several units, while the same change at $`r=0.05`$ moves it by less than 0.01.

**Step 3: scheduled tuning.** Express the tuning constants as functions of a measured variable that tracks the process gain, here the pH itself:


**Equation (128)**

```math
\text{OP}=\text{bias}+K_c(\mathrm{pH})\left[\epsilon+\frac{1}{\tau_I(\mathrm{pH})}\int_0^t\epsilon\,dt'-\tau_D(\mathrm{pH})\frac{d\,\mathrm{pH}}{dt}\right].
```


*Reason:* if $`K_c`$ is made roughly inversely proportional to the local process gain, the loop gain, and hence the margins, stay roughly constant across the range. Derivative action acts on the measurement to avoid derivative kick. When only $`K_c`$ is varied, the scheme is called gain scheduling.

## Motivation and explanation

**Why linear tuning fails.** Linearising equation (127) about any operating point gives a process gain, but that gain varies by more than five orders of magnitude across the curve. A loop with gain margin 2 on the flat part has a margin far below 1 near neutrality and oscillates there. A loop tuned for neutrality is extremely sluggish when the effluent arrives strongly acidic. The shape of the curve also depends on what is in the effluent: weak acids or buffers flatten the jump, so uncertain composition makes pH control harder still.

**Exploiting a second nonlinearity.** Instead of changing the controller, the nonlinearity can be cancelled elsewhere in the loop. Examples are an equal-percentage valve, whose gain rises with opening, used on a process whose gain falls with throughput; or a characterising function in the controller that converts measured pH into an estimate of the excess reagent, which varies almost linearly with the base flow.

**No general theory.** There is no general nonlinear control method in routine process use. Practical methods adapt elements of the single loop, the tuning, the valve or the measured variable, so that what the PID controller sees is close to linear.

**Limitations.** Equation (127) assumes complete dissociation, ideal solutions, additive volumes, constant temperature and instantaneous mixing. Real neutralisation also has mixing lags and sensor fouling, which add dynamics that make the steep region even harder to control.

## Link to other topics

Gain variation with operating point was already seen in the linearised draining tank. The feedback ratio controller's $`1/F_W`$ gain is a milder example of the same problem.

## Conclusion

When process gain varies strongly with operating point, fixed tuning cannot suit the whole range. Scheduling the settings, or cancelling the nonlinearity, restores a nearly constant loop gain.
<!-- note-content:end -->

[Previous](<PDC-43 - Level control of an integrating tank.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<../18 - Loop interaction and the relative gain array/PDC-45 - Loop interaction and the steady-state gain matrix.md>)
