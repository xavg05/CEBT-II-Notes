[Previous](<PDC-26 - PID control, derivative kick and reset windup.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<../11 - Frequency response and Bode plots/PDC-28 - The frequency response theorem.md>)

<!-- note-content:start -->
# PDC-27: Controller gain units, proportional band and direct or reverse action

## Overview

Assumed: proportional control and the heated stirred tank.

A controller gain has units that depend on what the controller measures and drives. Industrial controllers work in percentages of instrument ranges, so their gains are dimensionless; some vendors quote the proportional band instead. The sign of the gain must also match the process: a heater needs less heat when it is too hot (reverse action), while a cooler needs more coolant (direct action). Getting the sign wrong turns negative feedback into positive feedback.

## Intuition

A controller does not see degrees Celsius or kilowatts. It sees a sensor signal scaled between 0 and 100 % of the sensor's range and sends an output scaled between 0 and 100 % of the actuator's range. A gain quoted in physical units must therefore be converted using both ranges. The sign question is separate: it depends only on whether opening the actuator raises or lowers the controlled variable.

## Derivation

**Step 1: dimensionless gain and proportional band.** If error and output are both percentages of range, the gain $`\tilde K_c`$ is dimensionless (percent per percent). The proportional band is the error, as a percentage of the measurement range, that drives the output across its whole range:


**Equation (87)**

```math
\mathrm{PB}=\frac{100}{\tilde K_c}.
```


*Reason:* full output travel is 100 % and the output changes by $`\tilde K_c`$ % per % of error, so it takes $`100/\tilde K_c`$ % of error to move the output fully. A narrow band means high gain.

**Step 2: convert a physical gain.** In the heated tank, temperature $`T`$ is measured over 80–200 °C and the heater delivers 0–40 kW. A gain $`K_c=1\ \mathrm{kW/°C}`$ is implemented as three blocks in series: error scaled into percent of the 120 °C sensor span, the dimensionless controller, and percent output scaled into the 40 kW heater span.

![Scaling a physical controller gain through the sensor range, the dimensionless controller and the actuator range](../figs/PDC-27-controller-scaling.png)


**Equation (88)**

```math
K_c=\frac{100}{120}\,\tilde K_c\,\frac{40}{100}\ \Rightarrow\ \tilde K_c=1\times\frac{120}{100}\times\frac{100}{40}=3\ \%/\%,\qquad \mathrm{PB}=33.3\ \%.
```


*Reason:* gains of blocks in series multiply. The sensor block converts °C into percent of span; the actuator block converts percent into kilowatts. Solving for $`\tilde K_c`$ removes both. A 40 °C error (33.3 % of the 120 °C span) drives the heater from zero to full power.

**Step 3: decide the sign for a heater.** With proportional control $`Q'=K_c\epsilon'=-K_cT'`$ (setpoint fixed). If $`T`$ is too high, less heat is wanted: $`T'>0\Rightarrow Q'<0`$, which requires $`K_c>0`$. The manipulated variable moves opposite to the controlled variable, which is called **reverse action**.

**Step 4: decide the sign for a cooler.** With coolant flow $`q_c`$ manipulated, $`q_c'=-K_cT'`$. If $`T`$ is too high, more coolant is wanted: $`T'>0\Rightarrow q_c'>0`$, which requires $`K_c<0`$. The manipulated variable moves with the controlled variable, which is called **direct action**.

Rather than carry negative gains, one may keep $`K_c>0`$ and insert a $`-1`$ block (an action switch on the controller) between controller and actuator.

![Cooler loop with a positive controller gain and a sign-inverting block](../figs/PDC-27-sign-inverter.png)

## Motivation and explanation

**The sign is fixed by the process gain.** A feedback loop must oppose deviations, so the product of the signs round the loop, including the minus sign at the comparator, must be negative. The heater's process gain from $`Q`$ to $`T`$ is positive, so the controller gain must be positive. The cooler's process gain from $`q_c`$ to $`T`$ is negative, so the controller gain (or the $`-1`$ block) must supply the compensating sign. The magnitude can be tuned later; the sign must be right first, because a wrong sign drives the valve to its limit at the first disturbance.

**Conventions differ.** "Direct" and "reverse" are defined here by how the manipulated variable moves relative to the controlled variable, with error $`y_{sp}-y_m`$. Several textbooks and vendors define the terms by the error instead, and some define error as $`y_m-y_{sp}`$, which reverses the labels. The physical requirement stated above does not depend on the naming, so it is the safe test.

**Units carry meaning.** A gain of 1 kW/°C says what one degree of error does to the heater. The dimensionless 3 %/% says the same thing only for one choice of instrument ranges. Changing the sensor to a 0–400 °C span, with $`K_c`$ unchanged, would require a new $`\tilde K_c`$ and proportional band. When comparing tuning rules, gains must be in the same units.

**Valve characteristics also matter.** The conversion assumes a linear actuator. A real control valve with a nonlinear characteristic has a local gain that depends on its opening, so the effective loop gain changes with operating point.

## Link to other topics

Direct action returns in level control, where a high level calls for more outflow. Process gains, with their signs, are the entries of the steady-state gain matrix used to pair variables in multivariable plants.

## Conclusion

A controller gain must be converted through both instrument ranges, and its sign must make the loop oppose every deviation. The direct/reverse labels are only a naming of that sign.
<!-- note-content:end -->

[Previous](<PDC-26 - PID control, derivative kick and reset windup.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<../11 - Frequency response and Bode plots/PDC-28 - The frequency response theorem.md>)
