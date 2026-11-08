# MAP 2302-RVC: Fall 2026 Midterm 2 worked review

[Original problem bank](problem_bank.pdf) | [Method guide](methods.md) | [Verification script](../../tests/verify_midterm2_fall2026.py)

The supplied PDF is titled **Midterm 2: Practice Problems**. All 21 problems
are reproduced and solved below, keeping its A1-F6 labels and required methods.

## Conventions

In A, $t$ is time and $y(t)$ is displacement from equilibrium. Elsewhere $t$
(or $x$ in C) is the independent variable and $y$ is the unknown function.
In F, $s$ is the Laplace variable and $g(t)$ is the time-domain function for
$t\geq0$. The bank specifies no physical units, so none are invented.
All answers are exact; no rounding is required. Constants $C_1,C_2$ are
arbitrary real numbers and are independent in each problem. Only A has initial
conditions; no initial or boundary conditions are supplied in B-F.

## A. Undamped mass-spring equations

Use $my''+ky=0$, with angular frequency $\omega=\sqrt{k/m}$ and
$y=C_1\cos(\omega t)+C_2\sin(\omega t)$. The mathematical domain is
$t\in\mathbb R$ (physical evolution from the initial state uses $t\geq0$).

### A1

**Problem:** $y''+9y=0$, $y(0)=1$, $y'(0)=6$.

1. The characteristic equation is $r^2+9=0$, giving $r=\pm3i$.
2. Thus $y=C_1\cos3t+C_2\sin3t$ and $y'=-3C_1\sin3t+3C_2\cos3t$.
3. At zero, $C_1=1$ and $3C_2=6$, so $C_2=2$.

$$\boxed{y(t)=\cos3t+2\sin3t.}$$

**Check:** $y''=-9\cos3t-18\sin3t=-9y$;
$y(0)=1$ and $y'(0)=6$.

### A2

**Problem:** $y''+16y=0$, $y(0)=0$, $y'(0)=-8$.

1. $r^2+16=0$ gives $r=\pm4i$.
2. $y=C_1\cos4t+C_2\sin4t$, $y'=-4C_1\sin4t+4C_2\cos4t$.
3. $C_1=0$, $4C_2=-8$, hence $C_2=-2$.

$$\boxed{y(t)=-2\sin4t.}$$

**Check:** $y''=32\sin4t=-16y$, $y(0)=0$, $y'(0)=-8$.

### A3

**Problem:** $2y''+8y=0$, $y(0)=3$, $y'(0)=-4$.

1. Divide by 2: $y''+4y=0$, so $\omega=2$ (not $\sqrt8$).
2. $y=C_1\cos2t+C_2\sin2t$ and $y'=-2C_1\sin2t+2C_2\cos2t$.
3. $C_1=3$, $2C_2=-4$, so $C_2=-2$.

$$\boxed{y(t)=3\cos2t-2\sin2t.}$$

**Check:** $y''=-12\cos2t+8\sin2t=-4y$, hence $2y''+8y=0$;
$y(0)=3$ and $y'(0)=-4$.

## B. Undetermined coefficients

For each problem, solve the homogeneous equation, choose a particular trial,
match coefficients, and add $y_h+y_p$. All solutions here hold on $\mathbb R$.

### B1

**Problem:** $y''-3y'+2y=6e^{3t}$.

1. $(r-1)(r-2)=0$ gives $y_h=C_1e^t+C_2e^{2t}$.
2. Since 3 is not a characteristic root, try $y_p=Ae^{3t}$.
3. Substitution gives $(9-9+2)Ae^{3t}=6e^{3t}$, so $A=3$.

$$\boxed{y=C_1e^t+C_2e^{2t}+3e^{3t}.}$$

**Check:** The homogeneous terms contribute zero. For the particular term,
$y_p''-3y_p'+2y_p=(27-27+6)e^{3t}=6e^{3t}$.

### B2

**Problem:** $y''+2y'+5y=10\sin t$.

1. $r^2+2r+5=(r+1)^2+4=0$, so $r=-1\pm2i$ and
   $y_h=e^{-t}(C_1\cos2t+C_2\sin2t)$.
2. Try $y_p=A\cos t+B\sin t$. Then
   $y_p'=-A\sin t+B\cos t$ and $y_p''=-A\cos t-B\sin t$.
3. Equating cosine and sine coefficients gives

$$4A+2B=0,\qquad -2A+4B=10.$$

4. The first equation gives $B=-2A$. Thus $-10A=10$, $A=-1$, $B=2$.

$$\boxed{y=e^{-t}(C_1\cos2t+C_2\sin2t)-\cos t+2\sin t.}$$

