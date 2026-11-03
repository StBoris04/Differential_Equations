# Partial fractions and inverse Laplace transforms

Partial fractions turn a rational function into terms that match entries in a
Laplace transform table. Use one constant numerator for each linear factor,
include every power of a repeated linear factor, and use a linear numerator
for an irreducible quadratic factor.

For the inverse transforms below, the relevant table entries are

$$
\mathcal L^{-1}\left\{\frac{1}{s}\right\}=1,\qquad
\mathcal L^{-1}\left\{\frac{1}{s-a}\right\}=e^{at},\qquad
\mathcal L^{-1}\left\{\frac{1}{(s-a)^2}\right\}=te^{at}.
$$

Linearity lets us transform each partial fraction separately.

## 1. A linear factor and an irreducible quadratic

Find the partial fraction expansion of

$$
\frac{-s-16}{(s+3)(s^2+4)}.
$$

Start with the appropriate form and clear denominators:

$$
\frac{-s-16}{(s+3)(s^2+4)}
=\frac{A}{s+3}+\frac{Bs+C}{s^2+4},
\qquad
-s-16=A(s^2+4)+(Bs+C)(s+3).
$$

At $s=-3$, $-13=13A$, so $A=-1$. Comparing the $s^2$ and $s$
coefficients gives $A+B=0$ and $3B+C=-1$. Hence $B=1$ and $C=-4$:

$$
\boxed{\frac{-s-16}{(s+3)(s^2+4)}
=-\frac{1}{s+3}+\frac{s-4}{s^2+4}}.
$$

Check by recombining the numerators:
$-(s^2+4)+(s-4)(s+3)=-s-16$.

## 2. Three distinct linear factors

Find $\mathcal L^{-1}\{F\}$ for

$$
F(s)=\frac{7s^2-18s+4}{s(s-2)(s-1)}.
$$

Write one term for each denominator factor and clear denominators:

$$
F(s)=\frac{A}{s}+\frac{B}{s-2}+\frac{C}{s-1},
\qquad
7s^2-18s+4=A(s-2)(s-1)+Bs(s-1)+Cs(s-2).
$$

Substitute each root of the denominator:

$$
\begin{aligned}
s=0:&\quad 4=2A &&\Longrightarrow A=2,\\
s=2:&\quad -4=2B &&\Longrightarrow B=-2,\\
s=1:&\quad -7=-C &&\Longrightarrow C=7.
\end{aligned}
$$

Therefore

$$
F(s)=\frac{2}{s}-\frac{2}{s-2}+\frac{7}{s-1},
\qquad
\boxed{\mathcal L^{-1}\{F\}=2-2e^{2t}+7e^t}.
$$

Check:
$2(s-2)(s-1)-2s(s-1)+7s(s-2)=7s^2-18s+4$.

## 3. A repeated linear factor

Find $\mathcal L^{-1}\{F\}$ for

$$
F(s)=\frac{4s^2+9s+25}{(s+1)^2(s+5)}.
$$

Include terms for both powers of $s+1$:

$$
F(s)=\frac{A}{s+1}+\frac{B}{(s+1)^2}+\frac{C}{s+5},
\qquad
4s^2+9s+25=A(s+1)(s+5)+B(s+5)+C(s+1)^2.
$$

At $s=-1$, $20=4B$, so $B=5$. At $s=-5$, $80=16C$, so $C=5$.
The $s^2$ coefficient gives $A+C=4$, hence $A=-1$. Thus

$$
F(s)=-\frac{1}{s+1}+\frac{5}{(s+1)^2}+\frac{5}{s+5},
\qquad
\boxed{\mathcal L^{-1}\{F\}=-e^{-t}+5te^{-t}+5e^{-5t}}.
$$

The squared denominator corresponds to $te^{-t}$ in the table. Check by
recombining the numerators:
$-(s+1)(s+5)+5(s+5)+5(s+1)^2=4s^2+9s+25$.
