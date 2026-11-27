[Previous](<../20 - Flash drum control/PDC-50 - Control of a non-adiabatic flash.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<PDC-52 - Distillation column control schemes.md>)

<!-- note-content:start -->
# PDC-51: Control of absorbers and heat exchangers

## Overview

Assumed: control degrees of freedom, the close-adjustment heuristic and heat-exchanger design equations.

A countercurrent absorber or stripper has three strategic controlled variables besides its inventories: column pressure, one flow and one composition. The composition loop works best when the manipulated stream enters at the same end of the column where the measured stream leaves. A steam-heated exchanger can be controlled by the steam valve, by the process flow or by a bypass. The steam valve is the usual choice. The process-flow scheme has a low gain because two effects oppose each other. The bypass is fast and suits oversized exchangers.

## Intuition

A composition change is only useful to the controller if it can see the result soon. A manipulated stream that acts near the measurement point gives a quick, clear response; one that must travel through every tray first gives a slow, smeared response. For an exchanger, the question is which knob changes the heat transferred most directly: the steam side sets the driving temperature, while changing the process flow changes both the duty needed and the heat-transfer coefficient.

## Derivation

![Absorber control schemes labelled good, poor and bad](../figs/PDC-51-absorber-schemes.png)

**Step 1: absorber loops.** In each scheme the liquid feed flow or gas feed flow is on flow control, the gas outlet valve holds pressure, and the liquid outlet valve holds the bottom level. They differ in the composition loop.

- *Good:* an analyser on the liquid outlet adjusts the gas inlet flow. Gas enters at the bottom where the liquid leaves, so a change in gas rate alters the bottom-tray liquid within a short time.
- *Poor:* an analyser on the gas outlet adjusts the gas inlet flow. The gas reaches the analyser quickly, so a small part of the response appears soon. But the gas leaves the top close to equilibrium with the entering liquid, so its composition changes fully only after the liquid on every tray has changed composition. The response is therefore slow, with a small gain.
- *Bad:* an analyser on the liquid outlet adjusts the liquid inlet flow, with the gas flow fixed. A change in liquid feed must flow down through the liquid holdup of every tray before it reaches the outlet. The resulting lag and apparent dead time are long, so the loop must be detuned heavily.

**Step 2: steam-valve control (scheme 1).** The temperature controller moves the steam inlet valve. Opening it raises the shell pressure and hence the condensing temperature $`T_{sat}`$. The duty $`UA\,\Delta T_{lm}`$ rises at once with the larger temperature difference. This scheme is common and works well.

![Exchanger scheme 1: temperature control by the steam valve](../figs/PDC-51-exchanger-scheme-1.png)

**Step 3: process-flow control (scheme 2).** If the shell side cannot be manipulated, for example when steam is supplied at fixed pressure for other users, the process flow is throttled instead. For a condensing-steam exchanger the outlet temperature is


**Equation (140)**

```math
T=T_{sat}-(T_{sat}-T_{in})\exp\!\left(-\frac{UA}{\dot mc_p}\right).
```


*Reason:* with constant shell temperature the process stream approaches $`T_{sat}`$ exponentially in the number of transfer units $`UA/(\dot mc_p)`$. Increasing $`\dot m`$ lowers this number, so $`T`$ falls. But the tube-side coefficient rises roughly as $`\dot m^{0.8}`$ in turbulent flow, which raises $`U`$ and partly cancels the first effect. For illustration, take $`T_{sat}=150\ °\mathrm C`$, $`T_{in}=20\ °\mathrm C`$ and $`UA/(\dot mc_p)=1.5`$ at the operating point (outlet 121 °C). With constant $`U`$, $`dT/d\ln\dot m=-43.5\ \mathrm K`$. If the tube-side film controls $`U`$ (condensing steam has a much higher coefficient) and it scales as $`\dot m^{0.8}`$, the number of transfer units varies only as $`\dot m^{-0.2}`$, and the sensitivity falls to $`-8.7\ \mathrm K`$. The first effect still dominates, but the process gain is about five times smaller.

![Exchanger scheme 2: temperature control by the process-fluid valve](../figs/PDC-51-exchanger-scheme-2.png)

**Step 4: bypass control (scheme 3).** A valve diverts part of the process fluid around the exchanger; the outlet is the mixture of heated and bypassed fluid. If $`T`$ is too high, more fluid bypasses. The mixing point responds almost instantly, without the exchanger's thermal lag.

![Exchanger scheme 3: temperature control by a bypass valve](../figs/PDC-51-exchanger-bypass.png)

## Motivation and explanation

**Why the absorber pairing matters.** All three absorber schemes have the right number of loops and are steady-state feasible. They differ only in dynamics: the distance and holdup between the manipulated stream's entry and the measurement. This is the close-adjustment heuristic again. Measuring near where the manipulated stream acts gives shorter dead time and smaller time constants, so the loop can be tuned faster.

**Exchanger choice.** The steam valve acts on the driving force directly. The process-flow scheme also changes the throughput delivered to downstream units, and its gain is reduced by the opposing film-coefficient effect. The bypass is fastest and particularly effective when the exchanger is oversized: then the heated stream leaves almost at $`T_{sat}`$ whatever its flow, so the outlet temperature is set almost entirely by the mixing proportions. No energy is wasted: the exchanger simply transfers heat to a smaller flow. The price is the extra area needed for the heated stream to approach $`T_{sat}`$, so the scheme is attractive mainly where that area already exists.

**Assumptions.** Equation (140) assumes a constant-temperature shell side and constant properties. The numbers in Step 3 are illustrative, chosen to show the opposing effects, not taken from a specific exchanger.

## Link to other topics

Bypass and steam-valve control are both feedback loops whose speed depends on the thermal lag analysed for heated tanks. Distillation control combines these exchanger loops with the column's own inventories and compositions.

## Conclusion

Composition loops should manipulate a stream that acts close to the measurement, and exchanger loops should act on the driving force or on a fast bypass. The process-flow scheme works but has a small gain.
<!-- note-content:end -->

[Previous](<../20 - Flash drum control/PDC-50 - Control of a non-adiabatic flash.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<PDC-52 - Distillation column control schemes.md>)
