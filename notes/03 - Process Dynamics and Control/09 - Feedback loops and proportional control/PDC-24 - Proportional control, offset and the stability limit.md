[Previous](<PDC-23 - Closed-loop block diagrams and the characteristic equation.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<../10 - Integral and derivative action/PDC-25 - Proportional-integral control and zero offset.md>)

<!-- note-content:start -->
# PDC-24: Proportional control, offset and the stability limit

## Overview

Assumed: the closed-loop transfer functions and characteristic equation of the three-tank loop, and the final-value theorem.

A proportional (P) controller moves the valve in proportion to the present error. Raising its gain $`K_c`$ shrinks the steady error, called the **offset**, but never removes it. Raising the gain also shortens the period of the oscillation and weakens its damping. For the three-tank mixer the loop reaches sustained oscillation at $`K_c=210.5`$ % open per %, with period 18.1 min, and grows unstable beyond it.

## Intuition

The controller acts only while there is an error. After a disturbance has raised the inlet tracer content, the valve must stay further closed than before to keep the outlet near 4 %. A P controller can hold the valve in a new position only if an error persists to command it, so some error remains for as long as the disturbance does.

Speed and oscillation come from delay inside the loop. The three tanks pass a valve change to the outlet only after it has filled and mixed through each tank in turn. The controller keeps pushing while the measured outlet still shows an error that the earlier valve move has already begun to correct. With small gain those late corrections are mild. With large gain they overshoot, the error changes sign, and the controller pushes back just as hard. At one particular gain each overcorrection exactly reproduces the previous one, and the oscillation neither grows nor decays.

## Derivation

**Step 1: proportional control law.** The controller output is a bias plus a term proportional to error:


**Equation (76)**

```math
\text{OP}=\text{bias}+K_c\epsilon,\qquad v'=K_c\epsilon',\qquad G_c=K_c.
```


*Reason:* the bias is the output when the error is zero, here the steady valve position $`v_s=50`$ % open. Subtracting it leaves the deviation form, whose transform gives a pure-gain controller. With $`\epsilon=x_{3sp}-x_3`$, a positive $`K_c`$ opens the tracer valve when $`x_3`$ is too low and closes it when $`x_3`$ is too high; tracer stream A raises $`x_3`$, so this sign is the correcting one.

![Regulator response of the three-tank loop to a 1 % step in x_B at 10 min for several proportional gains, with valve position below](../figs/PDC-24-proportional-regulator.png)

The figure shows $`x_B`$ stepping from 2 % to 3 % at 10 min. With $`K_c=0`$ (no control) the outlet rises along the S-shaped three-lag curve to 4.98 %. Increasing the gain makes the curve turn back earlier and settle lower, at the cost of overshoot and slowly decaying oscillation.

**Step 2: closed-loop characteristic equation.** With $`G_m=G_v=1`$, equation (75) gives $`1+0.038K_c/(5s+1)^3=0`$. Multiply by $`(5s+1)^3=125s^3+75s^2+15s+1`$:


**Equation (77)**

```math
125s^3+75s^2+15s+(1+0.038K_c)=0.
```


*Reason:* clearing the fraction turns the stability question into polynomial roots. The gain enters only the constant term, so raising $`K_c`$ moves the roots without changing the process lags that produce them.

**Step 3: find the stability limit.** At the boundary a pair of roots lies on the imaginary axis, $`s=i\omega`$, giving a mode $`e^{i\omega t}`$ of constant amplitude. Substitute and use $`i^2=-1`$, $`i^3=-i`$:


```math
-125i\omega^3-75\omega^2+15i\omega+1+0.038K_c=0.
```


A complex number is zero only when its real and imaginary parts both vanish:


```math
-75\omega^2+1+0.038K_c=0,\qquad \omega(15-125\omega^2)=0.
```


The non-trivial imaginary root is $`\omega^2=3/25`$, so


**Equation (78)**

```math
\omega_u=\frac{\sqrt3}{5}=0.3464\ \mathrm{rad/min},\qquad K_u=\frac{75\omega_u^2-1}{0.038}=\frac{8}{0.038}=210.5\ \%\ \mathrm{open}/\%.
```


The period of the sustained oscillation is $`P_u=2\pi/\omega_u=18.1\ \mathrm{min}`$. The subscript $`u`$ ("ultimate") marks this limiting gain and period.

**Step 4: check against the roots.** Numerical roots of equation (77) are:

