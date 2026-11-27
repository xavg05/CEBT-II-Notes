[Previous](<PDC-30 - The Bode stability criterion and ultimate gain.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<PDC-32 - The Nyquist stability criterion.md>)

<!-- note-content:start -->
# PDC-31: Gain margin and phase margin

## Overview

Assumed: the Bode stability criterion.

A loop exactly at its stability limit is useless; a design needs room for model error and changing conditions. The gain margin says by what factor the loop gain could rise before instability. The phase margin says how much extra phase lag, for example from unmodelled dead time, the loop could tolerate. Common targets are a gain margin above 2 and a phase margin of at least 30°. For a PI-controlled loop with dead time, the computed margins are 2.0 and 51.6°, and the phase margin corresponds to 2.3 min of extra tolerable dead time.

## Intuition

The Bode criterion locates the boundary, the point where the open-loop response is exactly $`-1`$. A margin is the distance from that point, measured in two ways. Moving along the amplitude axis asks: how much more gain until $`|G_{OL}|=1`$ at $`-180°`$? Moving along the phase axis asks: how much more lag until $`-180°`$ is reached at the frequency where $`|G_{OL}|=1`$? A loop with comfortable margins also tends to have well-damped responses, because its closed-loop poles are far from the imaginary axis.

## Derivation

**Step 1: gain margin.**


**Equation (99)**

```math
\mathrm{GM}=\frac{1}{|G_{OL}(i\omega_c)|},\qquad\arg G_{OL}(i\omega_c)=-\pi.
```


*Reason:* multiplying the loop gain by GM would make $`|G_{OL}(i\omega_c)|=1`$. GM = 1 is the stability limit, and GM > 2 means the gain could double before oscillation became sustained.

**Step 2: phase margin.** Let $`\omega_{gc}`$ be the gain-crossover frequency, where $`|G_{OL}(i\omega_{gc})|=1`$. Then


**Equation (100)**

```math
\mathrm{PM}=180°+\phi(\omega_{gc}).
```


*Reason:* at $`\omega_{gc}`$ the loop returns a signal of the same size it sent; instability would need the phase there to reach $`-180°`$. PM is how many degrees are left.

![Gain margin read at the phase crossover and phase margin read at the amplitude crossover](../figs/PDC-31-gain-phase-margins.png)

**Step 3: compute both for a PI loop with dead time.** Sensor, valve and process together give $`G_mG_vG_p=0.1e^{-2s}/((0.3s+1)(0.2s+1))`$, time in minutes, under PI control with $`K_c=3`$ and $`\tau_I=0.8\ \mathrm{min}`$. With $`G_c(i\omega)=K_c(1-i/(\tau_I\omega))`$,


```math
|G_{OL}(i\omega)|=3\sqrt{1+\left(\frac1{0.8\omega}\right)^2}\frac{0.1}{\sqrt{1+(0.3\omega)^2}\sqrt{1+(0.2\omega)^2}},
```



```math
\phi=-\tan^{-1}\frac1{0.8\omega}-\tan^{-1}(0.3\omega)-\tan^{-1}(0.2\omega)-2\omega.
```


*Reason:* the PI factor has modulus $`\sqrt{1+1/(\tau_I\omega)^2}`$ and phase $`-\tan^{-1}(1/(\tau_I\omega))`$; the dead time adds only phase.

Solving $`\phi=-\pi`$ numerically gives $`\omega_c=0.876\ \mathrm{rad/min}`$ with $`|G_{OL}|=0.498`$, so $`\mathrm{GM}=2.0`$. Solving $`|G_{OL}|=1`$ gives $`\omega_{gc}=0.389\ \mathrm{rad/min}`$ with $`\phi=-2.241\ \mathrm{rad}`$, so $`\mathrm{PM}=0.901\ \mathrm{rad}=51.6°`$.

**Step 4: translate the phase margin into dead time.** Additional dead time $`\Delta t_d`$ changes only the phase, by $`-\omega\Delta t_d`$. At $`\omega_{gc}`$ the loop reaches the limit when $`\omega_{gc}\Delta t_d=\mathrm{PM}`$:


```math
\Delta t_{d,\max}=\frac{0.901}{0.389}=2.3\ \mathrm{min}.
```


So the 2 min of dead time already present could more than double, to about 4.3 min, before the loop oscillated without decay.

## Motivation and explanation

**Two different uncertainties.** A gain margin guards against an underestimated process gain: valve characteristics, fouled heat transfer or a changed operating point can raise it. A phase margin guards against unmodelled lag: a slower sensor, transport delay or a lag that was neglected. A design can have a good margin in one sense and a poor one in the other, which is why both are quoted.

**Margins and response shape.** For many process loops a phase margin near 30–60° gives a step response with moderate overshoot. Smaller margins mean closed-loop poles near the imaginary axis, hence lightly damped, ringing responses even though the loop is technically stable. Larger margins give sluggish responses. The margins summarise robustness and damping together.

**Proportional control of the three tanks.** With P control the phase is independent of $`K_c`$, so $`\omega_c`$ is fixed at 0.3464 rad/min and $`\mathrm{GM}=K_u/K_c`$. Choosing $`K_c=K_u/2=105`$ % open/% gives exactly $`\mathrm{GM}=2`$. This is the proportional-only tuning rule in disguise.

**Limitations.** Margins rely on the same monotonic-phase conditions as the Bode criterion. For a loop whose phase crosses $`-180°`$ several times, or one whose open loop is unstable, gain and phase margins can be misleading and the Nyquist plot is needed. Margins also say nothing about nonlinear effects such as valve saturation.

## Link to other topics

Tuning rules such as Ziegler–Nichols choose settings that imply particular margins. The cascade example shows how an inner loop changes the phase of the outer loop and so changes its margins.

## Conclusion

Gain margin measures spare gain at the phase crossover and phase margin measures spare lag at the gain crossover. Together they turn the stability boundary into a design tolerance.
<!-- note-content:end -->

[Previous](<PDC-30 - The Bode stability criterion and ultimate gain.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<PDC-32 - The Nyquist stability criterion.md>)
