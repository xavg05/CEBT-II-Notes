[Previous](<PDC-25 - Proportional-integral control and zero offset.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<PDC-27 - Controller gain units, proportional band and direct or reverse action.md>)

<!-- note-content:start -->
# PDC-26: PID control, derivative kick and reset windup

## Overview

Assumed: P and PI control of the three-tank loop.

Derivative action responds to the rate of change of error, which lets the controller act on where the error is heading. Added to PI control it damps the oscillation that integral action introduced. Two practical problems follow from the three-term (PID) law. A step in setpoint produces an impulse in the derivative term (derivative kick), cured by differentiating the measurement instead of the error. A saturated valve lets the integral grow without limit (reset windup), cured by anti-windup logic.

## Intuition

A rising error that is still small will soon be large. A controller looking only at its present value reacts late; one that also looks at its slope can start correcting early. In the three-tank loop the output is still climbing when a PI controller begins to act, so it overcorrects and the output swings back. The derivative term sees the climb slowing and then reversing, and eases off the valve before the overshoot develops. In that sense it supplies damping, in the same way a dashpot does when a spring would otherwise oscillate.

## Derivation

**Step 1: PID control law.**


**Equation (84)**

```math
\text{OP}=\text{bias}+K_c\left(\epsilon+\frac1{\tau_I}\int_0^t\epsilon\,dt'+\tau_D\frac{d\epsilon}{dt}\right),\qquad G_c=K_c\left(1+\frac1{\tau_Is}+\tau_Ds\right).
```


*Reason:* the transform of a derivative with zero initial deviation is $`s`$ times the transform. The derivative time $`\tau_D`$ is a prediction horizon: by Taylor's theorem $`\epsilon(t+\tau_D)\approx\epsilon(t)+\tau_D\,d\epsilon/dt`$, so the proportional and derivative terms together act on a linear forecast of the error $`\tau_D`$ ahead.

**Step 2: why derivative action damps the three-tank loop.** The characteristic equation becomes $`s(5s+1)^3+0.038K_c(\tau_Ds^2+s+1/\tau_I)=0`$:


```math
125s^4+75s^3+(15+0.038K_c\tau_D)s^2+(1+0.038K_c)s+\frac{0.038K_c}{\tau_I}=0.
```


Derivative action changes only the $`s^2`$ coefficient. The roots show its effect: moderate $`\tau_D`$ moves the dominant complex pair further into the left half-plane, which is the polynomial counterpart of the phase lead discussed below.

![PID regulator response with K_c = 50 % open/% and tau_I = 7.5 min for several derivative times](../figs/PDC-26-PID-regulator.png)

With $`K_c=50`$ % open/% and $`\tau_I=7.5\ \mathrm{min}`$, the dominant pole real part, $`\max\mathrm{Re}(p)`$, is $`-0.026`$, $`-0.064`$, $`-0.042`$ and $`-0.026\ \mathrm{min^{-1}}`$ for $`\tau_D=0`$, 5, 10 and 20 min. Peak outlet fraction after the 1 % disturbance falls from 4.37 % to 4.28 %, 4.22 % and 4.18 %, and the valve no longer swings down to 9 % open. Moderate derivative action therefore gives the fastest settling. Very large $`\tau_D`$ keeps reducing the peak but makes the response sluggish, because the controller now resists every change in the output, including the recovery.

**Step 3: derivative kick and its cure.** A setpoint step makes $`\epsilon`$ jump, and the derivative of a step is an impulse. An ideal controller would send an infinite spike to the valve; a sampled controller sends a spike of $`K_c\tau_D\Delta y_{sp}/\Delta t`$ for one sample of length $`\Delta t`$, which usually drives the output to its limit. Neither is useful, and the spike can damage equipment. Because $`d\epsilon/dt=dy_{sp}/dt-dy_m/dt`$, and setpoints change in steps while measurements change smoothly, the cure is to differentiate only the measurement:


**Equation (85)**

```math
\text{OP}=\text{bias}+K_c\left(\epsilon+\frac1{\tau_I}\int_0^t\epsilon\,dt'-\tau_D\frac{dy_m}{dt}\right).
```


