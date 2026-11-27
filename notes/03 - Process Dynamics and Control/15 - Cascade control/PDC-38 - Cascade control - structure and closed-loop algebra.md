[Previous](<../14 - Control-loop hardware/PDC-37 - Control valves, controllers and instrumentation diagrams.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<PDC-39 - Tuning a cascade with the Nichols chart.md>)

<!-- note-content:start -->
# PDC-38: Cascade control: structure and closed-loop algebra

## Overview

Assumed: single-loop feedback, closed-loop transfer functions and the characteristic equation.

A single feedback loop can act only after a disturbance has disturbed the controlled variable. When a disturbance enters early in the process, in the manipulated stream itself, a second measurement closer to its source lets a fast inner loop correct it before it propagates. In cascade control the outer (primary, master) controller sets the setpoint of the inner (secondary, slave) controller. Algebraically the inner closed loop simply replaces one block of the outer loop, and the outer characteristic equation then governs stability for every input.

## Intuition

In a jacketed exothermic reactor, coolant flow is manipulated to hold reactor temperature $`T_1`$. A change in reactor feed temperature $`T_0`$ reaches $`T_1`$ directly and quickly. A change in coolant inlet temperature $`T_c`$ must first change the jacket temperature $`T_J`$, then pass through the jacket wall and the reactor contents, so it reaches $`T_1`$ slowly. A single temperature controller sees nothing until the reactor has already drifted. If $`T_J`$ is measured, a jacket-temperature loop can see colder coolant within moments and cut the coolant flow before the reactor notices. The reactor controller no longer drives the valve directly. Instead it asks for the jacket temperature it needs.

## Derivation

![Cascade control of a jacketed reactor: reactor temperature controller sets the jacket temperature controller's setpoint](../figs/PDC-38-cascade-reactor.png)

**Step 1: assign the loops.** The primary loop measures $`T_1`$ and receives the operator's setpoint. Its output is the setpoint of the secondary loop, which measures $`T_J`$ and moves the coolant valve. If $`T_c`$ falls, $`T_J`$ falls, and the secondary controller reduces the coolant flow $`F_c`$ to restore $`T_J`$, so the heat removal returns to what $`T_1`$ needs. A furnace is a second common example: the outlet-temperature controller sets the setpoint of a fuel-flow controller, which corrects fuel-pressure upsets before they change the outlet temperature.

![Block diagram of cascade control with primary (I) and secondary (II) loops](../figs/PDC-38-cascade-block-diagram.png)

**Step 2: close the inner loop.** The secondary loop is an ordinary feedback loop with setpoint $`\bar y_{spII}`$ and disturbance $`\bar d_{II}`$:


**Equation (108)**

```math
\frac{\bar y_{II}}{\bar y_{spII}}=\frac{G_{cII}G_{pII}}{1+G_{cII}G_{pII}G_{mII}},\qquad\frac{\bar y_{II}}{\bar d_{II}}=\frac{G_{dII}}{1+G_{cII}G_{pII}G_{mII}}.
```


Its own characteristic equation, $`1+G_{cII}G_{pII}G_{mII}=0`$, decides whether the inner loop is stable.

**Step 3: substitute into the outer loop.**

![Cascade block diagram after replacing the secondary loop by its closed-loop transfer functions](../figs/PDC-38-reduced-cascade.png)

Write $`G^*_{II}=G_{cII}G_{pII}/(1+G_{cII}G_{pII}G_{mII})`$ for the inner servo transfer function. The outer loop now contains $`G_{cI}`$, $`G^*_{II}`$ and $`G_{pI}`$ in series, with feedback through $`G_{mI}`$. The single-loop rule (direct path over one plus loop product) gives


**Equation (109)**

```math
\frac{\bar y_I}{\bar y_{spI}}=\frac{G_{cI}G^*_{II}G_{pI}}{1+G_{cI}G^*_{II}G_{pI}G_{mI}},
```



**Equation (110)**

```math
\frac{\bar y_I}{\bar d_{II}}=\frac{\dfrac{G_{dII}}{1+G_{cII}G_{pII}G_{mII}}G_{pI}}{1+G_{cI}G^*_{II}G_{pI}G_{mI}},\qquad\frac{\bar y_I}{\bar d_I}=\frac{G_{dI}}{1+G_{cI}G^*_{II}G_{pI}G_{mI}}.
```


**Step 4: the primary characteristic equation.**


**Equation (111)**

```math
1+G_{cI}\left(\frac{G_{cII}G_{pII}}{1+G_{cII}G_{pII}G_{mII}}\right)G_{pI}G_{mI}=0.
```


It is common to all three responses. Clearing fractions, the closed-loop poles of the cascade are the roots of $`1+G_{cII}G_{pII}G_{mII}+G_{cI}G_{cII}G_{pII}G_{pI}G_{mI}=0`$. The inner equation must also have all its roots in the left half-plane, because the inner loop runs on its own whenever the primary controller is in manual, and because the outer-loop frequency analysis assumes that the block $`G^*_{II}`$ it contains is stable.

## Motivation and explanation

**Where the benefit comes from.** Compare the effect of the inner disturbance $`d_{II}`$. Without cascade it reaches the primary output through $`G_{dII}G_{pI}`$. With cascade it first passes through $`1/(1+G_{cII}G_{pII}G_{mII})`$, which is small at the frequencies where the fast inner loop has high gain. Most of the disturbance is removed before it reaches the slow part of the process. Disturbances that enter the primary part, such as $`T_0`$, gain nothing directly from the inner loop. They still benefit indirectly, because a fast inner loop makes the manipulated path seen by the primary controller quicker and more predictable.

**Requirements.** Cascade helps only if the secondary variable responds to the manipulated variable much faster than the primary does, if the important disturbance enters the inner loop, and if the secondary measurement is reliable. A useful rule is that the inner loop should be several times faster than the outer, so that the primary controller sees it almost as a static gain.

**Offset in the inner loop does not matter.** The secondary controller may be proportional-only, as in the example of the next note. Its offset means the jacket temperature does not quite reach the requested value, but the primary controller, with integral action, simply asks for a different setpoint until $`T_1`$ is right. Only the primary variable needs zero offset.

**Practical order.** Tune and close the inner loop first, then tune the outer loop with the inner loop in automatic. If the inner loop is switched to manual, the primary controller loses its means of acting.

**One of several enhancements.** Each extension of single-loop feedback answers a specific weakness. Cascade and feedforward both address slow feedback dynamics, by a new output measurement and a new input (disturbance) measurement respectively. Gain scheduling handles process dynamics that change with operating point. Inferential control replaces a missing on-line sensor with a model-based estimate. Level control adopts a different objective, averaging rather than tight control. Model predictive control handles complex multivariable dynamics with a new algorithm. Cascade, nonlinear, inferential and level control keep the standard PID algorithm, while feedforward and predictive control need a new one.

**Different topologies.** The jacketed reactor differs in detail from the textbook block diagram, because the jacket and reactor interact thermally. The design route is unchanged: model the inner closed loop, then design the outer loop around it.

## Link to other topics

The next note applies Ziegler–Nichols tuning to both loops of a cascade, using the Nichols chart to evaluate the inner closed loop. Cascade structures recur in ratio control and in distillation flow loops.

## Conclusion

Cascade control adds a fast inner loop that catches disturbances in the manipulated stream. The inner closed loop becomes one block of the outer loop, whose characteristic equation then governs every response.
<!-- note-content:end -->

[Previous](<../14 - Control-loop hardware/PDC-37 - Control valves, controllers and instrumentation diagrams.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<PDC-39 - Tuning a cascade with the Nichols chart.md>)
