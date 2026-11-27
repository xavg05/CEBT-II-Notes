[Previous](<PDC-41 - Static feedforward combined with feedback.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<../17 - Level control and nonlinear processes/PDC-43 - Level control of an integrating tank.md>)

<!-- note-content:start -->
# PDC-42: Ratio control and criteria for feedforward

## Overview

Assumed: feedforward and cascade control, and flow measurement.

Ratio control holds the ratio of two flows constant. The uncontrolled ("wild") flow is measured and multiplied by the desired ratio to give the setpoint of the manipulated flow's controller. This is static feedforward. Computing the measured ratio and controlling it by feedback instead makes the loop gain depend on the wild flow, which is a built-in nonlinearity. A composition measurement can trim the ratio setpoint in a cascade. Five criteria decide whether any feedforward scheme is worth installing.

## Intuition

Blending two streams to a fixed composition needs a fixed proportion. If the wild stream rises by 10 %, the manipulated stream must rise by 10 % too, immediately and regardless of why the wild stream changed. Measuring the wild flow and scaling it gives the right setpoint without waiting for any composition error, just as a cook scales a recipe to the amount of the main ingredient.

## Derivation

**Step 1: define the ratio.** With manipulated flow $`F_M`$ and wild flow $`F_W`$,


**Equation (121)**

```math
R=\frac{F_M}{F_W}.
```


**Step 2: simple feedforward ratio control.** A multiplying relay (FY, ×) computes $`F_{M,sp}=R_{sp}F_W`$ and passes it as the setpoint of a conventional flow controller (FC) on the manipulated stream.

![Simple feedforward ratio control: the wild flow times R_sp sets the manipulated flow controller's setpoint](../figs/PDC-42-simple-ratio.png)

*Reason:* the flow loop is fast, so the manipulated flow follows its setpoint closely. The scheme responds to every change in $`F_W`$ without any composition error appearing. The flow controller's own gain does not depend on $`F_W`$.

**Step 3: feedback ratio control.** Both flows are measured, a dividing relay (FY, ÷) computes $`R=F_M/F_W`$, and a ratio controller (RC) adjusts the manipulated valve to hold $`R`$ at $`R_{sp}`$.

![Feedback ratio control: the measured flow ratio is controlled directly](../figs/PDC-42-feedback-ratio.png)

The controlled variable responds to the manipulated flow with local gain


**Equation (122)**

```math
\frac{\partial R}{\partial F_M}=\frac1{F_W}.
```


*Reason:* differentiating $`R=F_M/F_W`$ at fixed $`F_W`$ shows that the process gain seen by the ratio controller is inversely proportional to the wild flow. A loop tuned at full throughput has twice the loop gain at half throughput, so it may become oscillatory at low rates. The simple scheme avoids this.

**Step 4: cascade ratio control.** Neither scheme measures the blend composition. If the stream compositions drift, a fixed ratio gives the wrong product and steady offset in composition is not prevented. An analyser controller (AC) on the blended stream can set $`R_{sp}`$, so composition feedback trims the ratio while the ratio loop provides fast feedforward. The cost is the analyser.

![Cascade ratio control: a composition controller adjusts the ratio setpoint](../figs/PDC-42-cascade-ratio.png)

## Motivation and explanation

**Criteria for using feedforward.**

1. *Keep it simple.* If feedback alone gives acceptable control, feedforward is unnecessary. It is justified when tight control is required and deviations must be small.
2. *A measurement must exist.* The disturbance variable must be measured or measurable; adding a sensor to an existing plant is not always possible.
3. *It must matter.* The measured disturbance must be an important one. Compensating a minor disturbance adds cost for little benefit.
4. *The manipulated variable must not affect the measured disturbance.* If moving the valve changes the measured variable, the measurement is inside a loop and the scheme is a cascade, not feedforward. This criterion is what distinguishes the two structures.
5. *There must be time to act.* The disturbance must reach the output no sooner than the manipulated variable can; otherwise the ideal compensator needs a negative delay and cannot be built.

**Ratio control and these criteria.** Ratio control usually passes all five: the wild flow is easily measured, it is the dominant disturbance to blend composition, the manipulated flow does not change it, and both flows act on the blend at the same point, so the dynamics match closely and static compensation suffices.

**Linear analysis of feedback ratio control.** The information-flow diagram of feedback ratio control contains a division, so it is not a linear block diagram. It can be linearised about an operating point, but the gain in equation (122) changes with throughput, which is exactly the problem.

## Link to other topics

The variable-gain problem is an example of process nonlinearity, treated more generally with pH control. Ratio controllers reappear in flash-drum and distillation schemes, for example holding a reflux-to-distillate or feed-to-vapour ratio.

## Conclusion

Ratio control is static feedforward between flows. The multiplier form keeps the loop gain constant, the divider form does not, and composition feedback can trim the ratio when the streams themselves vary.
<!-- note-content:end -->

[Previous](<PDC-41 - Static feedforward combined with feedback.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<../17 - Level control and nonlinear processes/PDC-43 - Level control of an integrating tank.md>)