**Check:** For $A=-1,B=2$, the cosine coefficient is $-4+4=0$ and
sine coefficient is $2+8=10$. The characteristic roots verify $y_h$.

### B3

**Problem:** $y''-2y'+y=e^t$ (repeated-root resonance).

1. $(r-1)^2=0$ gives $y_h=(C_1+C_2t)e^t$.
2. Both $e^t$ and $te^t$ already belong to $y_h$. Multiply the exponential
   trial by $t^2$: $y_p=At^2e^t$.
3. $y_p'=Ae^t(t^2+2t)$ and $y_p''=Ae^t(t^2+4t+2)$.
4. Hence $y_p''-2y_p'+y_p=2Ae^t=e^t$, so $A=1/2$.

$$\boxed{y=e^t\left(C_1+C_2t+\frac{t^2}{2}\right).}$$

**Check:** For any $v$, $(e^tv)''-2(e^tv)'+e^tv=e^tv''$.
Here $v''=1$, giving exactly $e^t$.

## C. Euler-Cauchy equations

Use $y=x^m$, $y'=mx^{m-1}$, $y''=m(m-1)x^{m-2}$.
The stipulated domain is $x>0$, which makes $\ln x$ well defined.

### C1

**Problem:** $x^2y''+4xy'+2y=0$.

1. Substitution gives $[m(m-1)+4m+2]x^m=0$.
2. $m^2+3m+2=(m+1)(m+2)=0$, so $m=-1,-2$.

$$\boxed{y(x)=C_1x^{-1}+C_2x^{-2},\qquad x>0.}$$

**Check:** $y'=-C_1x^{-2}-2C_2x^{-3}$ and
$y''=2C_1x^{-3}+6C_2x^{-4}$. Substitution yields
$(2-4+2)C_1x^{-1}+(6-8+2)C_2x^{-2}=0$.
The two basis functions have Wronskian $-x^{-4}\ne0$, so they span the solution space.

### C2

**Problem:** $x^2y''-xy'+y=0$.

1. $m(m-1)-m+1=(m-1)^2=0$ has repeated root $m=1$.
2. A repeated Euler root gives the independent pair $x^m,x^m\ln x$.

$$\boxed{y(x)=C_1x+C_2x\ln x,\qquad x>0.}$$

**Check:** $y'=C_1+C_2(\ln x+1)$ and $y''=C_2/x$.
Thus $C_2x-x[C_1+C_2(\ln x+1)]+C_1x+C_2x\ln x=0$.
The Wronskian of $x,x\ln x$ is $x\ne0$.

### C3

**Problem:** $x^2y''+xy'+4y=0$.

1. $m(m-1)+m+4=m^2+4=0$ gives $m=\pm2i$.
2. Since $x^{2i}=e^{2i\ln x}$, take its real and imaginary parts.

$$\boxed{y(x)=C_1\cos(2\ln x)+C_2\sin(2\ln x),\qquad x>0.}$$

**Check:** Write $z=\ln x$, $Y(z)=y(e^z)$. Then $xy'=Y'$ and
$x^2y''=Y''-Y'$, so the equation is $Y''+4Y=0$, which both terms satisfy.
The Wronskian in $x$ is $2/x\ne0$.

## D. Linear independence and Wronskians

Use $W(y_1,y_2)=y_1y_2'-y_1'y_2$. A nonzero Wronskian at any point
implies independence. For these pairs the conclusions hold on every real
interval with nonempty interior. No ODE or initial conditions are given.

### D1

**Problem:** $y_1=e^{2t}$, $y_2=te^{2t}$.

Differentiate: $y_1'=2e^{2t}$, $y_2'=(1+2t)e^{2t}$. Therefore

$$W=e^{2t}(1+2t)e^{2t}-2e^{2t}te^{2t}=e^{4t}>0.$$

$$\boxed{\text{Linearly independent.}}$$

**Direct check:** $a e^{2t}+bte^{2t}=0$ implies $a+bt=0$ throughout
an interval, forcing $a=b=0$.

### D2

**Problem:** $y_1=t^2+2t$, $y_2=t(t+2)$.

Expand $y_2=t^2+2t=y_1$, so the nontrivial constant relation is $y_1-y_2=0$.
Both derivatives equal $2t+2$, and

$$W=(t^2+2t)(2t+2)-(2t+2)(t^2+2t)=0.$$

$$\boxed{\text{Linearly dependent, since the functions are identical.}}$$

**Check:** The direct relation proves dependence, including at $t=0,-2$;
no division by a potentially zero function is needed. For arbitrary smooth
functions, $W\equiv0$ alone is not a universal dependence test.

### D3

