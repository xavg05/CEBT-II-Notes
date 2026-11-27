[Previous](<../10 - Integral and derivative action/PDC-27 - Controller gain units, proportional band and direct or reverse action.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<PDC-29 - Bode plots of standard elements.md>)

<!-- note-content:start -->
# PDC-28: The frequency response theorem

## Overview

Assumed: complex numbers in polar form, partial fractions and the cover-up rule, and first-order lags.

A stable linear system driven by a sine wave eventually responds with a sine wave of the same frequency. Its amplitude is multiplied by $`|G(i\omega)|`$ and its phase is shifted by $`\arg G(i\omega)`$. The whole frequency response therefore follows from evaluating the transfer function on the imaginary axis. For a process with an integrator, an extra constant offset appears that the theorem alone does not give.

## Intuition

Consider a large well-mixed tank whose inlet temperature cycles between 20 °C and 40 °C. If one cycle lasts much longer than the tank's residence time, the contents keep up and the outlet swings almost the full ±10 °C. If the inlet cycles quickly, each hot spell is diluted by a large volume before it can be replaced by a cold one, and the outlet hardly moves. In between, the outlet both swings less and peaks later than the inlet. The amplitude ratio and the phase lag are these two effects, measured at each frequency.

## Derivation

**Step 1: polar form.** For $`z=x+iy=re^{i\theta}`$, the modulus is $`r=\sqrt{x^2+y^2}`$ and the argument is $`\theta`$, with $`\tan\theta=y/x`$. Moduli multiply and arguments add for products; moduli divide and arguments subtract for quotients. Arguments must be in radians in time-domain formulas, and $`\tan^{-1}(y/x)`$ on a calculator returns a value in $`(-\pi/2,\pi/2)`$, so the quadrant must be checked when $`x<0`$.

**Step 2: state the theorem.** For a stable system (all poles $`p_n`$ with $`\mathrm{Re}\,p_n<0`$), the input $`x(t)=A\sin\omega t`$ gives, after transients have decayed,


**Equation (89)**

```math
y(t)\to A|G(i\omega)|\sin(\omega t+\phi),\qquad \phi=\arg G(i\omega).
```


The ratio $`|G(i\omega)|`$ is called the amplitude ratio (AR); $`\phi`$ is the phase angle, negative for a lag.

**Step 3: prove it with a complex input.** Use $`x(t)=e^{i\omega t}=\cos\omega t+i\sin\omega t`$. Because the system is linear with real coefficients, the real part of the response is the response to $`\cos\omega t`$ and the imaginary part is the response to $`\sin\omega t`$. With distinct poles, $`G(s)=\sum_nc_n/(s-p_n)`$, and $`\mathcal L[e^{i\omega t}]=1/(s-i\omega)`$, so


```math
\bar y=\sum_n\frac{c_n}{s-p_n}\cdot\frac{1}{s-i\omega}.
```


Split each term by the cover-up rule:


```math
\bar y=\sum_n\frac{c_n}{i\omega-p_n}\frac{1}{s-i\omega}+\sum_n\frac{c_n}{p_n-i\omega}\frac{1}{s-p_n}=G(i\omega)\frac1{s-i\omega}+\sum_n\frac{c_n}{p_n-i\omega}\frac1{s-p_n}.
```


*Reason:* the coefficient of $`1/(s-i\omega)`$ is the rest of the expression evaluated at $`s=i\omega`$, which is $`\sum_nc_n/(i\omega-p_n)=G(i\omega)`$. Inverting,


**Equation (90)**

```math
y(t)=G(i\omega)e^{i\omega t}+\sum_n\frac{c_n}{p_n-i\omega}e^{p_nt}.
```


The sum decays because every $`\mathrm{Re}\,p_n<0`$. The surviving term is $`|G(i\omega)|e^{i(\omega t+\phi)}`$, whose imaginary part is equation (89). Repeated poles change the transient terms into $`t^ke^{p_nt}`$, which still decay, so the result stands.

