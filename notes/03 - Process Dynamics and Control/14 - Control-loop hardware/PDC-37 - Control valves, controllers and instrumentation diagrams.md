[Previous](<PDC-36 - Anatomy of a control loop and process sensors.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<../15 - Cascade control/PDC-38 - Cascade control - structure and closed-loop algebra.md>)

<!-- note-content:start -->
# PDC-37: Control valves, controllers and instrumentation diagrams

## Overview

Assumed: the control loop's hardware chain and process gains.

The control valve is the most common final control element. Its inherent characteristic, the relation between stem position and flow at constant pressure drop, comes in three forms: linear, equal percentage and quick opening. The choice is made so that the installed valve, working against the rest of the piping, gives a loop gain that stays roughly constant over the operating range. Controllers combine a comparator and a calculation, today usually digital. Loops are documented on process flow diagrams and, in full, on piping and instrumentation diagrams using standard letter codes.

## Intuition

A valve is a variable restriction. Moving the plug changes the flow area, but the flow also depends on how much of the available pressure difference the valve receives. In a long pipeline, opening the valve raises the flow, which raises pipe friction and leaves less pressure across the valve. The valve's own characteristic can be shaped to compensate. Getting this right keeps the process gain seen by the controller roughly constant, so one set of tuning constants works at high and low throughput.

## Derivation

![Pneumatic globe control valve: diaphragm actuator, spring, stem, plug and seat](../figs/PDC-37-control-valve.png)

**Step 1: actuation.** Air pressure on the diaphragm compresses a spring and moves the stem; the plug's position relative to the seat sets the flow resistance. Whether loss of air leaves the valve open or shut (fail-open or fail-closed) is chosen for safety; for example a cooling-water valve normally fails open.

![Inherent valve characteristics: equal percentage, linear and fast opening](../figs/PDC-37-valve-characteristics.png)

**Step 2: inherent characteristics.** Let $`f=q/q_{\max}`$ at constant pressure drop and let $`v`$ be the fractional stem position. A linear valve has $`f=v`$. An equal-percentage valve gives the same fractional change in flow for each equal change in position:


**Equation (107)**

```math
\frac{1}{q}\frac{dq}{dv}=\ln R\quad\Rightarrow\quad f=R^{\,v-1},
```


where the rangeability $`R`$, typically 20–50, is the ratio of maximum to minimum controllable flow.

*Reason:* integrating $`d\ln q=\ln R\,dv`$ from $`v`$ to 1 gives $`\ln(q/q_{\max})=(v-1)\ln R`$. Equivalently $`q\propto R^{v}`$, so the base of the exponential law is the rangeability; at $`v=0`$ the law gives $`f=1/R`$, the minimum controllable flow, and a real valve departs from it as it shuts. With $`R=50`$, the valve passes 14 % of full flow at half open and 46 % at 80 % open. A quick-opening valve gives most of its flow in the first part of its travel.

**Step 3: installed characteristic.** In service, the valve shares the pump's pressure difference with pipes, exchangers and fittings whose loss grows roughly as $`q^2`$. As the valve opens, the pressure across it falls. A linear valve then behaves more like a quick-opening one: high gain at low opening, low gain near full opening. An equal-percentage valve, whose gain grows with opening, partly offsets this and gives a nearly linear installed curve.

## Motivation and explanation

**Choosing a characteristic.** Linear valves suit services where the valve takes most of the system pressure drop, so its pressure drop stays nearly constant; equal-percentage valves suit services where pipework and equipment take much of the drop, and many liquid and small gas duties; quick-opening valves suit on/off duty, where the aim is maximum flow quickly. In each case the aim is the same: a process gain that does not vary strongly with load, because the controller is tuned for one gain.

**Other final elements.** Variable-speed pumps and electrical heaters are also final control elements; their gains and lags enter $`G_v`$ in the same way.

**Controllers.** A controller performs two functions: a comparator that forms the error, and a calculator that turns the error into an output with the P, PI or PID algorithm. Analogue controllers act continuously on electrical or pneumatic signals. Digital controllers sample the measurement, typically several times a second or faster, and compute a new output each sample. If sampling is fast compared with the process dynamics they behave like the continuous controllers analysed here. Otherwise the sampling and hold add an effective delay of about half a sample, and analysis uses the discrete analogue of the Laplace transform, the z-transform.

**Documentation.** A process flow diagram shows only the control strategy, for example a flow controller FC acting on a valve. A piping and instrumentation diagram shows every element of each loop, for example the orifice and flow transmitter FT as well as FC and the valve.

![PFD and P&ID representations of a flow control loop](../figs/PDC-37-PFD-PID-symbols.png)

Instrument tags follow the ISA convention. The first letter names the measured variable (A analysis, F flow, L level, P pressure, T temperature, and others). Succeeding letters name the function (C controller, T transmitter, I indicator, V valve, Y computation, A alarm, H/L high/low). So TT is a temperature transmitter, LIC a level-indicating controller and FY a flow computing relay such as a multiplier.

## Link to other topics

Valve characteristics are a deliberate nonlinearity used to cancel another, a strategy that returns in the nonlinear-process note. Flow controllers with FY relays implement ratio control.

## Conclusion

Valves are chosen so that the installed loop gain stays roughly constant, and controllers are now digital but fast enough to treat as continuous. Standard symbols record which measurement drives which valve.
<!-- note-content:end -->

[Previous](<PDC-36 - Anatomy of a control loop and process sensors.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<../15 - Cascade control/PDC-38 - Cascade control - structure and closed-loop algebra.md>)
