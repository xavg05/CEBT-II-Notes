[Previous](<../19 - Control degrees of freedom/PDC-48 - Designing control for a three-phase separator.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<PDC-50 - Control of a non-adiabatic flash.md>)

<!-- note-content:start -->
# PDC-49: Control of an adiabatic flash drum

## Overview

Assumed: control degrees of freedom, vapour–liquid equilibrium and the three-phase separator procedure.

An adiabatic flash drum has three control degrees of freedom, whatever the number of components. One holds the liquid inventory, so two strategic loops remain. Pressure must be one of them, because it fixes the split and protects the vessel. The other sets the production rate through feed, vapour or liquid flow. For each choice, pressure should be controlled by a valve that changes the vapour inventory directly. Pairings that try to control pressure with the liquid outflow work only through interaction and should be rejected.

## Intuition

Pressure in a flash drum is set by the vapour space: vapour arriving from flashing feed and vapour leaving through the overhead valve. Anything that changes either one moves the pressure quickly. The liquid outflow hardly touches the vapour space; withdrawing more liquid just lowers the level, and the vaporisation it causes is tiny. So the vapour valve, or the feed that supplies the vapour, is a natural pressure handle; the liquid valve is not.

## Derivation

**Step 1: binary model.** A drum of volume $`V`$ holds liquid volume $`V_L`$ and vapour volume $`V_G=V-V_L`$. Molar flows of feed, liquid and vapour are $`F`$, $`L`$, $`G`$, with mole fractions $`z`$, $`x`$, $`y`$ of component C, molar densities $`\tilde\rho_L`$, $`\tilde\rho_G`$, molar internal energies $`\tilde U_L`$, $`\tilde U_G`$ and molar enthalpies $`\tilde H`$. At equilibrium the binary two-phase system has two thermodynamic degrees of freedom, so with $`T`$ and $`x`$ specified, $`y`$ and $`p`$ follow.


**Equation (137)**

```math
\frac{d}{dt}\left(\tilde\rho_LV_L+\tilde\rho_GV_G\right)=F-L-G,
```



**Equation (138)**

```math
\frac{d}{dt}\left(x\tilde\rho_LV_L+y\tilde\rho_GV_G\right)=zF-xL-yG,
```



**Equation (139)**

```math
\frac{d}{dt}\left(\tilde U_L\tilde\rho_LV_L+\tilde U_G\tilde\rho_GV_G\right)=F\tilde H_F-L\tilde H_L-G\tilde H_G.
```


**Step 2: count.** The variables are $`F`$, $`G`$, $`L`$, $`z`$, $`x`$, $`V`$, $`V_L`$, $`T`$ and $`\tilde H_F`$: nine. There are three equations. Fixing $`V`$ (equipment), $`\tilde H_F`$ and $`z`$ (upstream) removes three more, leaving $`9-3-3=3`$ control degrees of freedom. With three components there are three thermodynamic degrees of freedom but also one more component balance, so the count is still three.

**Step 3: assign.** One degree of freedom holds the liquid level. Of the remaining two, pressure is chosen for the separation and for safety, and the other sets the production rate. That gives three strategies: feed rate and pressure, vapour rate and pressure, or liquid rate and pressure. Each has two variants depending on which valve controls pressure. In the figures, shaded valves are the inventory (level) valves.

![Feed rate and pressure: (a) pressure on vapour valve, (b) pressure on liquid valve](../figs/PDC-49-feed-and-pressure.png)

**Feed rate and pressure.** In (a) the vapour valve controls pressure: to lower $`p`$, open the vapour valve. The level changes as a result and the liquid valve corrects it. In (b) the liquid valve controls pressure, but removing liquid has little effect on temperature or pressure, so pressure would be controlled only through interaction. Choose (a).

![Vapour rate and pressure: (a) pressure on feed valve, (b) pressure on liquid valve](../figs/PDC-49-vapour-and-pressure.png)

**Vapour rate and pressure.** In (a) the feed valve controls pressure: to lower $`p`$, reduce $`F`$. The hot feed flashes as it enters, so less feed means less vapour generated and a lower temperature and pressure; the liquid valve holds level. Variant (b) has the same flaw as before. Choose (a).

![Liquid rate and pressure: (a) pressure on vapour valve, (b) pressure on feed valve with level on vapour](../figs/PDC-49-liquid-and-pressure.png)

**Liquid rate and pressure.** In (a) the vapour valve controls pressure and the feed valve holds level. To lower $`p`$, open $`G`$; the lower pressure flashes some liquid, so the level drops, the level controller raises $`F`$, and the extra flashing feed raises $`p`$ again. The scheme works, with some interaction. In (b) the feed valve controls pressure and the vapour valve holds level. To lower $`p`$, reduce $`F`$; but the level then falls, the level controller closes $`G`$, and pressure rises. The loops oppose each other. The scheme might work with a different strategy, but needs detailed analysis. Choose (a).

## Motivation and explanation

**The common principle.** In every recommended scheme the pressure controller moves a stream that directly adds or removes vapour: the overhead valve, or the feed that flashes into vapour. The rejected schemes use the liquid stream, which acts on pressure only via level and a small amount of vaporisation or condensation. This is the close-adjustment heuristic in physical terms.

**Interaction is not always fatal.** The liquid-rate scheme (a) has interaction through the level loop but remains workable because each controller's own valve still has the dominant effect on its variable. Interaction is harmful when it can reverse or dominate the direct effect, as it may in the liquid-rate scheme (b), whose outcome depends on how the two loops' actions combine and so needs detailed analysis.

**What remains to check.** Each recommended scheme should still be tested against all likely disturbances (feed composition, feed temperature, downstream pressure) and setpoint changes. The best choice can depend on which disturbance matters most.

## Link to other topics

Pressure control by a vapour inventory valve is the same reasoning used for the vaporiser and the three-phase separator. Adding a heater to the feed gives a fourth degree of freedom and more options.

## Conclusion

An adiabatic flash has three control degrees of freedom: level, pressure and one rate. Pressure should be controlled by a valve on the vapour inventory, never by the liquid outflow.
<!-- note-content:end -->

[Previous](<../19 - Control degrees of freedom/PDC-48 - Designing control for a three-phase separator.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<PDC-50 - Control of a non-adiabatic flash.md>)
