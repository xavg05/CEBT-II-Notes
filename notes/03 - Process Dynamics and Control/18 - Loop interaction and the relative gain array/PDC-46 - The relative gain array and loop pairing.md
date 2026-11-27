[Previous](<PDC-45 - Loop interaction and the steady-state gain matrix.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<../19 - Control degrees of freedom/PDC-47 - Control degrees of freedom and the vaporiser.md>)

<!-- note-content:start -->
# PDC-46: The relative gain array and loop pairing

## Overview

Assumed: the steady-state gain matrix and matrix inversion.

With $`n`$ manipulated and $`n`$ controlled variables, which manipulated variable should control which output? The relative gain $`\lambda_{ij}`$ compares the steady gain from $`u_j`$ to $`y_i`$ with all other loops open against the same gain with all other loops closed and holding their outputs at setpoint. Values near one mean closing the other loops hardly affects this pairing. Zero or negative values must be avoided. For a binary distillation column with reflux and steam as inputs, $`\lambda_{11}=1.029`$, so reflux should control top composition and steam bottoms composition, with very little interaction.

## Intuition

Suppose $`u_1`$ is chosen to control $`y_1`$. While the other loops are in manual, moving $`u_1`$ changes $`y_1`$ by some amount. Now put the other loops in automatic. When $`u_1`$ moves, they react to hold their own outputs, and their moves also reach $`y_1`$. If those side effects are small, $`u_1`$ sees the same process either way and its controller can be tuned once. If they are large, the loop behaves differently depending on whether the others are running. If they reverse the sign of the gain, the loop becomes unstable when the others are switched on.

## Derivation

**Step 1: define the relative gain.**


**Equation (131)**

```math
\lambda_{ij}=\frac{\left(\dfrac{\Delta y_i}{\Delta u_j}\right)_{\Delta u_k=0,\ k\neq j}}{\left(\dfrac{\Delta y_i}{\Delta u_j}\right)_{\Delta y_p=0,\ p\neq i}}.
```


In the numerator all other inputs are fixed (other loops open). In the denominator all other inputs move as needed to hold every other output at setpoint (other loops closed with integral action). The matrix $`\Lambda=[\lambda_{ij}]`$ is the relative gain array (RGA).

**Step 2: evaluate a 2×2 system.** From $`\Delta y_1=K_{11}\Delta u_1+K_{12}\Delta u_2`$ and $`\Delta y_2=K_{21}\Delta u_1+K_{22}\Delta u_2`$, the open-loop gain is $`(\Delta y_1/\Delta u_1)_{\Delta u_2=0}=K_{11}`$. Holding $`\Delta y_2=0`$ requires $`\Delta u_2=-K_{21}\Delta u_1/K_{22}`$, so the closed-loop gain is $`K_{11}-K_{12}K_{21}/K_{22}`$. Therefore


**Equation (132)**

```math
\lambda_{11}=\frac{K_{11}}{K_{11}-K_{12}K_{21}/K_{22}}=\frac{K_{11}K_{22}}{K_{11}K_{22}-K_{12}K_{21}},\qquad\Lambda=\begin{bmatrix}\lambda_{11}&1-\lambda_{11}\\1-\lambda_{11}&\lambda_{11}\end{bmatrix}.
```


*Reason:* the same algebra for the other elements gives $`\lambda_{22}=\lambda_{11}`$ and $`\lambda_{12}=\lambda_{21}=-K_{12}K_{21}/(K_{11}K_{22}-K_{12}K_{21})=1-\lambda_{11}`$. One number describes the whole 2×2 array.

**Step 3: general formula.** For an $`n\times n`$ system with $`\Delta y=K\Delta u`$, a unit step in $`u_j`$ alone gives $`\Delta y_i=K_{ij}`$, the open-loop gain. Inverting, $`\Delta u=K^{-1}\Delta y`$; demanding a unit change in $`y_i`$ alone with all other outputs held requires $`\Delta u_j=(K^{-1})_{ji}`$, so the closed-loop gain is $`1/(K^{-1})_{ji}`$. Hence


**Equation (133)**

```math
\lambda_{ij}=K_{ij}(K^{-1})_{ji}=K_{ij}H_{ij},\qquad H=(K^{-1})^{\mathsf T},\quad\text{no summation over }i\text{ or }j.
```


The RGA is the element-by-element product of $`K`$ and the transpose of its inverse.

*Reason for row and column sums of one:* $`\sum_j\lambda_{ij}=\sum_jK_{ij}(K^{-1})_{ji}=(KK^{-1})_{ii}=1`$, and similarly $`\sum_i\lambda_{ij}=(K^{-1}K)_{jj}=1`$.

**Step 4: a 2×2 numerical example.** For $`K=\begin{bmatrix}2&4\\1&3\end{bmatrix}`$, $`\det K=2`$ and $`K^{-1}=\tfrac12\begin{bmatrix}3&-4\\-1&2\end{bmatrix}`$. Equation (133) gives $`\Lambda=\begin{bmatrix}3&-2\\-2&3\end{bmatrix}`$. The diagonal pairing has $`\lambda=3`$: closing the other loop cuts each loop's effective gain to one third.

