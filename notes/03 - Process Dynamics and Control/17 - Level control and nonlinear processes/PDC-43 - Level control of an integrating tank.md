[Previous](<../16 - Feedforward and ratio control/PDC-42 - Ratio control and criteria for feedforward.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<PDC-44 - Nonlinear processes - pH control and gain scheduling.md>)

<!-- note-content:start -->
# PDC-43: Level control of an integrating tank

## Overview

Assumed: the integrator, direct and reverse action, P and PI control.

A tank whose outflow is set independently of level (pumped, or flow-controlled) is an integrator: level keeps changing while inflow and outflow differ. Under proportional control the closed loop becomes a first-order lag with time constant $`A/K_c`$. An inflow disturbance leaves an offset $`\Delta q_0/K_c`$, while a setpoint change leaves none, because the process itself integrates. PI control removes the regulator offset and remains stable for every positive gain in the absence of instrument lags. Level loops are often tuned for averaging, not tight control, so that the tank absorbs flow upsets instead of passing them downstream.

## Intuition

A tank stores the difference between what enters and what leaves. If more flows in, the level rises without limit unless the outflow is raised to match. A level controller is therefore really a flow-matching device: it must find the outflow equal to the new inflow. How quickly it matches, and how much the level is allowed to wander meanwhile, is the design choice.

## Derivation

![Tank with level controller adjusting the outflow valve](../figs/PDC-43-level-tank.png)

**Step 1: model the tank.** For uniform cross-sectional area $`A`$, constant density, inflow $`q_0`$ and outflow $`q`$,


**Equation (123)**

```math
A\frac{dh}{dt}=q_0-q\ \Rightarrow\ As\bar h=\bar q_0-\bar q.
```


*Reason:* a volume balance; its transform has a pole at $`s=0`$, the integrator.

**Step 2: decide the controller action.** If $`h`$ is too high, the outflow must increase. With $`\epsilon=h_{sp}-h<0`$ and $`q'=K_c\epsilon`$, an increase in $`q'`$ requires $`K_c<0`$: this is direct action. Keeping $`K_c>0`$ and inserting a $`-1`$ block gives the same loop.

![Level loop with a positive controller gain, a sign-inverting block and the integrating tank](../figs/PDC-43-level-loop.png)

**Step 3: closed-loop transfer functions under P control.** With $`\bar q=K_c(\bar h-\bar h_{sp})`$ substituted into equation (123),


**Equation (124)**

```math
\bar h=\frac{1}{As+K_c}\bar q_0+\frac{K_c}{As+K_c}\bar h_{sp}.
```


Both are first-order lags with time constant $`A/K_c`$, so the loop is stable for every $`K_c>0`$.

**Step 4: step responses.** For a unit step in inflow, $`\bar q_0=1/s`$:


**Equation (125)**

```math
h'=\frac1{K_c}\left(1-e^{-K_ct/A}\right).
```


For a unit step in setpoint, $`\bar h_{sp}=1/s`$:


```math
h'=1-e^{-K_ct/A}.
```


*Reason:* partial fractions of $`1/(s(As+K_c))=(1/K_c)[1/s-1/(s+K_c/A)]`$.

So a regulator offset $`1/K_c`$ remains, but the servo response has none.

**Step 5: PI control.** With $`G_c=K_c(1+1/(\tau_Is))`$ the characteristic equation is $`1+K_c(1+1/(\tau_Is))/(As)=0`$, that is


**Equation (126)**

```math
As^2+K_cs+\frac{K_c}{\tau_I}=0,\qquad s=\frac{1}{2A}\left[-K_c\pm\sqrt{K_c^2-\frac{4AK_c}{\tau_I}}\right].
```


*Reason:* multiplying by $`As\tau_I`$ and dividing by $`\tau_I`$ gives the quadratic. The roots are real and negative, or complex with real part $`-K_c/(2A)<0`$, for every $`K_c,\tau_I>0`$. Comparing with $`T^2s^2+2\zeta Ts+1`$ gives damping coefficient $`\zeta=\tfrac12\sqrt{K_c\tau_I/A}`$: more gain or slower reset gives more damping.

## Motivation and explanation

**Why the servo has no offset but the regulator does.** The level settles only when $`q=q_0`$. After a setpoint change with unchanged inflow, the final outflow must equal its old value, so $`q'=0`$, so $`K_c\epsilon=0`$, so the error is zero. The process integrator does the job integral action would do. After an inflow step, the final outflow must be $`\Delta q_0`$ higher, and a proportional controller can hold that only with error $`\Delta q_0/K_c`$. The tank integrates the flow imbalance, not the error, so it cannot supply that permanent change in controller output; integral action in the controller can.

**Tight versus averaging control.** Tight level control, with high gain, keeps the level close to setpoint, for example in a reactor whose holdup sets the residence time. Averaging level control lets the level vary between limits so that the outflow changes slowly and gently for downstream units. It is designed around the largest expected flow disturbance. For example, if inflow may step by $`0.2\ \mathrm{m^3/min}`$ and the level may move 0.5 m, a proportional controller needs $`K_c=0.2/0.5=0.4\ \mathrm{m^2/min}`$. With $`A=2\ \mathrm{m^2}`$ the outflow then follows the inflow step with time constant $`A/K_c=5`$ min instead of instantly. PI control is used for both objectives with different settings: high gain for tight control, and low gain with a long integral time for averaging control.

**Limits.** High gain shortens the lag only in the ideal model. Measurement lag, valve dynamics and level noise from turbulence or boiling add phase lag, so very high gain can still cause oscillation. The unconditional stability of equation (126) is a property of the ideal two-element loop only.

## Link to other topics

The integrator's response is the one derived for a pumped tank. Averaging level control is the first example of choosing an objective other than holding a variable at setpoint, a theme of plant-wide control strategy.

## Conclusion

An integrating tank under P control behaves as a first-order lag, with regulator offset but no servo offset. PI control removes the offset, and the tuning chooses between tight level and smooth outflow.
<!-- note-content:end -->

[Previous](<../16 - Feedforward and ratio control/PDC-42 - Ratio control and criteria for feedforward.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<PDC-44 - Nonlinear processes - pH control and gain scheduling.md>)