**Problem:** $y_1=\sin t$, $y_2=\cos t$.

The derivatives are $\cos t$ and $-\sin t$, respectively. Thus

$$W=\sin t(-\sin t)-\cos t\cos t=-1.$$

$$\boxed{\text{Linearly independent.}}$$

**Check:** If $a\sin t+b\cos t=0$ identically, differentiate too.
The resulting two equations have determinant $-1$, so $a=b=0$.

## E. Variation of parameters

For the normalized equation $y''+py'+qy=f$, take a homogeneous basis
$y_1,y_2$ and set $y_p=u_1y_1+u_2y_2$, where

$$u_1'=-\frac{y_2f}{W},\qquad u_2'=\frac{y_1f}{W}.$$

Integration constants can be set to zero here because their contributions
are already included in $C_1y_1+C_2y_2$. The following derivations use the
requested variation of parameters, including E2.

### E1

**Problem:** $y''+y=\sec t$, $-\pi/2<t<\pi/2$.

1. Choose $y_1=\cos t$, $y_2=\sin t$, giving $W=1$.
2. $u_1'=-\sin t\sec t=-\tan t$ and $u_2'=\cos t\sec t=1$.
3. Integrate: $u_1=\ln(\cos t)$ and $u_2=t$.
   Normally the logarithm is $\ln|\cos t|$; here $\cos t>0$.
4. $y_p=\cos t\ln(\cos t)+t\sin t$.

$$\boxed{y=C_1\cos t+C_2\sin t+\cos t\ln(\cos t)+t\sin t,
\quad -\frac\pi2<t<\frac\pi2.}$$

**Check:** Differentiating the particular solution and cancelling terms,

$$y_p'=-\sin t\ln(\cos t)+t\cos t,$$
$$y_p''=-\cos t\ln(\cos t)+\frac{\sin^2t}{\cos t}+\cos t-t\sin t.$$

Thus $y_p''+y_p=(\sin^2t+\cos^2t)/\cos t=\sec t$.
The endpoints are excluded because the forcing is undefined there.

### E2

**Problem:** $y''-y=e^{2t}$.

1. $r^2-1=0$ gives $y_1=e^t$, $y_2=e^{-t}$ and
   $W=e^t(-e^{-t})-e^te^{-t}=-2$.
2. $u_1'=e^t/2$ and $u_2'=-e^{3t}/2$.
3. Integrate: $u_1=e^t/2$, $u_2=-e^{3t}/6$.
4. $y_p=e^{2t}/2-e^{2t}/6=e^{2t}/3$.

$$\boxed{y=C_1e^t+C_2e^{-t}+\frac13e^{2t},\qquad t\in\mathbb R.}$$

**Check:** $y_p''-y_p=(4/3-1/3)e^{2t}=e^{2t}$;
the two homogeneous exponentials each satisfy $y''-y=0$.

### E3

**Problem:** $y''-2y'+y=e^t/(t+2)^2$, $t>-2$.

1. The repeated root 1 gives $y_1=e^t$, $y_2=te^t$ and $W=e^{2t}$.
2. The parameter equations reduce to

$$u_1'=-\frac{t}{(t+2)^2},\qquad u_2'=\frac1{(t+2)^2}.$$

3. Write $t=(t+2)-2$ and integrate:

$$u_1=\int\left(-\frac1{t+2}+\frac2{(t+2)^2}\right)dt
=-\ln(t+2)-\frac2{t+2},\qquad u_2=-\frac1{t+2}.$$

4. Combine:

$$y_p=e^t\left[-\ln(t+2)-\frac2{t+2}-\frac{t}{t+2}\right]
=-e^t\ln(t+2)-e^t.$$

5. Absorb $-e^t$ into the homogeneous constant $C_1e^t$.

$$\boxed{y=e^t\left[C_1+C_2t-\ln(t+2)\right],\qquad t>-2.}$$

**Independent check:** Let $v=C_1+C_2t-\ln(t+2)$. Then
$v'=C_2-1/(t+2)$, $v''=1/(t+2)^2$, and
$y''-2y'+y=e^tv''=e^t/(t+2)^2$. The logarithm and forcing respect the
specified domain; $t=-2$ is excluded.

## F. Inverse Laplace transforms

Use the unilateral transform, $\mathcal L\{g\}(s)=\int_0^\infty e^{-st}g(t)\,dt$.
Solutions below are for $t\geq0$; no initial conditions are needed.
The repository's [linearity examples](../inverse_laplace_linearity.md) and
[partial-fraction examples](../partial_fractions_inverse_laplace.md) supply
these methods. Each check transforms the answer forward to the supplied $G$.

### F1

