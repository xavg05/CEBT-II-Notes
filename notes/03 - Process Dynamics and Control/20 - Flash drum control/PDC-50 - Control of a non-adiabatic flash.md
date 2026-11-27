[Previous](<PDC-49 - Control of an adiabatic flash drum.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<../21 - Control strategies for units and plants/PDC-51 - Control of absorbers and heat exchangers.md>)

<!-- note-content:start -->
# PDC-50: Control of a non-adiabatic flash

## Overview

Assumed: the adiabatic flash degrees of freedom and pairing reasoning, and ratio control.

Heating the feed before the flash adds a heat input to the energy balance and so a fourth control degree of freedom. One still holds the level, leaving three strategic loops, and the number of possible pairings grows; one systematic analysis counts 24 candidate schemes. A procedure keeps the choice manageable: install valves, close inventory loops, assign rate and quality specifications, then check each pairing. Three illustrative specifications show how temperature, pressure and ratio controllers can be combined.

## Intuition

With a heater, the vessel's temperature and the fraction vaporised can be set independently of the feed rate, because heat input can change while flow stays fixed. That freedom can be used to hold temperature, a flow ratio, or pressure, depending on what downstream units need. The question is which valve should serve which purpose.

## Derivation

**Step 1: count.** The energy balance gains a source term $`Q_H`$, which can be manipulated through the steam valve. The adiabatic analysis gave three control degrees of freedom; adding $`Q_H`$ gives four, matching four valves (feed, vapour, liquid, steam).

**Step 2: procedure.** 1. Put in all control valves. 2. Assign inventory control (liquid level on the liquid outflow). 3. Assign the specified rates and product-quality variables. 4. Evaluate each controlled–manipulated pairing for directness and interaction.

**Scheme (a): pressure, temperature and vapour rate.** A flow controller sets the vapour rate. Pressure is controlled by the feed valve, temperature by the steam valve, and level by the liquid valve.

![Non-adiabatic flash scheme (a): vapour flow control, pressure on feed, temperature on steam](../figs/PDC-50-scheme-a.png)

*Reasoning:* with vapour withdrawal fixed, more feed brings more flashing material and raises pressure, a direct effect. Steam changes the feed enthalpy just upstream and so the drum temperature. In a mixture, temperature and pressure are not tied by a single vapour-pressure curve, because composition can change, so both can be held.

**Scheme (b): pressure, liquid-to-vapour ratio and feed rate.** The feed is on flow control (throughput). Steam controls pressure: more heat vaporises more feed and raises pressure. A ratio controller measures the liquid flow and sets the vapour flow controller's setpoint to hold the liquid-to-vapour split. Level is on the liquid valve.

![Non-adiabatic flash scheme (b): feed flow control, pressure on steam, liquid-to-vapour ratio control](../figs/PDC-50-scheme-b.png)

**Scheme (c): pressure, feed-to-vapour ratio and temperature.** Pressure is controlled by the vapour valve. A ratio controller measures the vapour flow and sets the feed flow controller's setpoint. Temperature is controlled by steam and level by the liquid valve.

![Non-adiabatic flash scheme (c): pressure on vapour, feed-to-vapour ratio control, temperature on steam](../figs/PDC-50-scheme-c.png)

*Reasoning:* here the loops interact. When the pressure controller opens the vapour valve, the ratio controller sees more vapour and raises the feed, which generates more vapour and pushes the pressure back up. Pressure and ratio control work against each other through this path.

## Motivation and explanation

**Why more freedom means more care.** Each added valve multiplies the possible assignments. Heuristics prune them: rates and inventories are usually obvious, while pressure and temperature need the valve that acts most directly on the vapour inventory and on the energy balance respectively. Ratio controllers are useful for holding a split, but a ratio controller whose measured flow is moved by another loop inherits that loop's actions, which creates interaction.

**What decides between schemes.** Downstream requirements choose the specification: a fixed vapour rate for a compressor, a fixed split for a separation train, a fixed temperature for product quality. The pairing within each specification is then chosen for directness and weak interaction, and checked against the expected disturbances.

**Limitations.** The reasoning is qualitative and assumes good vapour–liquid equilibrium and well-mixed contents. Heater dynamics, which can be slow for steam exchangers with large thermal mass, may make the steam loops slower than the flow loops, which affects how tightly temperature or pressure can be held.

## Link to other topics

Ratio control between product streams is the same structure as blending ratio control. The heater's temperature loop is one of the exchanger schemes treated next.

## Conclusion

A heated flash has four control degrees of freedom, one for level and three for strategy. Several specifications are workable, but loops that move each other's measured flows, as in a ratio–pressure combination, interact and need checking.
<!-- note-content:end -->

[Previous](<PDC-49 - Control of an adiabatic flash drum.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<../21 - Control strategies for units and plants/PDC-51 - Control of absorbers and heat exchangers.md>)
