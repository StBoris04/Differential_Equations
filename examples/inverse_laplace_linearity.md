# Inverse Laplace transforms using linearity

These examples show how to split a rational function into a sum whose terms
match the shifted sine and cosine entries in a Laplace transform table. The
key forms are

$$
\mathcal L^{-1}\!\left\{\frac{s-a}{(s-a)^2+b^2}\right\}
=e^{at}\cos(bt),
\qquad
\mathcal L^{-1}\!\left\{\frac{b}{(s-a)^2+b^2}\right\}
=e^{at}\sin(bt).
$$

By linearity, constants can be factored out and the inverse transform taken
term by term.

## Example 1

Find

$$
\mathcal L^{-1}\!\left\{\frac{3s-48}{5s^2-60s+200}\right\}.
$$

Complete the square and rewrite the numerator using $s-6$:

$$
5s^2-60s+200=5\big((s-6)^2+4\big),
\qquad 3s-48=3(s-6)-30.
$$

Split into two terms and make the sine numerator equal to $b=2$:

$$
\frac{3s-48}{5s^2-60s+200}
=\frac35\frac{s-6}{(s-6)^2+2^2}
-3\frac{2}{(s-6)^2+2^2}.
$$

Apply the two table forms with $a=6$ and $b=2$:

$$
\boxed{\mathcal L^{-1}\!\left\{\frac{3s-48}{5s^2-60s+200}\right\}
=\frac35e^{6t}\cos(2t)-3e^{6t}\sin(2t)}.
$$

## Example 2

Find

$$
\mathcal L^{-1}\!\left\{\frac{3s-168}{7s^2-98s+686}\right\}.
$$

Complete the square and rewrite the numerator using $s-7$:

$$
7s^2-98s+686=7\big((s-7)^2+49\big),
\qquad 3s-168=3(s-7)-147.
$$

Split into two terms, writing the second numerator as a multiple of $b=7$:

$$
\frac{3s-168}{7s^2-98s+686}
=\frac37\frac{s-7}{(s-7)^2+7^2}
-3\frac{7}{(s-7)^2+7^2}.
$$

Apply the table forms with $a=7$ and $b=7$:

$$
\boxed{\mathcal L^{-1}\!\left\{\frac{3s-168}{7s^2-98s+686}\right\}
=\frac37e^{7t}\cos(7t)-3e^{7t}\sin(7t)}.
$$

## Coefficient check

For a term with denominator $(s-a)^2+b^2$, first express its numerator as a
constant multiple of $s-a$ plus a constant multiple of $b$. In particular,
the table's sine form has numerator $b$, so its coefficient must include the
factor needed to convert the constant numerator to that $b$. This prevents
losing a factor when applying the sine transform.
