[Previous](<PDC-34 - Ziegler–Nichols ultimate-gain tuning.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<../14 - Control-loop hardware/PDC-36 - Anatomy of a control loop and process sensors.md>)

<!-- note-content:start -->
# PDC-35: Cohen–Coon tuning from the process reaction curve

## Overview

Assumed: first-order-plus-dead-time responses, step responses of multi-lag processes and Ziegler–Nichols tuning.

The process reaction curve method needs no closed-loop experiment. With the controller disconnected, step the controller output and record the measured response. A tangent drawn at the inflexion point turns the curve into three numbers: gain $`K`$, apparent dead time $`t_d`$ and apparent time constant $`\tau`$. The Cohen–Coon formulas convert these into PID settings. The settings are aggressive. For both examples worked here they are much less robust than the Ziegler–Nichols settings, and for the three-tank mixer the PI settings put the linear loop marginally beyond the stability limit.

## Intuition

A sluggish, S-shaped step response from a chain of lags looks roughly like a delay followed by a single lag. Its steepest point shows how fast the process can move once it gets going, and where that steepest line crosses the starting level shows how long the process seems to do nothing. A controller can then be designed for that simpler first-order-plus-dead-time (FOPDT) picture. How well the result works depends on how good the picture is.

## Derivation

**Step 1: open-loop test.** With the controller disconnected, apply a unit step to the controller output, $`\overline{\text{OP}}=1/s`$. The measured response is that of


```math
G_{PRC}(s)=G_vG_pG_m=\frac{\overline{PV}(s)}{\overline{OP}(s)}.
```


*Reason:* all elements outside the controller lie between the controller output and the measurement, so the test sees valve, process and sensor dynamics together, which is what the controller will face.

![Tangent at the inflexion point defines K, t_d and tau](../figs/PDC-35-reaction-curve-tangent.png)

**Step 2: extract three parameters.** $`K`$ is the final change in the measurement per unit step. Draw the tangent at the inflexion point (the steepest point). Its intercept with the initial level gives $`t_d`$; the further time for the tangent to reach the final value gives $`\tau`$. If the inflexion is at time $`t_i`$ with value $`y_i`$ and slope $`m`$, then $`t_d=t_i-y_i/m`$ and $`\tau=K/m`$. The fitted model is


**Equation (104)**

```math
G_{PRC}(s)\approx\frac{Ke^{-t_ds}}{\tau s+1}.
```


**Step 3: Cohen–Coon settings.**

| Controller | $`K_c`$ | $`\tau_I`$ | $`\tau_D`$ |
|---|---|---|---|
| P | $`\dfrac1K\left(\dfrac13+\dfrac{\tau}{t_d}\right)`$ | | |
| PI | $`\dfrac1K\left(\dfrac1{12}+0.9\dfrac{\tau}{t_d}\right)`$ | $`t_d\dfrac{30\tau+3t_d}{9\tau+20t_d}`$ | |
| PID | $`\dfrac1K\left(\dfrac14+\dfrac{4\tau}{3t_d}\right)`$ | $`t_d\dfrac{32\tau+6t_d}{13\tau+8t_d}`$ | $`t_d\dfrac{4\tau}{11\tau+2t_d}`$ |

*Reason:* the gain scales as $`1/K`$ to make the loop gain dimensionless, and grows with $`\tau/t_d`$ because a process with long lag but short dead time tolerates more gain. The integral and derivative times scale with $`t_d`$, the time scale over which the controller is acting blind.

**Step 4: dead time plus two lags.** For $`G=e^{-3s}/((5s+1)(2s+1))`$ (minutes), the unit-step response after the delay is $`1-(5e^{-t'/5}-2e^{-t'/2})/3`$ with $`t'=t-3`$. Its second derivative vanishes at $`t'=3.05`$, so the inflexion is at $`t=6.05`$ min, where $`y=0.240`$ and the slope is $`0.1086\ \mathrm{min^{-1}}`$. Hence


```math
K=1.00,\qquad t_d=3.84\ \mathrm{min},\qquad\tau=9.21\ \mathrm{min}.
```


