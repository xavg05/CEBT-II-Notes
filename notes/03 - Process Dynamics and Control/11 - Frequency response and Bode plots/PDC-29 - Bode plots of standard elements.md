[Previous](<PDC-28 - The frequency response theorem.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<../12 - Frequency-domain stability/PDC-30 - The Bode stability criterion and ultimate gain.md>)

<!-- note-content:start -->
# PDC-29: Bode plots of standard elements

## Overview

Assumed: the frequency response theorem.

A Bode plot shows amplitude ratio on a log scale and phase angle on a linear scale, both against frequency on a log scale. Logarithmic axes make the plot of a series combination the sum of the plots of its parts. Each standard element has a recognisable shape: a lag rolls off above its corner frequency, an integrator falls steadily, dead time leaves the amplitude untouched but adds unlimited lag, and an underdamped second-order element shows a resonant peak.

## Intuition

Each element is a filter with a characteristic time scale. Signals much slower than that scale pass through unaltered; signals much faster are attenuated or delayed. Plotting against $`\log\omega`$ puts all time scales on an equal footing, and plotting $`\log\mathrm{AR}`$ turns multiplication into addition, so the loop's behaviour can be read by stacking simple shapes.

## Derivation

**First-order lag** $`G=K_p/(Ts+1)`$. With $`G(i\omega)=K_p/(1+i\omega T)`$,


**Equation (92)**

```math
\mathrm{AR}=\frac{K_p}{\sqrt{\omega^2T^2+1}},\qquad\phi=-\tan^{-1}(\omega T).
```


*Reason:* modulus and argument of a quotient are the quotient of moduli and the difference of arguments. For $`\omega T\ll1`$, $`\mathrm{AR}\to K_p`$ and $`\phi\to0`$. For $`\omega T\gg1`$, $`\mathrm{AR}\approx K_p/(\omega T)`$, a straight line of slope $`-1`$ on log–log axes (a factor of ten per decade), and $`\phi\to-90°`$. The asymptotes meet at the corner frequency $`\omega=1/T`$, where the true amplitude ratio is $`K_p/\sqrt2`$ and $`\phi=-45°`$.

![Bode plot of a first-order lag: normalised amplitude ratio and phase angle against omega T](../figs/PDC-29-first-order-bode.png)

**Integrator** $`G=1/(Ts)`$:


**Equation (93)**

```math
\mathrm{AR}=\frac1{\omega T},\qquad\phi=-\frac\pi2.
```


*Reason:* $`1/(i\omega T)=-i/(\omega T)`$ lies on the negative imaginary axis at every frequency. The amplitude falls by a factor of ten per decade without levelling off, because an integrator has unbounded gain at zero frequency: a constant input accumulates indefinitely.

**Dead time** $`G=e^{-t_ds}`$:


**Equation (94)**

```math
\mathrm{AR}=1,\qquad\phi=-t_d\omega.
```


*Reason:* $`|e^{-it_d\omega}|=1`$ and its argument is $`-t_d\omega`$. A delay changes nothing about the shape of a signal, only its timing; a fixed time delay is a phase lag that grows in proportion to frequency, so on a log-frequency axis it plunges without limit.

![Phase of pure dead time against omega t_d](../figs/PDC-29-dead-time-bode.png)

**Second-order element** $`G=K/(T^2s^2+2\zeta Ts+1)`$. With $`s=i\omega`$ the denominator is $`(1-T^2\omega^2)+i\,2\zeta T\omega`$:


**Equation (95)**

```math
\mathrm{AR}=\frac{K}{\sqrt{(1-T^2\omega^2)^2+(2\zeta T\omega)^2}},\qquad\phi=-\operatorname{atan2}\!\left(2\zeta T\omega,\ 1-T^2\omega^2\right).
```


*Reason:* the phase is the argument of the denominator with its sign reversed. Above $`\omega T=1`$ the real part $`1-T^2\omega^2`$ is negative, so the denominator is in the second quadrant and its argument exceeds $`90°`$. A plain $`\tan^{-1}`$ of the ratio would return the wrong quadrant; the two-argument form keeps $`\phi`$ falling continuously from 0 to $`-180°`$, passing $`-90°`$ at $`\omega T=1`$ for every $`\zeta`$.

![Bode plot of a second-order element for damping coefficients 0.2, 0.7 and 1.0](../figs/PDC-29-second-order-bode.png)

For $`\zeta<1/\sqrt2=0.707`$ the amplitude ratio has a maximum. Minimising the denominator's squared modulus with respect to $`u=T^2\omega^2`$ gives $`u=1-2\zeta^2`$, so the peak is at $`\omega T=\sqrt{1-2\zeta^2}`$ with $`\mathrm{AR}/K=1/(2\zeta\sqrt{1-\zeta^2})`$. For $`\zeta=0.2`$ this is $`\omega T=0.959`$ and $`\mathrm{AR}/K=2.55`$.

**Series elements.** For $`G=G_1G_2\cdots`$,


```math
\log\mathrm{AR}=\sum\log\mathrm{AR}_k,\qquad\phi=\sum\phi_k.
```


*Reason:* moduli multiply and arguments add. On log axes, the curves of the individual elements simply add.

## Motivation and explanation

**Reading the shapes physically.** A lag stores material or energy; at low frequency the store follows the input, at high frequency it averages it away, and the $`-90°`$ limit is the quarter-cycle delay of a capacity that is charging while the input is already reversing. An underdamped second-order element ($`\zeta<1`$) exchanges energy between two different kinds of store, such as the kinetic and potential energy of a manometer liquid. For $`\zeta<0.707`$, forcing near its natural frequency keeps in step with this exchange, so it amplifies rather than attenuates. Overdamped chains of tanks have no such peak. Dead time is pure transport: its amplitude is untouched but its phase is unlimited.

**Why the distinction matters for stability.** A loop becomes unstable only if its total phase can reach $`-180°`$ while its amplitude ratio is still at least one. One lag contributes at most $`-90°`$ and a second-order element at most $`-180°`$, which it approaches only as $`\omega\to\infty`$, where its amplitude ratio has fallen to zero. Neither can become unstable under proportional control alone. Three lags, or any dead time, can reach $`-180°`$ at a finite frequency. Dead time is the most dangerous element because it adds lag without the attenuation that comes with real storage.

**Approximations.** The asymptote rules are exact only far from each corner frequency. The true lag curve lies a factor $`\sqrt2`$ below the corner of the asymptotes, and second-order curves near $`\omega T=1`$ depend strongly on $`\zeta`$, so use equations (92)–(95) when a value near a corner matters.

## Link to other topics

The three-tank open loop is three identical lags in series, which is why it reaches $`-180°`$ where each lag gives $`-60°`$. Dead time from sensors and transport sets the critical frequency in the tuning and cascade examples.

## Conclusion

Bode plots turn a chain of process elements into a sum of standard shapes. Lags and integrators attenuate with bounded phase, dead time delays without attenuating, and underdamped pairs can amplify near resonance.
<!-- note-content:end -->

[Previous](<PDC-28 - The frequency response theorem.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<../12 - Frequency-domain stability/PDC-30 - The Bode stability criterion and ultimate gain.md>)
