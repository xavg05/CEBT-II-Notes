[Previous](<../09 - Feedback loops and proportional control/PDC-24 - Proportional control, offset and the stability limit.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<PDC-26 - PID control, derivative kick and reset windup.md>)

<!-- note-content:start -->
# PDC-25: Proportional-integral control and zero offset

## Overview

Assumed: proportional control, offset and the three-tank loop.

Adding a term proportional to the time integral of the error lets the controller hold the valve at a new position with zero error. A proportional-integral (PI) controller therefore removes offset for step disturbances and setpoint changes. The price is extra phase lag: a shorter integral time $`\tau_I`$ returns the output sooner but adds oscillation and can destabilise the loop.

## Intuition

The integral term is a memory of past error. While the output sits above setpoint, the memory keeps growing and keeps closing the valve further. It stops changing only when the error is zero, but it does not return to zero then: it holds whatever value it accumulated. That stored value is exactly the extra valve movement needed to cancel the disturbance, and the proportional term can return to zero.

## Derivation

**Step 1: PI control law.**


**Equation (81)**

```math
\text{OP}=\text{bias}+K_c\left(\epsilon(t)+\frac1{\tau_I}\int_0^t\epsilon(t')\,dt'\right),\qquad G_c=K_c\left(1+\frac{1}{\tau_Is}\right).
```


*Reason:* the Laplace transform of a time integral starting from zero is the transform divided by $`s`$, so the integral term contributes $`K_c/(\tau_Is)`$. The integral action time (reset time) $`\tau_I`$ has a direct reading: for a constant error, the integral term grows by the proportional contribution $`K_c\epsilon`$ every $`\tau_I`$. A smaller $`\tau_I`$ means more integral action.

**Step 2: show that steady error must vanish.** Differentiate the deviation form of equation (81):


**Equation (82)**

```math
\frac{dv'}{dt}=K_c\frac{d\epsilon}{dt}+\frac{K_c}{\tau_I}\epsilon.
```


*Reason:* differentiation removes the integral and the constant bias. If the loop settles, $`dv'/dt\to0`$ and $`d\epsilon/dt\to0`$, so $`\epsilon\to0`$. The argument needs only that the loop settles, not any particular process model. Zero offset is a property of the controller, provided the closed loop is stable and the valve is not saturated.

**Step 3: characteristic equation.** Equation (75) with $`G_c`$ from equation (81) and $`G_p=0.038/(5s+1)^3`$ gives $`1+K_c(1+1/(\tau_Is))\,0.038/(5s+1)^3=0`$. Multiply by $`\tau_Is(5s+1)^3`$, divide by $`\tau_I`$:


**Equation (83)**

```math
125s^4+75s^3+15s^2+(1+0.038K_c)s+\frac{0.038K_c}{\tau_I}=0.
```


*Reason:* the integral term adds a factor $`s`$ to the polynomial, raising the order from three to four. One extra pole has entered the loop, and the parameter $`\tau_I`$ enters only the constant term.

**Step 4: interpret the responses.**

![PI regulator response of the three-tank loop with K_c = 50 % open/% for several integral times, with valve position below](../figs/PDC-25-PI-regulator.png)

For the 1 % step in $`x_B`$ with $`K_c=50`$ % open/%, every curve returns to 4 %, unlike the proportional responses. The valve settles near 24.2 % open in each case, because zero error requires $`0.038v_s'=-0.98\times1`$, giving $`v_s'=-25.8`$ percentage points. This endpoint is fixed by the process, not by the tuning. The tuning decides how the loop gets there:

| $`\tau_I`$ (min) | Peak $`x_3`$ (%) | Slowest closed-loop decay rate, $`\max\mathrm{Re}(p)`$ ($`\mathrm{min^{-1}}`$) |
|---|---|---|
| 50 | 4.42 | $`-0.014`$ |
| 20 | 4.40 | $`-0.039`$ |
| 10 | 4.38 | $`-0.040`$ |
| 7.5 | 4.37 | $`-0.026`$ |

With $`\tau_I=50\ \mathrm{min}`$ the integral is weak: the proportional term first holds the output near the P-only value, then a slow mode with time scale about 70 min creeps the error away. Shorter $`\tau_I`$ removes that tail but introduces the oscillation visible in the figure. Below about 10 min the dominant mode decays more slowly again, because the oscillation is becoming less damped. There is an intermediate integral time that gives the fastest settling.

![PI servo response for a 4 % to 5 % setpoint step with K_c = 50 % open/%, with valve position below](../figs/PDC-25-PI-servo.png)

For a setpoint step from 4 % to 5 %, the valve must finish at $`50+1/0.038=76.3`$ % open. Initially the proportional term jumps by $`K_c\times1=50`$ percentage points, and the oscillating cases overshoot further. In the unconstrained linear simulation, the valve peaks at about 101, 105, 115 and 123 % open for $`\tau_I=50`$, 20, 10 and 7.5 min, which a real valve cannot do.

## Motivation and explanation

**Why integral action destabilises.** The integral term responds to the accumulated history of error, which lags the present error by up to a quarter of a cycle. For a sinusoidal error, $`1+1/(i\omega\tau_I)`$ has phase $`-\tan^{-1}(1/(\omega\tau_I))`$, which approaches $`-90°`$ at low frequency. That lag adds to the 180° already produced by the three tanks near $`\omega_u`$, so the loop reaches $`-180°`$ at a lower frequency where the process gain is higher. The margin to instability falls. This is why tuning rules reduce $`K_c`$ when they add integral action.

**Distinguish two time scales.** $`\tau_I`$ is a controller setting, not a process time constant. The closed-loop response time depends on both, and on $`K_c`$: making $`\tau_I`$ very small does not make the loop arbitrarily fast, it makes it oscillate.

**Limits of zero offset.** Equation (82) guarantees zero offset only if the loop settles and the valve stays within its range. A disturbance too large for the valve to cancel leaves an offset even with integral action, and while the valve is saturated the integral keeps accumulating, which is reset windup. Ramp disturbances still leave a steady error with a single integrator.

## Link to other topics

The fourth-order equation (83) is awkward to analyse by root substitution; the frequency-response criteria handle it directly. Windup and the alternative cures for offset return in the PID and feedforward notes.

## Conclusion

Integral action stores the valve correction a disturbance requires, so the error can return to zero. The same memory adds phase lag, so $`K_c`$ and $`\tau_I`$ must be chosen together.
<!-- note-content:end -->

[Previous](<../09 - Feedback loops and proportional control/PDC-24 - Proportional control, offset and the stability limit.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<PDC-26 - PID control, derivative kick and reset windup.md>)