**Step 5: distillation column.** Top and bottoms compositions $`x_D,x_B`$ respond to reflux $`F_R`$, steam (boil-up) $`F_v`$ and feed composition $`x_F`$:


```math
\bar x_D=\frac{0.5e^{-3s}}{12s+1}\bar F_R-\frac{0.07e^{-2s}}{15s+1}\bar F_v+\frac{0.7e^{-5s}}{14s+1}\bar x_F,
```



```math
\bar x_B=\frac{0.04e^{-3s}}{12s+1}\bar F_R-\frac{0.2e^{-2s}}{10s+1}\bar F_v+\frac{1.3e^{-3s}}{12s+1}\bar x_F.
```


![Binary distillation column with reflux and boil-up as manipulated variables](../figs/PDC-46-distillation-column.png)

Setting $`s=0`$:

| | $`F_R`$ | $`F_v`$ |
|---|---|---|
| $`x_D`$ | 0.5 | −0.07 |
| $`x_B`$ | 0.04 | −0.2 |

$`\det K=0.5(-0.2)-0.04(-0.07)=-0.0972\neq0`$, so the column is controllable. Then $`\lambda_{11}=(0.5)(-0.2)/(-0.0972)=1.029`$:

| | $`F_R`$ | $`F_v`$ |
|---|---|---|
| $`x_D`$ | 1.029 | −0.029 |
| $`x_B`$ | −0.029 | 1.029 |

Pair reflux with $`x_D`$ and steam with $`x_B`$. With the bottoms loop closed, the gain from reflux to $`x_D`$ falls only from 0.5 to 0.486. The result is physically expected: reflux enters at the top and steam at the bottom, so each acts most strongly on the composition at its own end.

## Motivation and explanation

**Reading the values.**

- $`\lambda_{ij}=1`$: open- and closed-loop gains are equal; the other loops do not affect this pairing. Ideal.
- $`\lambda_{ij}=0`$: $`u_j`$ has no direct steady effect on $`y_i`$; control works only through the other loops. Avoid.
- $`0<\lambda_{ij}<1`$: the other loops increase the effective gain. Interaction exists; in a 2×2 system $`\lambda=0.5`$ is the worst positive case.
- $`\lambda_{ij}>1`$: the other loops reduce the effective gain. As $`\lambda_{ij}\to\infty`$, control of $`y_i`$ by $`u_j`$ becomes impossible.
- $`\lambda_{ij}<0`$: the gain changes sign when the other loops close, so a loop tuned on its own becomes unstable when the others are switched on. Avoid.

Select pairings with $`\lambda_{ij}`$ positive and as close to one as possible.

**A larger example.** A hydrocracker column with four compositions and four flows has


```math
\Lambda=\begin{bmatrix}0.931&0.150&0.080&-0.164\\-0.011&-0.429&0.286&1.154\\-0.135&3.314&-0.270&-1.910\\0.215&-2.03&0.900&1.919\end{bmatrix}.
```


Each output needs a different input. Of all one-to-one assignments, only three avoid negative elements, and the one closest to unity throughout is $`y_1`$–$`u_1`$ (0.931), $`y_2`$–$`u_4`$ (1.154), $`y_3`$–$`u_2`$ (3.314) and $`y_4`$–$`u_3`$ (0.900). The $`y_3`$–$`u_2`$ loop will still feel strong interaction, so it may need detuning.

**Limitations.** The RGA is a steady-state measure. It assumes the other loops have integral action and settle, and it says nothing about stability or dynamic interaction; steady-state and dynamic requirements can conflict. It is independent of the units of the variables, which is one reason it is useful. Where interaction is strong, the options are to detune some loops, to add decoupling controllers that cancel the cross paths using a model, or to use a centralised multivariable controller that moves all inputs using all measurements, abandoning one-to-one pairing.

**Predictive control.** Model predictive control (MPC), and its industrial forms such as dynamic matrix control, uses a plant model to predict future outputs and chooses all manipulated moves together, with feedback correcting the predictions. The Smith predictor, an early predictive scheme, compensates dead time by feeding back a model's prediction. These methods handle interaction and constraints directly and are widely used on large units.

## Link to other topics

The same pairing question arises qualitatively in the control-strategy examples, where heuristics stand in for gain data. The distillation pairing reappears in the energy-balance and material-balance schemes.

## Conclusion

The relative gain compares a loop's gain with the other loops open and closed. Choosing pairings with values close to one, and never zero or negative, gives loops that behave the same whether or not their neighbours are in automatic.
<!-- note-content:end -->

[Previous](<PDC-45 - Loop interaction and the steady-state gain matrix.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<../19 - Control degrees of freedom/PDC-47 - Control degrees of freedom and the vaporiser.md>)