*Reason:* when the setpoint is constant, $`d\epsilon/dt=-dy_m/dt`$, so the regulator response is unchanged. Only the servo response differs.

![PID with derivative action on the measured variable](../figs/PDC-26-derivative-on-measurement.png)

**Step 4: transfer functions with derivative on measurement.** From the block diagram, with $`G_v=1`$, $`\bar v=K_c(1+1/(\tau_Is))(\bar y_{sp}-G_m\bar y)-K_c\tau_DsG_m\bar y`$ and $`\bar y=G_p\bar v+G_d\bar x_d`$. Collect the $`\bar y`$ terms:


**Equation (86)**

```math
\frac{\bar y}{\bar y_{sp}}=\frac{K_c\left(1+\frac1{\tau_Is}\right)G_p}{1+K_c\left(1+\frac1{\tau_Is}+\tau_Ds\right)G_pG_m},\qquad \frac{\bar y}{\bar x_d}=\frac{G_d}{1+K_c\left(1+\frac1{\tau_Is}+\tau_Ds\right)G_pG_m}.
```


*Reason:* the measurement still passes through all three terms, so the loop product, and hence the characteristic equation, is the same as for derivative-on-error PID. Only the servo numerator loses its $`\tau_Ds`$ term, so the setpoint step no longer passes through a differentiator.

![Servo response for a 0.5 % setpoint step with PID derivative action on the measurement, for several derivative times](../figs/PDC-26-derivative-on-measurement-servo.png)

For a 0.5 % setpoint step with $`K_c=50`$ % open/% and $`\tau_I=7.5\ \mathrm{min}`$, the computed peak outlet fraction is 4.79 % without derivative action and 4.66 %, 4.65 % and 4.68 % for $`\tau_D=5`$, 10 and 20 min. Derivative action on the measurement reduces the overshoot without any kick, but the largest $`\tau_D`$ delays the peak from about 19 min to about 40 min after the step.

**Step 5: reset windup.** If a large error persists, for example after a big setpoint change or a disturbance the valve cannot fully cancel, the valve saturates at fully open or shut. The process stops responding to further controller output, but the integral term keeps accumulating error. When the error finally reverses, the controller must first integrate away the excess before the valve leaves its limit, so the loop stays effectively uncontrolled and overshoots badly. Commercial controllers include anti-windup measures: stop integrating while the output is saturated (conditional integration), clamp the integral term, or feed back the difference between the computed and the actual valve signal to bleed the integral down (back-calculation).

## Motivation and explanation

**Phase lead.** At frequency $`\omega`$ the derivative term contributes $`i\omega\tau_D`$, which leads the error by 90°. Near the loop's critical frequency this cancels part of the lag from the tanks and from integral action. That is why derivative action can stabilise a loop that PI control has made oscillatory, and why tuning rules allow a larger $`K_c`$ and more integral action when derivative action is included.

**Noise.** The derivative term's gain $`K_c\tau_D\omega`$ grows without bound at high frequency. Measurement noise, which is mostly high-frequency, is amplified and sent to the valve. Practical controllers therefore filter the derivative term, and derivative action is often omitted on noisy measurements such as flow. It is most useful on slow, smooth signals such as temperatures in multi-lag processes.

**What each term is for.** Proportional action gives an immediate response proportional to the present error. Integral action removes steady offset by remembering past error. Derivative action anticipates future error and adds damping. The simulations show each benefit only within a range: excess integral action causes oscillation, and excess derivative action causes sluggishness and noise.

**Validity.** The linear transfer functions ignore valve limits. Windup is precisely the failure of that assumption, so its analysis is about logic added to the controller rather than about poles.

## Link to other topics

Phase lead and lag are the language of the frequency-response notes that follow. The tuning rules later set $`\tau_D`$ as a fixed fraction of the ultimate period, reflecting the prediction-horizon meaning of $`\tau_D`$.

## Conclusion

PID control combines a present, a remembered and a predicted error. Derivative action damps oscillation, but it must be kept off setpoint steps and away from noise, and the integral needs protection against saturation.
<!-- note-content:end -->

[Previous](<PDC-25 - Proportional-integral control and zero offset.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<PDC-27 - Controller gain units, proportional band and direct or reverse action.md>)
