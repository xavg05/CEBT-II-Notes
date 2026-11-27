[Previous](<../17 - Level control and nonlinear processes/PDC-44 - Nonlinear processes - pH control and gain scheduling.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<PDC-46 - The relative gain array and loop pairing.md>)

<!-- note-content:start -->
# PDC-45: Loop interaction and the steady-state gain matrix

## Overview

Assumed: transfer-function matrices for multiple-input multiple-output processes and the final-value theorem.

When a plant has several control loops, a move made by one controller usually disturbs variables that other loops control. That is interaction. Its steady-state part is captured by the steady-state gain matrix $`K`$, whose elements are the transfer-function matrix evaluated at $`s=0`$. The plant is controllable at steady state, in the sense that every controlled variable can be returned to its setpoint after a disturbance, only if $`\det K\neq0`$.

## Intuition

A feed is heated and then flashed in a separator. One loop holds feed flow, one holds flash temperature with steam, one holds pressure with the vapour valve and one holds level with the liquid valve. If the feed flow setpoint is raised accidentally, more cool feed enters, so the vessel temperature drops. The temperature controller adds steam, which vaporises more feed. Meanwhile the extra flow may raise the pressure, while the lower temperature lowers it through vapour–liquid equilibrium, and the pressure controller reacts. All of this changes the liquid inventory, so the level controller acts too. One upset sets four controllers working against and through each other. The same question of which manipulated variable to pair with which controlled variable arises even for a single loop: column top pressure, for example, could be held by condenser coolant or by the vapour product flow.

## Derivation

![Heater and flash separator with flow, temperature, pressure and level loops](../figs/PDC-45-heater-flash-loops.png)

**Step 1: open-loop model.** For two controlled variables $`y_1,y_2`$, two manipulated variables $`u_1,u_2`$ and a disturbance $`D`$, all deviation variables (primes dropped),


```math
\begin{bmatrix}\bar y_1\\\bar y_2\end{bmatrix}=\begin{bmatrix}G_{11}&G_{12}\\G_{21}&G_{22}\end{bmatrix}\begin{bmatrix}\bar u_1\\\bar u_2\end{bmatrix}+\begin{bmatrix}G_{d1}\\G_{d2}\end{bmatrix}\bar D.
```


Each $`G_{ij}`$ is the response of output $`i`$ to input $`j`$ with the other input held constant. The off-diagonal terms are the interaction paths.

**Step 2: steady-state gains.** For steps $`\bar u_j=\Delta u_j/s`$ and $`\bar D=\Delta D/s`$, the final-value theorem multiplies by $`s`$ and lets $`s\to0`$:


**Equation (129)**

```math
\begin{bmatrix}\Delta y_1\\\Delta y_2\end{bmatrix}=\underbrace{\begin{bmatrix}K_{11}&K_{12}\\K_{21}&K_{22}\end{bmatrix}}_{K}\begin{bmatrix}\Delta u_1\\\Delta u_2\end{bmatrix}+\begin{bmatrix}K_{d1}\\K_{d2}\end{bmatrix}\Delta D,\qquad K_{ij}=G_{ij}(0),\ K_{dk}=G_{dk}(0).
```


*Reason:* $`\lim_{s\to0}s\,G(s)\cdot\Delta/s=G(0)\Delta`$ for each stable element. The gain matrix is valid only if every element settles; an integrating element has no finite $`G(0)`$.

**Step 3: steady-state controllability.** After a disturbance $`\Delta D`$ the controllers must find $`\Delta u`$ with $`\Delta y=0`$:


**Equation (130)**

```math
0=K\Delta u+K_d\Delta D\ \Rightarrow\ \Delta u=-K^{-1}K_d\Delta D,\qquad\text{which requires}\quad\det K=K_{11}K_{22}-K_{12}K_{21}\neq0.
```


*Reason:* a unique solution for any $`\Delta D`$ exists only if $`K`$ is invertible.

## Motivation and explanation

**What a singular gain matrix means.** If $`\det K=0`$, the columns of $`K`$ are proportional: both manipulated variables move the two outputs in the same proportion. They then act as a single input, and only one combination of the outputs can be set independently. A disturbance that moves the outputs in any other direction cannot be fully corrected, whatever the controllers do. A physical example is trying to set both the total flow and the composition of a blend using two valves on streams of the same composition.

**Nearly singular is nearly as bad.** Measured gains carry experimental error. If $`\det K`$ is small compared with the products $`K_{11}K_{22}`$ and $`K_{12}K_{21}`$, the required moves $`K^{-1}K_d\Delta D`$ are large and sensitive to small gain errors, and the loops fight hard against each other. Whether a non-zero determinant is meaningful depends on its size relative to the uncertainty in the gains.

**Steady state only.** $`K`$ ignores dynamics. Two processes with the same $`K`$ can interact quite differently in the transient if one path is much faster than the other. The gain matrix answers whether control is possible at all, and which pairings are reasonable, not how well the loops will perform dynamically.

## Link to other topics

The relative gain array, built from $`K`$, ranks the possible pairings of manipulated and controlled variables. The transfer-function matrix is the same object derived for the boiler and the coupled reactor.

## Conclusion

Loops in a multivariable plant interact through the off-diagonal process gains. Evaluating the transfer-function matrix at zero frequency gives the gain matrix, whose determinant tells whether all setpoints can be restored after a disturbance.
<!-- note-content:end -->

[Previous](<../17 - Level control and nonlinear processes/PDC-44 - Nonlinear processes - pH control and gain scheduling.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<PDC-46 - The relative gain array and loop pairing.md>)
