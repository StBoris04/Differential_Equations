# Falling object with linear air resistance

## Problem

An object of mass 6 kg is given an initial downward velocity of 30 m/s and
allowed to fall under gravity. Air resistance exerts the force $-12v$ N,
where $v$ is the downward velocity. The object begins 500 m above the ground.
Using $g=9.81$ m/s$^2$, find the distance $x(t)$ fallen after $t$ seconds and
the time at which the object reaches the ground.

## Classification and conditions

This is a second-order initial-value problem with linear drag. Taking downward
as positive,

\[
6x''=6(9.81)-12x',
\qquad x(0)=0,
\qquad x'(0)=30.
\]

Writing $v=x'$ reduces the problem to the first-order linear equation

\[
v'+2v=9.81,
\qquad v(0)=30.
\]

## Solution

The terminal velocity is

\[
v_T=\frac{mg}{b}=\frac{6(9.81)}{12}=4.905\ \text{m/s}.
\]

Therefore,

\[
v(t)=v_T+(v_0-v_T)e^{-bt/m}
     =4.905+25.095e^{-2t}.
\]

Integrating and applying $x(0)=0$ gives

\[
\boxed{x(t)=4.905t+12.5475\left(1-e^{-2t}\right)\ \text{m}}.
\]

If the system requires coefficients rounded to two decimal places, enter

\[
\boxed{x(t)=4.91t+12.55\left(1-e^{-2t}\right)}.
\]

The object reaches the ground when $x(t)=500$. Using the unrounded equation,

\[
4.905t+12.5475(1-e^{-2t})=500,
\]

which gives

\[
\boxed{t\approx99.38\ \text{s}}.
\]

If a homework system instead solves from the displayed equation whose
coefficients were rounded first, then

\[
4.91t+12.55(1-e^{-2t})=500
\]

gives $t\approx99.28$ s. The difference is caused by premature rounding; the
more accurate result is 99.38 s.

## Verification and expected answers

Differentiating the displacement gives

\[
x'(t)=4.905+25.095e^{-2t},
\qquad
x''(t)=-50.19e^{-2t}.
\]

Hence $6x''=6(9.81)-12x'$, while $x(0)=0$ and $x'(0)=30$.

- Unrounded motion: `4.905*t + 12.5475*(1 - exp(-2*t))`
- Two-decimal motion: `4.91*t + 12.55*(1 - exp(-2*t))`
- Impact time using unrounded coefficients: `99.38` seconds
- Impact time using coefficients rounded first: `99.28` seconds
