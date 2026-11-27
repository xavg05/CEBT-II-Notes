[Previous](<PDC-47 - Control degrees of freedom and the vaporiser.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<../20 - Flash drum control/PDC-49 - Control of an adiabatic flash drum.md>)

<!-- note-content:start -->
# PDC-48: Designing control for a three-phase separator

## Overview

Assumed: control degrees of freedom and inventory control.

A partially vaporised feed separated into vapour, organic liquid and aqueous liquid gives five manipulated variables. Two must hold the liquid inventories, leaving three for strategic objectives: throughput, pressure and temperature. A stepwise procedure assigns them: first the throughput valve, then the quality and safety loops, then the inventory loops. Heuristics of direct action, cause and effect, immediate response and close adjustment guide each choice.

## Intuition

Start with what the plant is for. The production rate is the master decision, so it should be set by the most direct valve available. Then decide which variables determine product quality and safety, and give each the valve that acts on it most strongly and quickly. Whatever remains must keep the plant's inventories from drifting, and those loops are usually obvious once the others are fixed.

## Derivation

**Step 1: count.** The manipulated variables are feed flow, vapour flow, organic liquid flow, aqueous liquid flow and heater duty: five in all. Two liquid inventories, the organic layer and the aqueous layer, must be held, leaving three strategic degrees of freedom. The objectives are a target processing rate and regulated flash pressure and temperature.

**Step 2: set the processing rate.** A flow controller on the feed sets throughput directly. The liquid product streams then remain free for inventory control. Using the feed instead for inventory control would set throughput only indirectly, through a chain of other loops, and would make it depend on feed composition. *Heuristic (direct action):* adjust the regulated quantity by the most direct route available, avoiding dependence on other loops.

**Step 3: assign quality and safety loops.** Flash temperature is controlled by the heater duty and pressure by the vapour valve. *Heuristics:* cause and effect (the manipulated variable must affect the measurement, ideally with large gain); immediate response (the response should be fast and unambiguous); close adjustment (adjust as close as possible to the measurement, so that dead time and time constants are small). Heater duty changes the feed enthalpy just upstream of the vessel and hence its temperature. The vapour valve changes the vapour inventory and hence pressure almost immediately.

**Step 4: close the inventory loops.** Each liquid level is controlled by its own outflow: the organic layer's level by the organic product valve and the aqueous interface level by the aqueous product valve.

![Complete scheme: feed flow control, heater temperature control, vapour pressure control and two liquid level controls](../figs/PDC-48-three-phase-separator.png)

## Motivation and explanation

**Why this order.** Throughput comes first because it constrains everything else and should not wander. Quality and safety variables come next because they are what the plant is judged on. Inventory comes last because there are usually several workable options, and inventory loops can often be loosely tuned (averaging level control) to smooth flows to downstream units.

**Why each pairing is direct.** Every loop in the final scheme adjusts a flow that acts on its own controlled variable without passing through another loop. That is what makes the loops weakly interacting. Pairings that relied on interaction, for example controlling pressure with a liquid outflow, would work only through a chain of effects (outflow changes level, level changes vapour space, vapour space changes pressure) and would be slow and fragile.

**Limits of heuristics.** The rules are qualitative. They identify a sensible scheme but do not prove that it is the best one. For a final design, the regulator and servo responses of each candidate should be checked, quantitatively where models exist, for example with gain matrices and relative gains.

## Link to other topics

The same heater and separator appeared as the illustration of loop interaction. The flash-drum notes apply the same procedure to choose among alternative pairings in a simpler vessel.

## Conclusion

Five valves give two inventory loops and three strategic loops. Choosing the throughput valve first, then direct and fast quality loops, then inventory loops yields a scheme in which every valve acts directly on its own variable.
<!-- note-content:end -->

[Previous](<PDC-47 - Control degrees of freedom and the vaporiser.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<../20 - Flash drum control/PDC-49 - Control of an adiabatic flash drum.md>)
