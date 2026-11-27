[Previous](<../18 - Loop interaction and the relative gain array/PDC-46 - The relative gain array and loop pairing.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<PDC-48 - Designing control for a three-phase separator.md>)

<!-- note-content:start -->
# PDC-47: Control degrees of freedom and the vaporiser

## Overview

Assumed: dynamic mass and energy balances, the Gibbs phase rule and the boiler model.

Before choosing control loops, one must know how many variables can be set independently. The control degrees of freedom are found by counting variables and equations, then removing those fixed by equipment design or by upstream conditions. For most practical problems the result equals the number of independently adjustable valves, and it includes loops needed only to keep inventories in bounds. A steam-heated vaporiser has three: for example feed flow sets throughput, vapour flow sets pressure (and hence temperature) and steam sets liquid inventory.

## Intuition

Each valve is a knob. With three knobs one can hold three things, no more. Choosing which three is the art of control strategy: some quantities must be held for safety or stability (levels, pressures), some for the product (temperature, composition), and one usually for the production rate. The Gibbs phase rule answers a different question, how many intensive properties can vary independently at equilibrium. It does not count flows or holdups, so it does not give the number of loops.

## Derivation

![Steam-heated vaporiser with liquid feed F, vapour product G, liquid volume V_L and heat input Q_H](../figs/PDC-47-vaporiser.png)

**Step 1: list candidate controlled variables.** Feed rate, product rate, pressure, temperature and liquid level. A single-component feed at vapour–liquid equilibrium has one thermodynamic degree of freedom (phase-rule degrees of freedom $`C-P+2=1-2+2=1`$), so pressure and temperature are not independent. That leaves four candidates. There are three valves: feed, vapour and steam.

**Step 2: write the balances.** With liquid and vapour volumes $`V_L`$, $`V_G`$, densities $`\rho_L`$, $`\rho_G`$, specific internal energies $`\hat U_L`$, $`\hat U_G`$, feed enthalpy $`\hat H_F`$, vapour enthalpy $`\hat H_G`$, mass flows $`F`$, $`G`$ and heat input $`Q_H`$:


**Equation (134)**

```math
\frac{d}{dt}\left[\rho_LV_L+\rho_GV_G\right]=F-G,
```



**Equation (135)**

```math
\frac{d}{dt}\left[\rho_LV_L\hat U_L+\rho_GV_G\hat U_G\right]=F\hat H_F-G\hat H_G+Q_H.
```


**Step 3: reduce to two state equations.** At equilibrium all properties of the contents depend only on $`T`$, and $`V_G=V-V_L`$ with fixed vessel volume $`V`$. By the chain rule $`d\rho_L/dt=(d\rho_L/dT)(dT/dt)`$, and $`dV_G/dt=-dV_L/dt`$:


```math
(\rho_L-\rho_G)\frac{dV_L}{dt}+\left[V_L\frac{d\rho_L}{dT}+(V-V_L)\frac{d\rho_G}{dT}\right]\frac{dT}{dt}=F-G,
```



**Equation (136)**

```math
(\rho_L\hat U_L-\rho_G\hat U_G)\frac{dV_L}{dt}+\left[V_L\frac{d(\rho_L\hat U_L)}{dT}+(V-V_L)\frac{d(\rho_G\hat U_G)}{dT}\right]\frac{dT}{dt}=F\hat H_F-G\hat H_G+Q_H.
```


*Reason:* the product rule separates each storage term into a change of volume at fixed properties and a change of properties at fixed volume. All coefficients are known functions of $`T`$, so the two linear equations can be solved for $`dT/dt`$ and $`dV_L/dt`$. Pressure follows from $`T`$ through the vapour-pressure curve.

**Step 4: count.** Variables: $`F`$, $`G`$, $`Q_H`$, $`V_L`$, $`T`$, $`V`$, $`\hat H_F`$, seven in all. $`V`$ is fixed by the equipment and there are two equations, leaving $`7-1-2=4`$. The feed enthalpy is set upstream, leaving


```math
N_{FC}=3,
```


which equals the number of valves.

## Motivation and explanation

**The general rule.** For most practical problems the control degrees of freedom equal the number of independent inputs that can be manipulated. The count includes inventory control: levels and pressures in non-self-regulating units must be controlled to keep the plant operable, and those loops use up degrees of freedom. Formal methods count control degrees of freedom more carefully, but they sometimes need subtle interpretation, so counting from the balances is the safest check.

**Choosing the three loops.** One assignment is: feed flow sets throughput, vapour flow controls pressure (and so temperature), and steam controls level. The vapour valve acts directly on pressure, because opening it removes vapour and pressure falls at once. Steam acts on level by changing the boil-off. Other assignments are possible. If a downstream user sets the vapour demand, the vapour valve is on flow control; then steam must hold pressure by generating vapour as fast as it is withdrawn, and the feed valve holds level, as in a boiler drum. Alternatively steam can be fixed to set the boil-up, with vapour on pressure control and feed on level control. Each choice is consistent with $`N_{FC}=3`$. They differ in which variable is held tightly and how directly each valve affects its controlled variable.

**Thermodynamic versus control degrees of freedom.** The phase rule removed one candidate (temperature and pressure cannot both be set). The control count then decided how many of the remaining four can be held. The two counts answer different questions, and both are needed.

**Assumptions.** Equilibrium between liquid and vapour, a pure component and uniform contents. With a mixture, composition becomes a variable and the counts change.

## Link to other topics

The same balances, linearised, gave the boiler's transfer-function matrix. The degree-of-freedom count is the upper limit on the number of loops in any pairing analysis.

## Conclusion

Counting variables and equations gives the number of independent loops, three for the vaporiser. Which three to close is then decided by directness, speed and the plant's objectives.
<!-- note-content:end -->

[Previous](<../18 - Loop interaction and the relative gain array/PDC-46 - The relative gain array and loop pairing.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<PDC-48 - Designing control for a three-phase separator.md>)