**Step 4: the integrator exception.** If $`G`$ contains a pole at $`s=0`$, its partial fractions include $`c_0/s`$. Cover-up on $`c_0/(s(s-i\omega))`$ gives an extra term $`(c_0/s)(1/(-i\omega))`$, which does not decay:


**Equation (91)**

```math
y(t)\to G(i\omega)e^{i\omega t}+\frac{ic_0}{\omega}.
```


For the pure integrator $`G=1/s`$ driven by $`\sin\omega t`$, the imaginary part of equation (91) is $`-\cos(\omega t)/\omega+1/\omega=(1-\cos\omega t)/\omega`$. The oscillation is the one predicted by $`G(i\omega)`$, but it rides on a constant $`1/\omega`$, because the sine starts at zero phase, its first half-cycle adds net area that the integrator, having no restoring term, never loses. The mean $`1/\omega`$ depends on that starting phase: a cosine input would give none.

**Step 5: worked frequency response.** For $`G(s)=10e^{-2s}/((10s+1)(5s+1))`$ (time in minutes) at $`\omega=0.2\ \mathrm{rad/min}`$:


```math
\mathrm{AR}=\frac{10\,|e^{-2i\omega}|}{\sqrt{100\omega^2+1}\sqrt{25\omega^2+1}}=\frac{10}{\sqrt5\sqrt2}=3.162,
```



```math
\phi=-2\omega-\tan^{-1}(10\omega)-\tan^{-1}(5\omega)=-0.400-1.107-0.785=-2.293\ \mathrm{rad}.
```


*Reason:* $`|e^{-2i\omega}|=1`$, so dead time does not change the amplitude; its argument is $`-2\omega`$. Each lag $`1/(i\omega\tau+1)`$ contributes modulus $`1/\sqrt{\omega^2\tau^2+1}`$ and argument $`-\tan^{-1}(\omega\tau)`$. So a unit sine input gives $`y'\to3.162\sin(0.2t-2.293)=3.162\sin(0.2(t-11.46))`$: the output is 3.16 times larger and peaks 11.5 min after the input.

![Input and settled output for the dead-time-plus-two-lag example at 0.2 rad/min](../figs/PDC-28-sine-response.png)

## Motivation and explanation

**Back to the tank.** For an inert, well-mixed tank $`G=1/(\tau s+1)`$, so the outlet amplitude is $`10/\sqrt{1+\omega^2\tau^2}`$ °C. At $`\omega\tau=0.1`$ (period about 63 residence times) it is 9.95 °C; at $`\omega\tau=1`$ it is 7.07 °C with a 45° lag; at $`\omega\tau=10`$ it is 1.0 °C. The mean outlet temperature remains 30 °C, because $`G(0)=1`$ passes the mean unchanged. This is the frequency-domain statement of why storage smooths fast fluctuations: a tank is a low-pass filter.

**Why it matters for control.** A feedback loop continually passes signals of many frequencies round itself. Whether a disturbance at some frequency is reinforced or suppressed depends on how much each block amplifies and delays it at that frequency. The theorem lets those effects be computed block by block: amplitude ratios multiply and phase angles add, so a series of elements is analysed by simple sums.

**Assumptions.** The theorem needs a linear model and stability. For an unstable system the transient terms grow and swamp the sinusoid. For a system with an integrator the steady oscillation is correct but the mean may shift, as shown above. A nonlinear process driven by a sine wave also generates harmonics at multiples of $`\omega`$, which the theorem cannot predict.

## Link to other topics

Bode plots display $`|G(i\omega)|`$ and $`\arg G(i\omega)`$ against frequency. Stability criteria then use the frequency at which the loop phase reaches $`-180°`$, already seen as the ultimate frequency of the three-tank loop.

## Conclusion

Evaluating $`G`$ at $`s=i\omega`$ gives the settled sinusoidal response of any stable linear process. Amplitude ratio measures attenuation, phase measures delay, and integrators need a separate check of the mean.
<!-- note-content:end -->

[Previous](<../10 - Integral and derivative action/PDC-27 - Controller gain units, proportional band and direct or reverse action.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<PDC-29 - Bode plots of standard elements.md>)
