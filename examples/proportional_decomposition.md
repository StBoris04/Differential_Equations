# Proportional decomposition

## Problem

Substance A decomposes at a rate proportional to the amount present. An initial 16 lb reduces to 8 lb after 3.3 hours. Find when only 1 lb remains, rounding the final time to the nearest whole hour.

## Classification and conditions

This is a first-order separable exponential decay initial-value problem. Let $A(t)$ be the amount in lb after $t \ge 0$ hours. The conditions are $A(0)=16$ and $A(3.3)=8$.

## Solution

With a positive decay constant $k$, the model and its solution are

$$
\frac{dA}{dt}=-kA,
\qquad
A(t)=16e^{-kt}.
$$

The measured amount determines $k$:

$$
8=16e^{-3.3k}
\quad\Longrightarrow\quad
k=\frac{\ln 2}{3.3}\ \text{hr}^{-1}.
$$

Thus $A(t)=16e^{-(\ln 2)t/3.3}=16(1/2)^{t/3.3}$. For 1 lb remaining,

$$
1=16(1/2)^{t/3.3}
\quad\Longrightarrow\quad
(1/2)^{t/3.3}=(1/2)^4
\quad\Longrightarrow\quad
\boxed{t=4(3.3)=13.2\ \text{hr}}.
$$

Rounded to the nearest whole hour, the requested answer is **13 hr**.

## Verification and expected answer

The formula satisfies $A'(t)=-(\ln 2/3.3)A(t)$, $A(0)=16$, $A(3.3)=8$, and $A(13.2)=1$.

- Exact time from the given data: 13.2 hours.
- Entry rounded to the nearest whole hour: 13.