Cohen–Coon PI then gives $`K_c=2.24`$ and $`\tau_I=6.92`$ min, against Ziegler–Nichols $`K_c=1.43`$ and $`\tau_I=12.1`$ min. On the true process the Cohen–Coon settings leave a gain margin of only 1.05 and a phase margin of 3°. The Ziegler–Nichols settings leave 1.9 and 55°.

![Unit-step reaction curve for the dead-time-plus-two-lag process](../figs/PDC-35-example-reaction-curve.png)

**Step 5: the three tanks.** Stepping the valve from 50 % to 60 % open raises $`x_3`$ from 4 % to 4.38 %. The gain is therefore $`0.38/10=0.038`$ % per % open, which agrees with the model, equation (72).

![Open-loop response of x_3 to a valve step from 50 % to 60 % open](../figs/PDC-35-three-tank-reaction-curve.png)

For three identical lags, the response is $`y/y_\infty=1-(1+t/\tau_t+t^2/2\tau_t^2)e^{-t/\tau_t}`$ with $`\tau_t=5`$ min. Its second derivative, proportional to $`(2t\tau_t-t^2)e^{-t/\tau_t}`$, vanishes at $`t=2\tau_t=10`$ min, where $`y/y_\infty=1-5e^{-2}=0.323`$ and the slope is $`0.0541\ \mathrm{min^{-1}}`$ per unit of final change. So $`t_d=10-0.323/0.0541=4.03`$ min and $`\tau=1/0.0541=18.5`$ min.

Cohen–Coon PI gives $`K_c=111`$ % open/% and $`\tau_I=9.2`$ min, against Ziegler–Nichols $`K_c=95.7`$ % open/% and $`\tau_I=15.1`$ min. On the exact linear three-tank model the Cohen–Coon settings give a gain margin of 0.97. The dominant closed-loop poles are $`+0.0016\pm0.263i\ \mathrm{min^{-1}}`$, an oscillation that grows very slowly. Ziegler–Nichols leaves a gain margin of 1.5.

## Motivation and explanation

**Why the settings are so aggressive.** Cohen–Coon settings were derived to give quarter-decay responses for a true FOPDT process. Quarter decay already implies light damping and little margin. When the real process is a chain of lags, the tangent fit has the right steady gain but the wrong phase curve. For the three tanks it places the ultimate period at 14.9 min instead of 18.1 min, so the integral time, scaled to $`t_d`$, is short compared with the true loop period: at the true phase crossover the Cohen–Coon integral action adds about 23° of lag, against about 13° for Ziegler–Nichols. For the dead-time-plus-two-lag example the fit also overestimates the ultimate gain (4.4 against 3.1). Applied to their own FOPDT fits, the PI settings would leave gain margins of about 1.5; applied to the real processes, the mismatch reduces them to 1.05 and 0.97. The method is better suited to processes with significant genuine dead time, and its warning applies most strongly when $`t_d`$ is small.

**FOPDT as a model.** The three parameters can also be used as an approximate process model. They match the low-frequency gain and the general delay, and for the three tanks the FOPDT model even predicts an ultimate gain close to the true one (207 against 210.5 % open/%), but its ultimate period (14.9 min against 18.1 min) is wrong, and that is what misleads the integral time. But a tangent fit matches the curve at one point, so its dynamics elsewhere, and especially its phase near the crossover, can be wrong.

**Practical advantages.** The test is run open-loop, so the plant is never brought to the edge of instability. It is still a disturbance to production, and noise makes the tangent hard to draw reliably on real data.

**Many methods, no perfect one.** Hundreds of PI and PID tuning rules have been published, many for self-regulating and some for integrating processes, and each has a weakness. Ziegler–Nichols and Cohen–Coon are best read as quick first estimates, to be checked against margins or by simulation and then refined on the running plant. Model-based design methods need not even produce the PID form.

## Link to other topics

The FOPDT form reappears as the standard model for feedforward design. Margins and closed-loop roots are the tools for checking any tuning rule's output.

## Conclusion

A step test and a tangent give a three-parameter process description and immediate controller settings. Those settings must be checked before use, because the simple model and the quarter-decay aim leave little margin.
<!-- note-content:end -->

[Previous](<PDC-34 - Ziegler–Nichols ultimate-gain tuning.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<../14 - Control-loop hardware/PDC-36 - Anatomy of a control loop and process sensors.md>)
