[Previous](<../11 - Frequency response and Bode plots/PDC-29 - Bode plots of standard elements.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<PDC-31 - Gain margin and phase margin.md>)

<!-- note-content:start -->
# PDC-30: The Bode stability criterion and ultimate gain

## Overview

Assumed: closed-loop transfer functions, the characteristic equation and Bode plots.

The Bode stability criterion tests a closed loop using only the open-loop frequency response. Find the critical frequency $`\omega_c`$ at which the open-loop phase reaches $`-180°`$. If the open-loop amplitude ratio there exceeds one, the closed loop is unstable. The gain that makes it exactly one is the ultimate gain $`K_u`$, and the oscillation period at that gain is the ultimate period $`P_u=2\pi/\omega_c`$. For the three-tank loop this reproduces $`K_u=210.5`$ % open/% and $`P_u=18.1`$ min without solving a polynomial.

## Intuition

Break the loop just after the measurement and inject a sine wave at the setpoint. Each block delays and scales it. At one frequency the measured signal comes back exactly half a cycle late, which is a sign inversion. The comparator subtracts the measurement, inverting it again, so if the loop were closed the returned signal would add to the original instead of opposing it. If it returns smaller than it left, the reinforcement dies away; if larger, it builds up.

## Derivation

**Step 1: define the open-loop transfer function.** For the general loop,


**Equation (96)**

```math
G_{OL}(s)=G_cG_vG_pG_m.
```


It is the transfer function from setpoint to measured variable with the feedback connection broken, so it can be measured or computed without closing the loop. The closed-loop poles are the roots of $`1+G_{OL}=0`$.

![Opening the loop and driving the setpoint with a sine wave](../figs/PDC-30-broken-loop.png)

**Step 2: find the critical frequency.** With the loop open, a setpoint $`\sin\omega t`$ produces, after transients, a measurement $`\mathrm{AR}\sin(\omega t+\phi)`$. Adjust $`\omega`$ until $`\phi=-\pi`$; call it $`\omega_c`$. Then the measurement is $`\mathrm{AR}\sin(\omega_ct-\pi)=-\mathrm{AR}\sin\omega_ct`$.

**Step 3: close the loop heuristically.** Feeding back $`-\mathrm{AR}\sin\omega_ct`$ through the comparator adds $`+\mathrm{AR}\sin\omega_ct`$ to the error. That passes round the loop again and returns $`+\mathrm{AR}^2\sin\omega_ct`$ to the error, and so on. The error signal suggested by this argument is


```math
[1+\mathrm{AR}+\mathrm{AR}^2+\cdots]\sin\omega_ct.
```


The geometric series converges for $`\mathrm{AR}<1`$ and diverges for $`\mathrm{AR}>1`$. At $`\mathrm{AR}=1`$ a constant-amplitude oscillation at $`\omega_c`$ can sustain itself with no input. This is the stability limit.

**Step 4: state the criterion.**


**Equation (97)**

```math
\text{If }|G_{OL}(i\omega_c)|>1\text{ where }\arg G_{OL}(i\omega_c)=-\pi,\text{ the closed loop is unstable.}
```


The controller gain that makes $`|G_{OL}(i\omega_c)|=1`$ is the ultimate gain $`K_u`$, and $`P_u=2\pi/\omega_c`$.

**Step 5: apply it to the three tanks.** With proportional control and $`G_v=G_m=1`$,


**Equation (98)**

```math
G_{OL}(i\omega)=\frac{0.038K_c}{(5i\omega+1)^3},\qquad\mathrm{AR}=\frac{0.038K_c}{(25\omega^2+1)^{3/2}},\qquad\phi=-3\tan^{-1}(5\omega).
```


*Reason:* three identical lags each contribute modulus $`1/\sqrt{25\omega^2+1}`$ and phase $`-\tan^{-1}(5\omega)`$. The controller gain affects only the amplitude, not the phase, so $`\omega_c`$ is a property of the process alone.

![Open-loop Bode plot of the three-tank process, amplitude ratio per unit controller gain and phase](../figs/PDC-30-three-tank-bode.png)

Setting $`\phi=-\pi`$: $`\tan^{-1}(5\omega_c)=\pi/3`$, so $`5\omega_c=\sqrt3`$ and $`\omega_c=0.3464\ \mathrm{rad/min}`$. Then $`25\omega_c^2+1=4`$ and $`(4)^{3/2}=8`$, so $`\mathrm{AR}/K_c=0.038/8=0.00475`$ at $`\omega_c`$. Requiring $`\mathrm{AR}=1`$ gives $`K_u=8/0.038=210.5`$ % open/%, and $`P_u=18.1`$ min. Read graphically, the phase curve crosses $`-180°`$ between 0.3 and 0.4 rad/min and the amplitude curve there is just below 0.005; the analytical values sharpen these readings.

These are exactly the frequency and gain found by substituting $`s=i\omega`$ into the characteristic equation. The closed-loop roots confirm the picture: at $`K_c=210.5`$ the complex pair is $`\pm0.3464i`$, and at 250 it has crossed into the right half-plane.

## Motivation and explanation

**Why the open loop suffices.** The closed-loop poles satisfy $`G_{OL}(s)=-1`$. On the imaginary axis this requires both $`|G_{OL}|=1`$ and $`\arg G_{OL}=-\pi`$. The criterion therefore finds where the closed-loop poles cross the imaginary axis by examining the open-loop response there, which is simpler to compute and can be measured on a real plant.

**Why the argument is heuristic.** The geometric series treats the circulating signal as a sequence of passes, but the passes overlap in time; the rigorous version is the Nyquist criterion. The simple test holds when the open loop is itself stable and when the amplitude ratio and phase both fall steadily with frequency beyond the first $`-180°`$ crossing. That is true for the lag-and-delay processes treated in these notes; it fails for open-loop unstable processes and for loops whose phase crosses $`-180°`$ more than once.

**Which loops can go unstable.** A first-order process never reaches $`-180°`$, and a second-order one does only as $`\omega\to\infty`$, so in theory both are stable for any proportional gain. In practice, valves, sensors and transport add lag and delay, so every real loop has a finite ultimate gain, often at a high frequency.

**Use of the ultimate parameters.** $`K_u`$ and $`P_u`$ summarise how much gain the loop can take and how fast it naturally oscillates. Tuning rules convert them into controller settings, and stability margins express how far a design stays from them.

## Link to other topics

Gain and phase margins measure distance from this boundary. Ziegler–Nichols tuning uses $`K_u`$ and $`P_u`$ directly, and the cascade example repeats the analysis for nested loops.

## Conclusion

The closed loop sits at the stability limit when the open-loop response returns a signal with $`-180°`$ phase and unit amplitude. Finding $`\omega_c`$ from the phase and $`K_u`$ from the amplitude is a quick, model-light test of stability.
<!-- note-content:end -->

[Previous](<../11 - Frequency response and Bode plots/PDC-29 - Bode plots of standard elements.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<PDC-31 - Gain margin and phase margin.md>)