**Problem:** $G(s)=4/(s+2)-3/(s+5)$.

Use $\mathcal L^{-1}\{1/(s+a)\}=e^{-at}$ and linearity term by term:

$$\boxed{g(t)=4e^{-2t}-3e^{-5t}.}$$

**Check:** $\mathcal L\{g\}=4/(s+2)-3/(s+5)=G(s)$ for $\Re s>-2$.

### F2

**Problem:** $G(s)=(5s+11)/[(s+1)(s+3)]$.

1. Set $G=A/(s+1)+B/(s+3)$.
2. Clear denominators: $5s+11=A(s+3)+B(s+1)$.
3. Set $s=-1$: $6=2A$, so $A=3$. Set $s=-3$: $-4=-2B$, so $B=2$.
4. Transform $3/(s+1)+2/(s+3)$ term by term.

$$\boxed{g(t)=3e^{-t}+2e^{-3t}.}$$

**Check:** The forward transform recombines to numerator
$3(s+3)+2(s+1)=5s+11$, with the original denominator; $\Re s>-1$.

### F3

**Problem:** $G(s)=(3s+8)/[(s+2)(s+4)]$.

1. Set $G=A/(s+2)+B/(s+4)$, giving $3s+8=A(s+4)+B(s+2)$.
2. At $s=-2$, $2=2A$, so $A=1$. At $s=-4$, $-4=-2B$, so $B=2$.
3. Transform $1/(s+2)+2/(s+4)$.

$$\boxed{g(t)=e^{-2t}+2e^{-4t}.}$$

**Check:** $(s+4)+2(s+2)=3s+8$, so the forward transform equals $G$;
$\Re s>-2$.

### F4

**Problem:** $G(s)=(2s+9)/(s^2+9)$.

1. Recognize $s^2+9=s^2+3^2$.
2. Rewrite $G=2s/(s^2+3^2)+3[3/(s^2+3^2)]$.
3. Use the cosine numerator $s$ and sine numerator $\omega=3$.

$$\boxed{g(t)=2\cos3t+3\sin3t.}$$

**Check:** Its transform is $2s/(s^2+9)+9/(s^2+9)=G(s)$ for
$\Re s>0$. The sine coefficient is 3, not 9.

### F5

**Problem:** $G(s)=1/(s+2)^2$.

Start with $\mathcal L\{t\}=1/s^2$. Multiplication by $e^{-2t}$ shifts
$s$ to $s+2$:

$$\boxed{g(t)=te^{-2t}.}$$

**Check:** With $a=s+2$ and $\Re a>0$, integration by parts gives

$$\int_0^\infty te^{-at}\,dt
=\left[-\frac{te^{-at}}a\right]_0^\infty
+\frac1a\int_0^\infty e^{-at}\,dt=\frac1{a^2}=\frac1{(s+2)^2}.$$

Thus the transform agrees for $\Re s>-2$.

### F6

**Problem:** $G(s)=(s+4)/[(s+4)^2+1]$.

1. Start with $\mathcal L\{\cos t\}=s/(s^2+1)$.
2. Both numerator and denominator use $s+4$, so apply the shift $s\mapsto s+4$.

$$\boxed{g(t)=e^{-4t}\cos t.}$$

**Check:** $\mathcal L\{e^{-4t}\cos t\}=(s+4)/[(s+4)^2+1]=G(s)$
for $\Re s>-4$.

## Verification and sources

Every answer above has an analytic check. The companion SymPy script also
checks all 12 ODE solutions by exact substitution, all six initial conditions,
the nine homogeneous basis pairs in B/C/E, all three D Wronskians, the D2
direct relation, all E parameter equations, and all six forward Laplace transforms.
It verifies formulas encoded explicitly in the script; it does not parse this
Markdown. The source PDF and final formulas were separately compared by hand.

External references were used to cross-check method rules, rather than as an
answer key for this bank:

- Jiri Lebl, [constant-coefficient second-order equations](https://www.jirka.org/diffyqs/html/sec_ccsol.html): characteristic-root solution forms.
- Jiri Lebl, [nonhomogeneous equations](https://www.jirka.org/diffyqs/html/sec_nonhom.html): resonance adjustment and variation of parameters.
- Jiri Lebl, [higher-order linear equations](https://www.jirka.org/diffyqs/html/sec_hol.html): linear independence and fundamental solutions.
- Jiri Lebl, [Laplace transform table](https://www.jirka.org/diffyqs/html/laplacelist_appendix.html): exponential, trigonometric, repeated-pole and shift identities.

The Euler-Cauchy method is derived directly in the [method guide](methods.md),
and each C answer is independently substituted above.
