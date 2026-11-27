[Previous](<../08 - Linearisation around an operating point/PDC-22 - Three-tank mixing — valve linearisation and step response.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<PDC-24 - Proportional control, offset and the stability limit.md>)

<!-- note-content:start -->
# PDC-23: Closed-loop block diagrams and the characteristic equation

## Overview

Assumed: transfer functions, block algebra in series and summation, and the three-tank mixer model with its process and disturbance gains.

Closing a feedback loop turns two open-loop paths (manipulated input to output, disturbance to output) into two closed-loop transfer functions. Both share one denominator, $`1+G_cG_vG_pG_m`$. Its zeros are the closed-loop poles, so this single expression decides whether the controlled plant settles, oscillates or runs away.

## Intuition

A feedback controller does not know what the disturbance is. It sees only the measured output, compares it with the setpoint and moves the valve. The valve change then travels through the process and alters the output, which alters the measurement again. Information therefore circulates. Any signal entering the loop, whether a setpoint change or a disturbance, is partly cancelled on each circuit, and the size and timing of that cancellation are set by the product of every element around the loop.

Two tasks are distinguished. In **regulator** action the setpoint is fixed and the controller rejects a disturbance. In **servo** action the disturbance is absent and the output must follow a new setpoint.

## Derivation

![General feedback loop with controller, valve, process, disturbance and measurement blocks](../figs/PDC-23-general-feedback-loop.png)

**Step 1: identify the elements.** In the three-tank mixer, outlet tracer mass fraction $`x_3`$ is controlled by valve position $`v`$ on the pure-tracer stream A, while the tracer fraction $`x_B`$ of the other feed is a disturbance. With $`V=35\ \mathrm{m^3}`$ per tank and mean residence time $`\tau=5\ \mathrm{min}`$ per tank, the linearised open-loop model is


**Equation (72)**

```math
\bar x_3=\underbrace{\frac{0.98}{(5s+1)^3}}_{G_d}\bar x_B+\underbrace{\frac{0.038}{(5s+1)^3}}_{G_p}\bar v.
```


Bars denote Laplace transforms of deviation variables. Mass fractions are in percent and $`v`$ is in percent open, so $`G_p`$ has units of percent per percent open. The valve gain 0.038 is the rounded value used for loop design; the consistent linearisation of the specified flows gives 0.0384, which changes no conclusion below.

The general loop adds a controller $`G_c`$, a final control element (valve dynamics) $`G_v`$ and a sensor $`G_m`$. The controller output OP drives the valve; the sensor turns the true output $`y`$ into the measured process variable $`y_m`$.

**Step 2: define the error.** The comparator forms


**Equation (73)**

```math
\epsilon=y_{sp}-y_m.
```


*Reason:* with this sign, an output below setpoint gives positive error. Some texts and vendors use $`y_m-y_{sp}`$; that reverses the sign of every controller gain, so the convention must be checked before reading a gain from another source.

**Step 3: write each block as an equation and eliminate.** Around the loop,


```math
\bar y=G_d\bar x_d+G_p\bar v,\qquad \bar v=G_vG_c\bar\epsilon=G_vG_c(\bar y_{sp}-G_m\bar y).
```


Substitute the second into the first, collect every $`\bar y`$ term on the left and divide:


**Equation (74)**

```math
\bar y=\frac{G_cG_vG_p}{1+G_cG_vG_pG_m}\bar y_{sp}+\frac{G_d}{1+G_cG_vG_pG_m}\bar x_d.
```


*Reason:* the output appears on both sides because it is fed back. Collecting it gives the factor $`1+G_cG_vG_pG_m`$; division is the only algebra required. Each numerator is the product of blocks on the direct path from that input to $`y`$; the denominator is one plus the product round the loop. The rule works for any single loop and is a quick check on longer eliminations.

**Step 4: identify the characteristic equation.** Both transfer functions share the denominator. Its zeros are the closed-loop poles. (Poles of $`G_d`$ that $`G_p`$ does not share remain in the regulator response but are unaffected by the controller; in the three-tank mixer they are shared.)


**Equation (75)**

```math
1+G_cG_vG_pG_m=0.
```


*Reason:* a pole of the closed-loop transfer function is a value of $`s`$ at which the output transform is unbounded for a bounded input, which happens where the shared denominator vanishes. The numerators decide how strongly each input excites each mode; the denominator decides which modes exist.

For the three-tank loop with perfect measurement and valve ($`G_m=G_v=1`$), the servo and regulator transfer functions reduce to $`G_cG_p/(1+G_cG_p)`$ and $`G_d/(1+G_cG_p)`$.

## Motivation and explanation

The shared denominator explains a basic feature of feedback: the same controller settings govern both disturbance rejection and setpoint tracking. One cannot make the regulator response well damped and the servo response oscillatory with the same loop, because both inherit the same poles. They differ only in their numerators, which set the size and shape of each response.

The loop product $`G_cG_vG_pG_m`$ is the key quantity. Where it is large in magnitude, $`\bar y/\bar y_{sp}\to1`$ and $`\bar y/\bar x_d\to0`$: the loop tracks the setpoint and rejects the disturbance. Where it is small, as at high frequencies after the process lags have attenuated everything, the loop does nothing and the disturbance passes straight through $`G_d`$. Making the product large everywhere is impossible, because the same product can make the denominator vanish, which is the stability problem treated in the following notes.

The measurement element appears only in the denominator of the servo path, not in its numerator. A sensor with a lag therefore does not change what the loop aims for at steady state, but it adds delay to the information the controller acts on. A sensor with a steady gain error is worse: the loop then drives the measurement, not the true output, to the setpoint.

The model is linear. It assumes small deviations about one operating point, continuous controller action and actuators that never reach their limits. A valve cannot open beyond 100 % or close below 0 %, and a mass fraction cannot become negative; responses computed from equation (74) are meaningful only while those limits are not reached.

## Link to other topics

The block algebra extends the series and summation rules used for open-loop process models. The characteristic equation will be tested first by substituting $`s=i\omega`$ at the stability limit and later by frequency-response criteria.

## Conclusion

Feedback produces servo and regulator transfer functions with different numerators but a common denominator. Setting that denominator to zero gives the closed-loop poles, which the controller settings now shape.
<!-- note-content:end -->

[Previous](<../08 - Linearisation around an operating point/PDC-22 - Three-tank mixing — valve linearisation and step response.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<PDC-24 - Proportional control, offset and the stability limit.md>)