| $`K_c`$ (% open/%) | Roots ($`\mathrm{min^{-1}}`$) | Oscillation period (min) | Amplitude ratio per cycle |
|---|---|---|---|
| 125 | $`-0.5362`$, $`-0.0319\pm0.2912i`$ | 21.6 | 0.50 |
| 150 | $`-0.5573`$, $`-0.0214\pm0.3094i`$ | 20.3 | 0.65 |
| 210.5 | $`-0.6000`$, $`\pm0.3464i`$ | 18.1 | 1 |
| 250 | $`-0.6236`$, $`+0.0118\pm0.3668i`$ | 17.1 | 1.22 |

The amplitude ratio per cycle is $`e^{2\pi\,\mathrm{Re}(p)/\mathrm{Im}(p)}`$ for the complex pair. The real root decays in a few minutes and is quickly invisible; the complex pair dominates.

![At K_c = 250 % open/% the unconstrained linear model oscillates with growing amplitude; the valve signal runs far beyond the 0–100 % axis](../figs/PDC-24-unstable-proportional.png)

**Step 5: steady offset from the final-value theorem.** For a step in a stable loop, put $`s=0`$ in each transfer function. At $`s=0`$, $`(5s+1)^3=1`$, so


```math
x_{3s}'=0.98x_{Bs}'+0.038K_c(x_{3sp}'-x_{3s}').
```


Here a primed variable with subscript $`s`$ is the deviation at the new steady state.

For regulator action ($`x_{3sp}'=0`$),


**Equation (79)**

```math
x_{3s}'=\frac{0.98x_{Bs}'}{1+0.038K_c}.
```


For servo action ($`x_{Bs}'=0`$),


**Equation (80)**

```math
x_{3sp}'-x_{3s}'=\frac{x_{3sp}'}{1+0.038K_c}.
```


*Reason:* both offsets carry $`1+0.038K_c`$, one plus the steady loop gain. The disturbance is attenuated by that factor but never cancelled.

For the 1 % step in $`x_B`$, equation (79) gives settled outlets of 4.98 %, 4.71 %, 4.34 % and 4.20 % for $`K_c=0`$, 10, 50 and 100 % open/%. The settled valve positions are $`50-K_cx_{3s}'`$: 50.0, 42.9, 33.1 and 29.6 % open. These agree with the end values of the simulated curves.

## Motivation and explanation

**Why offset is unavoidable.** At a new steady state the valve must sit at a position different from the bias in order to oppose the persisting disturbance. A P controller produces a different output only through a non-zero error, so zero error and a moved valve are incompatible. Increasing $`K_c`$ lets a smaller error command the same valve change, which is why the offset falls as $`1/(1+0.038K_c)`$ without reaching zero. There are three ways out: choose the bias to equal the required valve position (which needs a model and a measurement of the disturbance, the idea behind feedforward control); use a very large gain (limited by noise amplification, valve wear and instability); or add integral action.

**Why higher gain oscillates.** The three lags together delay the effect of a valve move by several minutes. In frequency terms, at $`\omega_u`$ each tank contributes $`\tan^{-1}(5\omega_u)=60°`$ of phase lag, 180° in total. A sinusoidal error at that frequency arrives back at the comparator inverted, and subtraction at the comparator inverts it again, so it reinforces itself. Whether the reinforcement grows or decays depends on the loop gain at that frequency: $`K_c=210.5`$ makes it exactly one.

**Distinguish speed from settling.** Higher gain makes the controlled variable turn back sooner and shortens the oscillation period, but it lengthens the time for oscillations to die away as the gain approaches $`K_u`$. A faster initial correction and a faster settled response are different properties.

**Limitations.** Equations (77)–(80) come from the linearised model. They ignore valve saturation at 0 and 100 % open and the physical lower bound of zero mass fraction. Beyond $`K_u`$ the linear model predicts unbounded growth, as the figure shows: by 400–500 min the computed outlet fraction swings between about −20 % and +31 %, becoming negative, and the computed valve signal runs to several thousand percent, far outside the plotted 0–100 % axis. A real valve saturates, so the plant would instead settle into a bounded cycle between the valve limits; with the valve clipped to 0–100 % open, the same model keeps the outlet between about 3.93 % and 4.28 %. Instrument lags omitted here ($`G_m=G_v=1`$) add phase lag and lower the real ultimate gain.

## Link to other topics

The substitution $`s=i\omega`$ is the first link between pole location and frequency response; the Bode criterion later finds the same $`K_u`$ and $`\omega_u`$ from the open-loop frequency response alone. The offset result motivates integral action.

## Conclusion

Proportional control trades offset against oscillation through a single gain. The limit of that trade is the ultimate gain, where the closed-loop poles reach the imaginary axis.
<!-- note-content:end -->

[Previous](<PDC-23 - Closed-loop block diagrams and the characteristic equation.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<../10 - Integral and derivative action/PDC-25 - Proportional-integral control and zero offset.md>)
