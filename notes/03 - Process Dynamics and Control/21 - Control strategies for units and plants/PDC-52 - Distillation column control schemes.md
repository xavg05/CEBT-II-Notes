[Previous](<PDC-51 - Control of absorbers and heat exchangers.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<PDC-53 - Plantwide control synthesis and general guidelines.md>)

<!-- note-content:start -->
# PDC-52: Distillation column control schemes

## Overview

Assumed: control degrees of freedom, inventory control, ratio and cascade control, and the relative gain array.

A distillation column with condenser, reflux drum and reboiler has five control degrees of freedom: typically pressure, two inventories (reflux drum and column base) and two compositions. Two families of schemes are widely used. In the "energy balance" scheme the levels are held by distillate and bottoms flows, and compositions by reflux and boil-up. In the "material balance" scheme the drum level is held by reflux and top composition by distillate flow. Both have the same steady state; they differ in transient performance. A rule of thumb is to control each level with the larger of the streams available, so the material balance scheme suits columns with high reflux ratio.

## Intuition

A column must satisfy two balances at once. The material balance sets how much product leaves top and bottom; the energy balance sets the internal vapour and liquid flows that do the separating. Product compositions depend mainly on the split ($`D/F`$) and on the internal flows. One can either set the internal flows and let the levels adjust the product flows, or set a product flow directly and let the level adjust the internal flow. Which works better depends on which flows are large and which disturbances are common.

## Derivation

**Step 1: manipulated and controlled variables.** Available manipulated variables: condenser duty, reboiler duty (boil-up), distillate flow $`D`$, bottoms flow $`B`$, reflux $`L`$ (or reflux ratio), and feed flow, though the feed is often set upstream and acts as a disturbance. Candidate controlled variables: pressure, reflux drum inventory, base inventory, distillate composition, distillate flow, bottoms composition, bottoms flow, throughput and cut. A degrees-of-freedom analysis gives five loops, usually three strategic and two inventory.

**Step 2: standard choices.** Pressure is usually controlled by the condenser duty, through coolant flow or another mechanism depending on the condenser design. Compositions are usually inferred from tray temperatures, because analysers are slow and costly.

**Step 3: energy balance scheme.** Reflux drum level is controlled by distillate flow and base level by bottoms flow. Top composition (or tray temperature) is controlled by reflux flow and bottom composition by steam to the reboiler.

![Energy balance scheme: levels on distillate and bottoms, compositions on reflux and steam, pressure on coolant](../figs/PDC-52-energy-balance-scheme.png)

*Reason:* the level loops close the overall material balance automatically, while the composition loops act through the internal flows, set by the energy supplied and removed.

**Step 4: material balance scheme.** Reflux drum level is controlled by reflux flow, and top composition by distillate flow. The bottom end is as before.

![Material balance scheme: drum level on reflux, top composition on distillate flow](../figs/PDC-52-material-balance-scheme.png)

*Reason:* changing $`D`$ directly changes the split. The level controller then passes the change to the reflux and hence to the internal flows.

## Motivation and explanation

**Choosing between them.** Both schemes give the same steady state, so the decision rests on transient behaviour.

- If significant material-balance disturbances are expected, such as changes in feed composition or flow, the energy balance scheme is favoured.
- If the reflux ratio $`R/D`$ is large, the distillate is a small stream. In the energy balance scheme it may then be too small to control the drum level, because a small valve range cannot absorb a large upset in the drum inflow. The material balance scheme, which uses the large reflux stream for level, is favoured. For low $`R/D`$ the energy balance scheme is favoured. The general rule is to use the largest available stream to control a level, so that its valve does not saturate.
- Specifications on the cut can also decide the choice.

A dynamic comparison using first-order-plus-dead-time models and the IAE criterion found that the energy balance scheme performs better for a feed-composition disturbance (regulator), while the material balance scheme performs better for a distillate setpoint change (servo). The best design depends on which disturbances matter.

**Naming varies.** The labels used here follow one industrial convention. Some authors name the configurations by the two flows left for composition control: "LV" for the scheme here called energy balance, "DV" for the material balance scheme. Some of those authors call LV the material balance configuration instead, the reverse of the labels above. The structures, not the names, should be compared.

**Interaction.** Two-point composition control, of both $`x_D`$ and $`x_B`$, is inherently interacting, because reflux and boil-up both affect both ends. The relative gain array for a particular column quantifies this. In the column analysed in the RGA note it favoured reflux–top and steam–bottom with little interaction, but high-purity columns can show relative gains far from one. A widely recommended simplification is to control one tray temperature tightly and set the other end by a ratio or flow.

**Limits.** Real columns also have pressure–composition coupling, hydraulic lags on each tray, and constraints such as flooding or weeping. Whole books are devoted to distillation control. The two schemes are starting points.

## Link to other topics

The level loops are averaging or tight level controllers on integrating inventories. The composition loops often run as cascades onto flow controllers, as in the ratio and cascade notes.

## Conclusion

Distillation control fixes pressure and two levels, then uses two remaining flows for composition. Whether reflux or distillate holds the drum level is decided by stream sizes and expected disturbances, not by steady-state analysis.
<!-- note-content:end -->

[Previous](<PDC-51 - Control of absorbers and heat exchangers.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<PDC-53 - Plantwide control synthesis and general guidelines.md>)
