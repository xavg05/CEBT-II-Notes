[Previous](<PDC-40 - Dynamic feedforward control.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<PDC-42 - Ratio control and criteria for feedforward.md>)

<!-- note-content:start -->
# PDC-41: Static feedforward combined with feedback

## Overview

Assumed: dynamic feedforward, closed-loop transfer functions, partial fractions and the final-value theorem.

A static feedforward controller uses only the steady-state gain of the ideal compensator. It is cheap and robust, and with a feedback loop it already removes the steady effect of a measured disturbance. In the example below, proportional feedback alone leaves an offset of one third of the disturbance and a peak of 0.42. Adding static feedforward removes the offset and cuts the peak to 0.15. The transient that remains is caused by the different speeds of the disturbance and process paths, which a static gain cannot match.

## Intuition

A static compensator moves the valve by exactly the amount needed at steady state, but all at once. If the disturbance acts faster than the valve's effect, the output first moves in the disturbance's direction, then returns as the slower correction catches up. Feedback then has only this transient left to handle, instead of the whole disturbance.

## Derivation

**Step 1: static gain from the final-value theorem.**


**Equation (117)**

```math
G_{FF}=K_{FF}=-\left.\frac{G_d}{G_pG_{md}G_v}\right|_{s=0}.
```


*Reason:* for a step disturbance, the steady effects cancel if the compensator's steady gain equals that of the full dynamic compensator, which is its value at $`s=0`$.

**Step 2: the example.** Take $`G_d=1/(10s+1)`$, $`G_p=2/(20s+1)`$, $`G_{md}=G_v=1`$, proportional feedback with $`K_c=1`$, and a unit step disturbance. Then $`K_{FF}=-\tfrac12\cdot(20s+1)/(10s+1)|_{s=0}=-\tfrac12`$.

**Step 3: combine the parallel paths.** The disturbance reaches $`y`$ directly through $`G_d`$ and through the compensator and process, $`K_{FF}G_p`$:


**Equation (118)**

```math
\bar y\big|_{\text{open}}=\left(-\frac12\cdot\frac{2}{20s+1}+\frac1{10s+1}\right)\bar x_d=\frac{10s}{(10s+1)(20s+1)}\bar x_d.
```


*Reason:* over a common denominator the numerator is $`-(10s+1)+(20s+1)=10s`$. The factor $`s`$ shows that the combined path has zero steady gain: static cancellation is exact at steady state but not during the transient.

**Step 4: close the feedback loop.** This combined path is now the effective disturbance transfer function, and the loop product is $`G_cG_p=2/(20s+1)`$:


```math
\frac{\bar y}{\bar x_d}=\frac{10s/((10s+1)(20s+1))}{1+2/(20s+1)}=\frac{10s}{(10s+1)(20s+3)}.
```


*Reason:* $`1+2/(20s+1)=(20s+3)/(20s+1)`$, and the $`(20s+1)`$ factors cancel.

**Step 5: invert for a unit step.** With $`\bar x_d=1/s`$,


**Equation (119)**

```math
\bar y=\frac{10}{(10s+1)(20s+3)}=\frac{10}{10s+1}-\frac{20}{20s+3}\ \Rightarrow\ y'=e^{-t/10}-e^{-3t/20}.
```


*Reason:* cover-up gives $`10/(20(-1/10)+3)=10`$ for the first term and $`10/(10(-3/20)+1)=-20`$ for the second. The offset is zero.

Without feedforward the disturbance path is $`G_d`$ alone:


```math
\bar y=\frac1s\frac{1/(10s+1)}{1+2/(20s+1)}=\frac{20s+1}{s(10s+1)(20s+3)}=\frac1{3s}+\frac{10}{10s+1}-\frac43\frac{20}{20s+3},
```



**Equation (120)**

```math
y'=\frac13+e^{-t/10}-\frac43e^{-3t/20}.
```


The offset is 1/3, the proportional-control result $`1/(1+K_cK_p)`$.

![Regulator response with feedback only and with feedback plus static feedforward](../figs/PDC-41-static-feedforward-response.png)

## Motivation and explanation

**Reading the curves.** Without feedforward the output peaks at 0.417 at $`t=13.9`$ and settles to 1/3. With static feedforward it peaks at 0.148 at $`t=8.1`$, where $`de^{-t/10}/dt=de^{-3t/20}/dt`$, and returns to zero. The remaining transient exists because the disturbance acts through a 10-unit lag while the compensating valve move acts through a 20-unit lag. The disturbance wins at first, then the correction catches up. A dynamic compensator with the lead–lag $`(20s+1)/(10s+1)`$ would remove this transient too.

**Why the peak is lower with feedforward.** The feedforward compensator does not wait for an error. Feedback alone must first see the error grow before it can act, so the full disturbance enters the slow loop. With feedforward, the correction starts at the same instant as the disturbance.

**Stability is unchanged.** Both cases share the characteristic equation $`20s+3=0`$, a single pole at $`-0.15`$. The $`(10s+1)`$ factor, and the $`e^{-t/10}`$ term, belong to the disturbance path outside the loop, so they are the same with or without feedforward. Feedforward changed the numerator of the regulator transfer function, not its denominator.

**When static is enough.** Static feedforward works well when the disturbance and process paths have similar dynamics, or when feedback can handle the short transient. It is less sensitive to modelling errors in the dynamics, because it uses only steady gains, which are usually known better than time constants.

## Link to other topics

The same parallel-path algebra applies to any combination of feedforward and feedback. Ratio control applies static feedforward between two flows.

## Conclusion

Static feedforward removes the steady effect of a measured disturbance, and feedback removes what remains. The leftover transient reflects the mismatch in speed between disturbance and process paths.
<!-- note-content:end -->

[Previous](<PDC-40 - Dynamic feedforward control.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<PDC-42 - Ratio control and criteria for feedforward.md>)
