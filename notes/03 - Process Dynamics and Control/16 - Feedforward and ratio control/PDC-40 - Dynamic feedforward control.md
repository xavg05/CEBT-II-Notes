[Previous](<../15 - Cascade control/PDC-39 - Tuning a cascade with the Nichols chart.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<PDC-41 - Static feedforward combined with feedback.md>)

<!-- note-content:start -->
# PDC-40: Dynamic feedforward control

## Overview

Assumed: transfer functions, first-order-plus-dead-time models and the heated stirred tank.

Feedforward control measures a disturbance and moves the manipulated variable before the disturbance has changed the controlled variable. With a perfect model it can cancel the disturbance entirely, using the compensator $`G_{FF}=-G_d/(G_pG_vG_{md})`$. For first-order-plus-dead-time disturbance and process paths, $`G_{FF}`$ is a gain, a delay and a lead–lag. It cannot be built if the process path is slower to start than the disturbance path. Because models are never perfect and not every disturbance is measured, feedforward is combined with feedback.

## Intuition

In the heated tank, a drop in feed temperature will cool the tank. If the feed temperature is measured, the heater can be turned up by exactly the amount of extra heat the colder feed requires, before the tank temperature changes. Heat in and the cooling effect then arrive together and cancel. Feedback waits to see an error; feedforward predicts one from its cause.

## Derivation

**Step 1: static cancellation in the heated tank.** For constant flow $`q`$, density $`\rho`$, heat capacity $`c_p`$ and residence time $`\tau`$, the tank balance is


```math
\tau\frac{dT}{dt}+T=T_0+\frac{Q}{\rho qc_p}.
```


At the initial steady state $`T_s=T_{0s}+Q_s/(\rho qc_p)`$. After steps $`\Delta T_0`$ and $`\Delta Q`$ the new steady value is $`T_{0s}+\Delta T_0+(Q_s+\Delta Q)/(\rho qc_p)`$, which equals $`T_s`$ if


**Equation (114)**

```math
\Delta Q=-\rho qc_p\Delta T_0.
```


*Reason:* subtracting the steady balance leaves $`\Delta T_0+\Delta Q/(\rho qc_p)=0`$. Here both inputs enter the same lag, so the two responses have identical shape and opposite sign at every instant. The cancellation is then exact dynamically as well as at steady state, for any time-varying $`T_0'`$ as long as $`Q'=-\rho qc_pT_0'`$.

![Responses to a feed-temperature step and an opposing heat step cancel exactly](../figs/PDC-40-feedforward-cancellation.png)

**Step 2: the general compensator.** With $`\bar y=G_pG_v\bar v+G_d\bar x_d`$, choose $`\bar v`$ to cancel the disturbance term: $`\bar v=-G_d\bar x_d/(G_pG_v)`$. The disturbance is known only through a sensor $`G_{md}`$ and a compensator $`G_{FF}`$, so $`\bar v=G_{FF}G_{md}\bar x_d`$, giving


**Equation (115)**

```math
G_{FF}=-\frac{G_d}{G_pG_vG_{md}}.
```


**Step 3: first-order-plus-dead-time paths.** If $`G_d=K_de^{-t_ds}/(\tau_ds+1)`$, $`G_p=K_pe^{-t_ps}/(\tau_ps+1)`$ and $`G_v=G_{md}=1`$,


**Equation (116)**

```math
G_{FF}=K_{FF}e^{-t_{FF}s}\frac{\tau_{ld}s+1}{\tau_{lag}s+1},\qquad K_{FF}=-\frac{K_d}{K_p},\quad t_{FF}=t_d-t_p,\quad\tau_{ld}=\tau_p,\quad\tau_{lag}=\tau_d.
```


*Reason:* dividing the two models subtracts dead times and swaps the process lag into the numerator. The gain sets the steady compensation. The delay waits for the extra time the disturbance takes to arrive. The lead–lag reshapes the correction so that the slower or faster process response matches the disturbance response.

**Step 4: example.** For $`G_d=e^{-5s}/(10s+1)`$ and $`G_p=2e^{-2s}/(20s+1)`$,


```math
G_{FF}=-\frac12e^{-3s}\frac{20s+1}{10s+1}.
```


The disturbance arrives 3 time units later than a valve move would, so the compensator waits 3 units. The process lag (20) is slower than the disturbance lag (10), so the compensator leads: its output just after the 3-unit delay is $`-\tfrac12\times\tfrac{20}{10}=-1`$ per unit disturbance, twice its final value of $`-\tfrac12`$, to push the slow process harder at first.

![Feedforward compensator combined with a feedback loop](../figs/PDC-40-feedforward-feedback.png)

## Motivation and explanation

**Realisability.** If $`t_p>t_d`$, equation (116) asks for a negative delay, a compensator that acts before the disturbance occurs. That is impossible. The remedy is to measure the disturbance further upstream, which lengthens its effective dead time and gives time to react. Otherwise the delay is dropped and some error must be accepted. Similarly, if the process has a right-half-plane zero, the exact inverse would be unstable and must be approximated.

**Why feedback is still needed.** Perfect feedforward requires exact models of the disturbance, process, valve and sensor, and it handles only the disturbances that are measured. Gains drift, unmeasured disturbances occur, and the models are linear approximations. With feedback added, a perfect compensator leaves the feedback controller idle, since the error stays zero. An imperfect one leaves a residual error that feedback removes. Each feedforward design is specific to its process.

**Stability is unaffected.** The feedforward path is outside the loop: it adds a signal to the valve but contains no return path. The closed-loop characteristic equation is still $`1+G_cG_vG_pG_{my}=0`$, so feedforward improves disturbance rejection without changing stability.

## Link to other topics

Static feedforward keeps only the gain $`K_{FF}`$, which is often enough. Ratio control is the simplest practical form of feedforward, and cascade control is the alternative when the disturbance enters the manipulated stream.

## Conclusion

Feedforward inverts the process to cancel a measured disturbance before it acts. Its compensator is a gain, a delay and a lead–lag, it is limited by causality and model error, and it is normally combined with feedback.
<!-- note-content:end -->

[Previous](<../15 - Cascade control/PDC-39 - Tuning a cascade with the Nichols chart.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<PDC-41 - Static feedforward combined with feedback.md>)
