# Tests

Add tests here as solver and verification methods are implemented. Each test
should cover a representative equation or an important edge case.

## Midterm 2 review verification

`verify_midterm2_fall2026.py` verifies all 21 answers in the
[worked review](../examples/midterm2_fall2026/README.md) with exact symbolic
residuals, initial values, basis Wronskians, variation-of-parameters equations,
and forward Laplace transforms. It checks explicitly encoded reference
formulas, not a general solver or automatic extraction from Markdown.

Run from the repository root in a Python environment with SymPy installed:

```sh
python3 -m venv /tmp/de-review-checks
/tmp/de-review-checks/bin/python -m pip install sympy==1.14.0
/tmp/de-review-checks/bin/python tests/verify_midterm2_fall2026.py
```

Verified with SymPy 1.14.0: all 21 problem checks passed. Analytic checks and
domain restrictions are also documented alongside each worked solution.

## Quiz-derived regression cases

The following cases come from previously completed quizzes. Treat them as
verified reference cases and expect future tests to use the same models with
different numbers.

### 1. Constant-volume brine tank

**Given:** A tank initially contains 100 L of brine and 0.5 kg of salt. Brine
enters and leaves at 9 L/min. The entering concentration is 0.05 kg/L.

Let $m(t)$ be the mass of salt in kilograms after $t$ minutes. Because the
inflow and outflow rates are equal, the volume remains 100 L. The governing
initial-value problem is

\[
m'(t)=9(0.05)-9\frac{m(t)}{100}
      =0.45-0.09m(t),
\qquad m(0)=0.5.
\]

The verified solution is

\[
m(t)=5-4.5e^{-0.09t}.
\]

When the concentration is 0.03 kg/L, the salt mass is
$100(0.03)=3$ kg. Solving $m(t)=3$ gives

\[
t=\frac{\ln(9/4)}{0.09}\approx9.01\text{ min}.
\]

Expected assertions:

- `m(0) == 0.5`
- `m'(t) == 0.45 - 0.09*m(t)`
- `m(t) == 5 - 4.5*exp(-0.09*t)`
- `m(9.0103...) / 100 == 0.03` within numerical tolerance
- Final time rounded to two decimal places: `9.01`

### 2. Proportional decomposition

**Given:** A substance decreases from 16 lb to 8 lb in 3.3 hours. Find when
only 1 lb remains.

Let $A(t)$ be the amount in pounds. The model and supplied data are

\[
A'(t)=-kA(t),
\qquad A(0)=16,
\qquad A(3.3)=8.
\]

The half-life is 3.3 hours, so

\[
A(t)=16\left(\frac12\right)^{t/3.3}.
\]

Reaching 1 lb requires four half-lives because
$16\to8\to4\to2\to1$. Therefore,

\[
t=4(3.3)=13.2\text{ hr},
\]

which rounds to 13 hours as required by the quiz.

Expected assertions:

- `A(0) == 16`
- `A(3.3) == 8`
- `A(13.2) == 1`
- Exact computed time before rounding: `13.2`
- Final time rounded to the nearest whole number: `13`

## Important related edge cases

Future implementations should also test these variants because changing one
detail changes the model or the admissible answer:

1. **Unequal tank flow rates:** Use the time-dependent volume
   $V(t)=V_0+(r_{in}-r_{out})t$ in the outgoing concentration.
2. **Tank empties:** If $r_{out}>r_{in}$, restrict the solution to times before
   $V(t)=0$.
3. **Target concentration is unreachable:** Check the limiting concentration
   before solving for a target time.
4. **Pure-water inflow:** Set the salt input rate to zero rather than treating
   the incoming flow rate as a salt rate.
5. **Initially pure water:** Use the initial condition $m(0)=0$.
6. **Growth instead of decay:** Preserve the sign of the proportionality
   constant and do not assume every proportional-rate problem is decay.
7. **Target amount exceeds the initial amount during decay:** Report that no
   nonnegative time satisfies the model.
8. **Rounding instructions:** Keep full precision during the calculation and
   round only the final result unless the problem explicitly requires rounded
   coefficients in the displayed model.
9. **Units:** Reject or convert inconsistent units before constructing the
   differential equation.

## Verification standard

For every generated solution, tests should verify the differential equation,
all supplied initial or boundary conditions, the requested target condition,
the physical time domain, units, and the problem's exact rounding instruction.
