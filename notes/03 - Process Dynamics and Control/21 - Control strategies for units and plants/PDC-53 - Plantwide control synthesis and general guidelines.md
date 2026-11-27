[Previous](<PDC-52 - Distillation column control schemes.md>) · [Subject index](../README.md) · [Topic overview](README.md)

<!-- note-content:start -->
# PDC-53: Plantwide control synthesis and general guidelines

## Overview

Assumed: control degrees of freedom, inventory control and the unit-by-unit control schemes.

Designing control for a whole plant is more than adding up unit schemes, because units are linked by recycle and inventory, and their loops can conflict. Published methods follow one of two broad routes: decompose the plant into subsystems and then reconcile their schemes, or design hierarchically from the most important strategic loops down to inventory loops. A short list of guidelines, each with a physical reason, catches most mistakes in either route.

## Intuition

Each unit's scheme assumes its inlet streams are set by someone else. When units are connected, those assumptions collide: two units may both try to set the same flow, or none may control an inventory that sits between them. A plantwide design must make sure every flow has exactly one controller deciding it and every inventory is held by something.

## Derivation

**Method 1: decomposition.** Divide the plant into subsystems, each made of one or more units with a common processing goal. Design control for each subsystem, then recombine them and remove conflicts, such as two loops manipulating the same stream.

**Method 2: hierarchical design.** Start at the most basic strategic level: production rate and the quality and safety variables that the plant exists to deliver. Then add the secondary loops, ending with inventory control. The designer's attention goes first to the loops that matter most.

**General guidelines.**

1. *Set objectives from the design intent.* The control system serves the process purpose, so its objectives come from what the process was designed to do.
2. *Flows do not just happen.* Each flow needs a control valve (or a metering, positive-displacement pump) or a continuity path that determines it.
3. *Cause and effect.* Each manipulated variable must affect the controlled variable it is paired with.
4. *Mass balances must balance.* Most inventories are non-self-regulating (integrating), so a level or pressure controller must keep each within safe limits; otherwise an imbalance accumulates.
5. *Junctions.* Where $`n`$ streams join, only $`n-1`$ can be flow-controlled; the last is fixed by the balance at the junction.
6. *Counting.* The number of strategic loops cannot exceed the control degrees of freedom, and no variable may be controlled twice.
7. *Component balances.* Every component, including contaminants and by-products, needs an exit route, or it accumulates, especially in recycle loops.
8. *Pump suction.* Never put a control valve in a pump's suction line; throttling the suction lowers the inlet pressure and can cause cavitation. Throttle on the discharge side.

## Motivation and explanation

**Why the guidelines matter.** Each guideline is a degree-of-freedom or conservation argument in disguise. Controlling all $`n`$ streams at a junction, or controlling one variable from two loops, over-specifies the system; the controllers then fight, and one is driven to its limit. Leaving an inventory uncontrolled under-specifies it, and the integrator drifts. Forgetting a component exit makes that component's inventory an integrator too, so it slowly builds up even though every level and pressure loop looks healthy.

**Formal methods.** Several systematic procedures exist, based on hierarchical decomposition, on selection rules for manipulated and controlled variables, or on control degrees of freedom. They share the ideas above. Plantwide design is introduced here only qualitatively; a full treatment would include recycle dynamics, snowball effects and economic optimisation of setpoints.

**Limits.** Guidelines prevent structural errors; they do not tune loops or guarantee good dynamic performance. A scheme that passes every guideline still needs checking for interaction and disturbance response, quantitatively where models exist.

## Link to other topics

The flash, separator, absorber, exchanger and column schemes are the building blocks that Method 1 assembles. Degree-of-freedom counting and relative gains provide the quantitative checks.

## Conclusion

Plantwide control assigns each flow and inventory to exactly one loop and orders the design from strategic to inventory loops. Simple conservation-based guidelines catch most structural errors before any tuning begins.
<!-- note-content:end -->

[Previous](<PDC-52 - Distillation column control schemes.md>) · [Subject index](../README.md) · [Topic overview](README.md)
