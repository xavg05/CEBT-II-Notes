[Previous](<PDC-33 - Dynamic performance criteria.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<PDC-35 - Cohen–Coon tuning from the process reaction curve.md>)

<!-- note-content:start -->
# PDC-34: Ziegler–Nichols ultimate-gain tuning

## Overview

Assumed: ultimate gain and period, gain margin and the roles of P, I and D action.

The Ziegler–Nichols ultimate-sensitivity method turns two measured numbers, the ultimate gain $`K_u`$ and ultimate period $`P_u`$, into first estimates of PID settings. It was devised empirically to give roughly quarter-decay responses. Applied to a dead-time-plus-two-lag process it gives a PI controller with $`K_c=1.43`$ and $`\tau_I=12.1`$ min. For the three-tank mixer it gives $`K_c=95.7`$ % open/% and $`\tau_I=15.1`$ min. Its responses decay, but more slowly than quarter decay.

## Intuition

The ultimate gain measures how much the loop can tolerate, and the ultimate period measures how fast the loop naturally wants to oscillate. Both are needed. The gain should sit a safe fraction below $`K_u`$. The integral and derivative times should be matched to the loop's own time scale $`P_u`$: integral action much slower than $`P_u`$ barely helps, while much faster integral action adds too much lag at the frequencies where stability is decided.

## Derivation

**Step 1: the experimental procedure.**

1. Under proportional-only control, bring the process to a steady state with a low gain.
2. Raise $`K_c`$ until a small setpoint or disturbance change produces sustained oscillation of constant amplitude. That gain is $`K_u`$ and the oscillation frequency is $`\omega_c`$, with

**Equation (103)**

```math
P_u=\frac{2\pi}{\omega_c}.
```

3. Choose settings from the table.

| Controller | $`K_c`$ | $`\tau_I`$ | $`\tau_D`$ |
|---|---|---|---|
| P | $`K_u/2`$ | | |
| PI | $`K_u/2.2`$ | $`P_u/1.2`$ | |
| PID | $`K_u/1.7`$ | $`P_u/2`$ | $`P_u/8`$ |

The same $`K_u`$ and $`P_u`$ can be computed from a model with the Bode criterion instead of an experiment.

**Step 2: the rationale for each row.** For P control, $`K_c=K_u/2`$ is a gain margin of exactly 2. For PI control, integral action adds phase lag, which moves the $`-180°`$ crossing to a lower frequency where the process gain is larger, so the gain must be cut below $`K_u/2`$. For PID control, derivative action adds phase lead at the critical frequency, so more gain and more integral action (a shorter $`\tau_I`$) can be afforded.

**Step 3: worked case with dead time in the measurement.** For $`G_p=1/((5s+1)(2s+1))`$, $`G_v=1`$, $`G_m=e^{-3s}`$ (minutes), the open-loop phase under P control is


```math
\phi=-3\omega-\tan^{-1}(5\omega)-\tan^{-1}(2\omega).
```


Solving $`\phi=-\pi`$ numerically gives $`\omega_c=0.431\ \mathrm{rad/min}`$, so $`P_u=14.6\ \mathrm{min}`$. The process amplitude ratio there is $`1/(\sqrt{25\omega_c^2+1}\sqrt{4\omega_c^2+1})=0.319`$, so $`K_u=1/0.319=3.14`$. Ziegler–Nichols PI settings are $`K_c=3.14/2.2=1.43`$ and $`\tau_I=14.6/1.2=12.1\ \mathrm{min}`$. Applied to the true process, these settings give a gain margin of 1.9 and a phase margin of 55°.

**Step 4: the three tanks.** From $`K_u=210.5`$ % open/% and $`P_u=18.1`$ min, the PI settings are $`K_c=95.7`$ % open/% and $`\tau_I=15.1`$ min.

![Three-tank regulator response to a 1 % step in x_B with Ziegler–Nichols PI settings](../figs/PDC-34-ZN-three-tank.png)

The closed-loop roots with these settings are $`-0.493`$, $`-0.061`$ and $`-0.023\pm0.253i\ \mathrm{min^{-1}}`$. The dominant pair has period 24.8 min and shrinks to 0.56 of its amplitude each cycle. In a linear simulation the first two peaks above 4 % are 0.291 and 0.121 percentage points, a ratio of 0.42, because the other modes contribute to the first peak. Both measures show a response that decays, but less quickly than quarter decay. The loop's gain margin of 1.5 looks adequate, but its phase margin is only 14°, which is why the oscillation lingers.

## Motivation and explanation

**What the method captures and misses.** Two numbers characterise only one point of the frequency response, the phase crossover. Processes with very different shapes elsewhere can share $`K_u`$ and $`P_u`$ and will then receive identical settings. That is enough for a first estimate; it is not a design. The resulting settings are usually aggressive and give noticeable overshoot, so they are normally detuned once the loop is running.

**The cost of the experiment.** The procedure drives the plant to the edge of instability, where a small upset can produce large oscillations, and saturation can hide the true ultimate gain. A plant manager may refuse it. The alternatives are to compute $`K_u`$ and $`P_u`$ from a model, or to use an open-loop test such as the process reaction curve.

**Why the decay differs from the target.** The quarter-decay aim came from experiments on typical loops of the time. Higher-order processes such as three identical tanks, or loops dominated by dead time, behave differently, so the decay ratio actually achieved must be checked rather than assumed.

## Link to other topics

The Cohen–Coon method obtains settings from an open-loop step test instead of a closed-loop oscillation. In cascade control the same rules are applied to the inner and then the outer loop.

## Conclusion

Ziegler–Nichols tuning scales the controller to the loop's ultimate gain and period. It is quick and model-light, but its settings are only a starting point, and the margins they imply must be checked.
<!-- note-content:end -->

[Previous](<PDC-33 - Dynamic performance criteria.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<PDC-35 - Cohen–Coon tuning from the process reaction curve.md>)
