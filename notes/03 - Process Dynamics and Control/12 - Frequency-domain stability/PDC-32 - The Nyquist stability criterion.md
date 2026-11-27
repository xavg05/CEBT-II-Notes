[Previous](<PDC-31 - Gain margin and phase margin.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<../13 - Controller tuning/PDC-33 - Dynamic performance criteria.md>)

<!-- note-content:start -->
# PDC-32: The Nyquist stability criterion

## Overview

Assumed: the Bode stability criterion, complex numbers and poles of a transfer function.

The Bode criterion fails for two kinds of loop: those whose open loop is already unstable, and those whose amplitude ratio or phase does not fall steadily beyond the first $`-180°`$ crossing. The Nyquist criterion has no such restrictions. It counts how many times the open-loop frequency response, drawn as a curve in the complex plane, encircles the critical point, and adds the number of unstable open-loop poles. The result is the number of unstable closed-loop poles. The argument principle behind it is outlined, not proved.

## Intuition

The closed-loop poles are the values of $`s`$ where $`1+KG(s)=0`$, that is, where $`KG(s)=-1`$. Instead of searching the whole right half of the complex $`s`$-plane for such points, trace a boundary around that half-plane and watch what $`KG`$ does along it. Each zero of $`1+KG`$ inside the boundary forces the image curve to wind once around $`-1`$, and each pole inside forces it to wind once the other way. Counting windings therefore counts what lies inside without locating it.

## Derivation

**Step 1: set up the test.** For a loop with open-loop transfer function $`KG(s)`$, where $`K`$ is the controller gain:

1. Count $`P`$, the number of poles of $`G(s)`$ in the right half-plane.
2. Let $`s=i\omega`$ run from $`\omega=-\infty`$ to $`+\infty`$. Plot $`G(i\omega)`$ in the complex plane. For a strictly proper process $`G(\pm i\infty)=0`$, so the curve $`C`$ is closed. (If $`G`$ has a pole on the imaginary axis, such as an integrator, the path must detour round it; that refinement is not needed here.) Values for negative $`\omega`$ are the complex conjugates of those for positive $`\omega`$, so the lower half is the mirror image of the upper.
3. Count $`N`$, the net number of clockwise encirclements of the point $`-1/K`$ by $`C`$.

**Step 2: the criterion.**


**Equation (101)**

```math
Z=N+P,
```


where $`Z`$ is the number of closed-loop poles in the right half-plane. The closed loop is stable only if $`Z=0`$.

*Reason:* encircling $`-1/K`$ by $`G`$ is the same as encircling $`-1`$ by $`KG`$, and the same as encircling the origin by $`1+KG`$. By the argument principle, each zero of $`1+KG`$ inside the contour adds one clockwise encirclement and each pole subtracts one. The poles of $`1+KG`$ are those of $`G`$; its zeros are the closed-loop poles. Counting the change of argument round the contour therefore gives zeros minus poles, $`N=Z-P`$.

## Motivation and explanation

**Relation to the Bode test.** For a stable open loop ($`P=0`$) with steadily falling amplitude and phase, the curve spirals into the origin, crossing the negative real axis first at $`\omega_c`$ where the phase is $`-180°`$. The point $`-1/K`$ is encircled exactly when $`|G(i\omega_c)|>1/K`$, which is the Bode criterion. The Nyquist test simply removes the assumptions that made this shortcut valid.

**When the shortcut fails.** If the open loop is unstable ($`P>0`$), stability requires the curve to encircle $`-1/K`$ anticlockwise $`P`$ times, which a Bode plot cannot show. If the phase crosses $`-180°`$ more than once, increasing the gain can make a loop first unstable and then stable again (a conditionally stable loop); only the encirclement count resolves this. Dead time causes no difficulty: with a delay the characteristic equation is not a polynomial and has infinitely many roots, but the criterion needs only $`G(i\omega)`$ along the imaginary axis, where the delay contributes unit modulus and phase $`-\omega t_d`$.

**Practical scope.** Ordinary self-regulating lag-and-delay process loops satisfy the Bode conditions, which is why the simpler test is used for design. The Nyquist criterion is needed for exothermic reactors that are open-loop unstable, for loops with resonances, and as the rigorous basis for gain and phase margins.

## Link to other topics

The criterion is the general form of the Bode test and of the margins. It explains why the ultimate-gain tests used in tuning are trustworthy for the stable, monotonic processes considered there.

## Conclusion

Encirclements of the critical point by the open-loop frequency response, plus the count of unstable open-loop poles, give the number of unstable closed-loop poles. The Bode criterion is its shortcut for well-behaved loops.
<!-- note-content:end -->

[Previous](<PDC-31 - Gain margin and phase margin.md>) · [Subject index](../README.md) · [Topic overview](README.md) · [Next](<../13 - Controller tuning/PDC-33 - Dynamic performance criteria.md>)
