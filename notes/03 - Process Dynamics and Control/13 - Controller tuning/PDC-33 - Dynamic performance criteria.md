[Previous](<../12 - Frequency-domain stability/PDC-32 - The Nyquist stability criterion.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<PDC-34 - Ziegler–Nichols ultimate-gain tuning.md>)

<!-- note-content:start -->
# PDC-33: Dynamic performance criteria

## Overview

Assumed: second-order step responses, overshoot and decay ratio.

Tuning needs a definition of a good response. Simple criteria read features off a step response: rise time, overshoot, decay ratio and settling time. Integral criteria (ISE, IAE, ITAE) score the whole error history with a single number. The common compromise, a quarter decay ratio, corresponds in a second-order response to damping coefficient 0.215 and 50 % overshoot. That is fast but quite oscillatory, which is why many engineers detune from it.

## Intuition

A fast response and a calm response pull in opposite directions. Pushing the valve hard gets the output to setpoint sooner but carries it past and sets up oscillation; pushing gently avoids overshoot but takes longer. A performance criterion decides how to weigh speed, overshoot and lingering error against one another, and different weightings lead to different "best" controller settings.

## Derivation

![Servo response features: rise time, overshoot A/B, decay ratio C/A, period and a ±5 % settling band](../figs/PDC-33-servo-criteria.png)

**Step 1: features of a servo response.** For a step in setpoint of size $`B`$:

- **Rise time** $`t_{\text{rise}}`$: time to first reach the setpoint.
- **Overshoot** $`A/B`$: the first peak's excursion beyond the new setpoint divided by the step size.
- **Decay ratio** $`C/A`$: the second peak's excursion divided by the first's.
- **Period**: time between successive peaks, labelled T in the figure.
- **Settling time** $`t_{\text{settle}}`$: time after which the output stays within a stated band, for example ±5 % of the step, around its final value.

**Step 2: quarter decay in a second-order response.** For an underdamped second-order closed loop, successive peaks above the final value shrink by $`e^{-2\pi\zeta/\sqrt{1-\zeta^2}}`$ per cycle, and the first overshoot is $`e^{-\pi\zeta/\sqrt{1-\zeta^2}}`$. Hence the decay ratio is the square of the overshoot. Setting the decay ratio to 1/4 gives


```math
\zeta=0.215,\qquad\text{overshoot}=\tfrac12.
```


*Reason:* the envelope of the oscillation decays as $`e^{-\zeta t/\tau}`$, where $`\tau`$ is the second-order time scale of equation (36), not the period T marked in the figure, which is the damped period $`2\pi\tau/\sqrt{1-\zeta^2}`$. The first peak occurs half a damped period after the start and the next peak above the final value one full damped period later, so the decay ratio is the overshoot factor applied twice. A 25 % decay ratio therefore implies a 50 % overshoot.

**Step 3: integral criteria.** With error $`\epsilon(t)=y_{sp}-y(t)`$ after a step,


**Equation (102)**

```math
\mathrm{ISE}=\int_0^\infty\epsilon^2dt,\qquad\mathrm{IAE}=\int_0^\infty|\epsilon|\,dt,\qquad\mathrm{ITAE}=\int_0^\infty t|\epsilon|\,dt.
```


*Reason:* each is a scalar measure of the total error. Squaring weights large errors more than small ones; taking the absolute value weights all errors linearly; multiplying by $`t`$ penalises errors that persist long after the step.

## Motivation and explanation

**What each integral favours.** Minimising ISE concentrates on suppressing the large errors just after the step, typically accepting a fast but oscillatory response. Minimising IAE weights every error in proportion to its size, so it gives more weight than ISE to the small lingering errors. ITAE weights early errors lightly, when some error is unavoidable, and heavily penalises slow tails and long-lasting oscillation, usually producing the best-damped settings of the three. Each criterion gives different controller settings for the same process.

**When criteria fail.** All three integrals diverge if the error never returns to zero, so they cannot rate proportional-only control, which leaves offset. They also respond to measurement noise: a noisy signal accumulates error that no controller can remove, so the measured criterion must be computed on a filtered or model-based response.

**Model dependence.** Optimising an integral criterion requires repeated simulation or plant tests. On a real plant that is costly and disruptive, so empirical rules that need only a few measured quantities are used instead. The single-number criteria remain useful for comparing candidate settings on a model.

**Choosing the target.** A quarter decay ratio settles in a few cycles and recovers quickly from disturbances, but a 50 % overshoot would be unacceptable for many servo tasks, for example where a temperature must not exceed a limit. The target should follow from what the process can tolerate, not from habit.

## Link to other topics

Ziegler–Nichols and Cohen–Coon settings were both devised to approach quarter-decay responses. The decay ratio and overshoot formulas are those of the second-order step response.

## Conclusion

Performance criteria define "good" control, whether as features of a step response or as an integral of error. Quarter decay is a quick-acting compromise that implies substantial overshoot.
<!-- note-content:end -->

[Previous](<../12 - Frequency-domain stability/PDC-32 - The Nyquist stability criterion.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<PDC-34 - Ziegler–Nichols ultimate-gain tuning.md>)
