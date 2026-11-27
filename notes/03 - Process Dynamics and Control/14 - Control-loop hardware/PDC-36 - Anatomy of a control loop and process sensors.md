[Previous](<../13 - Controller tuning/PDC-35 - Cohen–Coon tuning from the process reaction curve.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<PDC-37 - Control valves, controllers and instrumentation diagrams.md>)

<!-- note-content:start -->
# PDC-36: Anatomy of a control loop and process sensors

## Overview

Assumed: the feedback block diagram and first-order sensor dynamics.

A real loop is a chain of hardware: a sensor and transmitter in the field, a signal to the control room, a controller, a signal back, a converter and an actuated valve. Each link has a range, a signal standard and possibly dynamics, which together make up $`G_m`$ and $`G_v`$. Pressure, temperature, flow and level are the variables measured most readily. Composition is usually inferred from one of them, and each sensor type has characteristic lags or noise that affect the loop.

## Intuition

The controller only knows what the sensor tells it and can only act through what the valve does. A slow sensor makes the controller act on stale information; a noisy one makes it chase random fluctuations; an indirect one makes it control a substitute for the variable that really matters. Understanding the hardware explains where the extra lags and gains in the block diagram come from.

## Derivation

![Temperature control of a heat exchanger: thermocouple, transmitter, 4–20 mA signals, controller, I/P converter and pneumatic valve](../figs/PDC-36-loop-anatomy.png)

**Step 1: follow the signal.** In the heat-exchanger loop, the cooling-water flow (manipulated variable) is adjusted to hold the hot-fluid outlet temperature (controlled variable). A thermocouple produces millivolts; a transmitter converts them to a 4–20 mA current proportional to the measured range, the process variable (PV). The controller compares PV with the setpoint (SP) and computes its output (OP), 0–100 %, sent as another 4–20 mA signal. In the field an I/P converter turns current into a 3–15 psig air pressure that drives the valve's diaphragm actuator.

*Reason for the standards:* a live zero (4 mA, 3 psig) distinguishes a genuine bottom-of-range reading from a broken wire or lost air supply, which would read 0. Current signals are insensitive to wire resistance over long cable runs, and pneumatic actuators give large forces safely in hazardous areas.

**Step 2: choose the manipulated variable.** After choosing the controlled variable that best represents the control objective, a manipulated variable should have: a clear causal effect on the controlled variable; an automated valve able to change it; a fast response; enough range to cancel large disturbances; and the ability to be moved rapidly without upsetting the rest of the plant.

**Step 3: measure flow by differential pressure.** An orifice plate or venturi narrows the flow; continuity raises the velocity and Bernoulli's equation lowers the pressure. For an incompressible fluid,


**Equation (105)**

```math
q=C_dA_o\sqrt{\frac{2\Delta P}{\rho\,(1-\beta^4)}},
```


where $`\Delta P`$ is the measured pressure difference across the restriction, $`\rho`$ the fluid density, $`A_o`$ the restriction area, $`\beta`$ the ratio of restriction to pipe diameter and $`C_d`$ a discharge coefficient for losses. The measured pressure difference grows as $`q^2`$, so the transmitter or controller must take a square root. At low flow the pressure difference is tiny and the reading imprecise. Turbulence makes the signal noisy, so flow measurements are usually filtered. Turbine meters (more accurate, so used for fiscal metering), ultrasonic transit-time meters and electromagnetic meters are alternatives.

**Step 4: measure temperature through a thermowell.** A thermocouple (two dissimilar metals whose junction voltage depends on the temperature difference from a reference junction) or a resistance thermometer is placed in a metal pocket welded into the pipe. Treating the probe and pocket as a single lumped mass $`m`$ with heat capacity $`c_p`$, heated through area $`A`$ with coefficient $`h`$,


**Equation (106)**

```math
mc_p\frac{dT_m}{dt}=hA(T-T_m)\ \Rightarrow\ \frac{\bar T_m}{\bar T}=\frac{1}{\tau_ms+1},\qquad\tau_m=\frac{mc_p}{hA}.
```


*Reason:* this is the same first-order lag derived for a bare thermocouple. The well adds mass and a poorly conducting gap, raising $`\tau_m`$ to tens of seconds or more, which can be significant in the loop.

**Step 5: measure pressure and level.** Pressure transducers place a diaphragm against the process, which isolates the instrument and transmits the force. The diaphragm deflection is converted to a signal by a resistance element, a piezoelectric crystal (for high pressures), a pneumatic flapper-nozzle relay or a strain gauge. Most read gauge pressure. Level is measured by the hydrostatic pressure difference $`\rho gh`$ across the liquid, by a float or displacer, by the capacitance between a probe and the vessel wall (which can also locate an interface between two liquids), or by radar or radiation absorption, which are not always suitable for automatic control.

## Motivation and explanation

**Sensors become part of the process.** Every lag in $`G_m`$ adds phase lag to the loop and lowers its ultimate gain, exactly as an extra tank would. A thermowell's time constant is therefore a design parameter, not a detail. Flow loops are fast but noisy, so they usually use PI control without derivative action.

**Inferential measurement.** Composition analysers are slow, costly and often sample-based. A distillation bottoms composition is therefore commonly inferred from a tray temperature, which depends on composition at fixed pressure. The inference fails if pressure or another component varies, which is why such loops are often trimmed by an occasional analyser reading.

**Ranges set gains.** The transmitter span decides how many percent of signal correspond to one unit of the process variable. A wide span gives a robust but coarse measurement; a narrow span gives resolution at the cost of saturating on large upsets.

## Link to other topics

The thermowell lag is the sensor dynamics already analysed for a thermocouple in a stirred bath. Flow loops are the fast inner loops in cascade and ratio control.

## Conclusion

A loop's measurement and actuation are physical chains with their own ranges, gains and lags. Choosing them well matters as much as tuning the controller.
<!-- note-content:end -->

[Previous](<../13 - Controller tuning/PDC-35 - Cohen–Coon tuning from the process reaction curve.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<PDC-37 - Control valves, controllers and instrumentation diagrams.md>)
