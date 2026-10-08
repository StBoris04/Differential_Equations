# Brine tank with equal inflow and outflow

## Problem

A well-stirred tank initially contains 100 L of brine with 0.5 kg of salt. Brine enters at 9 L/min with a salt concentration of 0.05 kg/L, and the mixture leaves at the same rate. Find the salt mass after $t$ minutes and the time when the tank concentration reaches 0.03 kg/L.

## Classification and conditions

This is a first-order linear mixing initial-value problem. Let $m(t)$ be the salt mass in kg, with $t \ge 0$ in minutes. Equal flow rates keep the volume at 100 L, and thorough stirring makes the outgoing concentration $m(t)/100$ kg/L. The initial condition is $m(0)=0.5$ kg.

## Solution

Salt enters at $9(0.05)=0.45$ kg/min and leaves at $9m/100=0.09m$ kg/min. Thus

\[
\frac{dm}{dt}=0.45-0.09m, \qquad m(0)=0.5.
\]

The equilibrium mass is $0.45/0.09=5$ kg. Solving the linear equation gives $m(t)=5+Ce^{-0.09t}$. Applying $m(0)=0.5$ yields $C=-4.5$, so

\[
\boxed{m(t)=5-4.5e^{-0.09t}\ \text{kg}}, \qquad t\ge 0.
\]

For a concentration of 0.03 kg/L, the mass must be $100(0.03)=3$ kg. Therefore

\[
3=5-4.5e^{-0.09t}
\quad\Longrightarrow\quad
e^{-0.09t}=\frac49
\quad\Longrightarrow\quad
\boxed{t=\frac{100}{9}\ln\!\left(\frac94\right)\approx 9.01\ \text{min}}.
\]

## Verification and expected answers

Differentiating the mass formula gives $m'(t)=0.405e^{-0.09t}$, while $0.45-0.09m(t)=0.405e^{-0.09t}$. It also gives $m(0)=0.5$. At $t=(100/9)\ln(9/4)$, $m(t)=3$ kg and $m(t)/100=0.03$ kg/L.

- Mass answer: `5 - 4.5*exp(-0.09*t)` kg.
- Time answer, rounded to two decimal places: `9.01` minutes.
