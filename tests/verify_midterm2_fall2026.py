"""Exact checks of all 21 worked review answers; requires SymPy.

Run: python tests/verify_midterm2_fall2026.py
These explicitly encoded formulas are regression references, not a Markdown parser.
"""
import sympy as sp


def zero(expr):
    residual = sp.simplify(sp.trigsimp(expr))
    assert residual == 0, f"Nonzero residual: {residual}"


def wronskian(y1, y2, z):
    return sp.simplify(y1 * sp.diff(y2, z) - sp.diff(y1, z) * y2)


def operator(y, z, a, b, c):
    return a * sp.diff(y, z, 2) + b * sp.diff(y, z) + c * y


def main():
    t = sp.symbols('t', real=True)
    x = sp.symbols('x', positive=True)
    s = sp.symbols('s', positive=True)
    c1, c2 = sp.symbols('C1 C2', real=True)
    exp, sin, cos, log = sp.exp, sp.sin, sp.cos, sp.log
    cases = [
        ('A1', cos(3*t)+2*sin(3*t), 1, 0, 9, 1, 6),
        ('A2', -2*sin(4*t), 1, 0, 16, 0, -8),
        ('A3', 3*cos(2*t)-2*sin(2*t), 2, 0, 8, 3, -4),
    ]
    for name, y, a, b, c, y0, v0 in cases:
        zero(operator(y, t, a, b, c))
        zero(y.subs(t, 0)-y0)
        zero(sp.diff(y, t).subs(t, 0)-v0)
        print(f'{name}: ODE and both initial conditions PASS')

    # W targets are nonzero throughout each problem's specified open domain.
    general = [
        ('B1', t, 1, -3, 2, 6*exp(3*t), exp(t), exp(2*t), 3*exp(3*t), exp(3*t)),
        ('B2', t, 1, 2, 5, 10*sin(t), exp(-t)*cos(2*t), exp(-t)*sin(2*t), -cos(t)+2*sin(t), 2*exp(-2*t)),
        ('B3', t, 1, -2, 1, exp(t), exp(t), t*exp(t), t**2*exp(t)/2, exp(2*t)),
        ('C1', x, x**2, 4*x, 2, 0, 1/x, 1/x**2, 0, -1/x**4),
        ('C2', x, x**2, -x, 1, 0, x, x*log(x), 0, x),
        ('C3', x, x**2, x, 4, 0, cos(2*log(x)), sin(2*log(x)), 0, 2/x),
        ('E1', t, 1, 0, 1, 1/cos(t), cos(t), sin(t), cos(t)*log(cos(t))+t*sin(t), 1),
        ('E2', t, 1, 0, -1, exp(2*t), exp(t), exp(-t), exp(2*t)/3, -2),
        ('E3', t, 1, -2, 1, exp(t)/(t+2)**2, exp(t), t*exp(t), -exp(t)*log(t+2), exp(2*t)),
    ]
    for name, z, a, b, c, f, y1, y2, yp, expected_w in general:
        zero(operator(y1, z, a, b, c))
        zero(operator(y2, z, a, b, c))
        zero(operator(c1*y1+c2*y2+yp, z, a, b, c)-f)
        zero(wronskian(y1, y2, z)-expected_w)
        print(f'{name}: general solution and homogeneous basis PASS')

    pairs = [
        ('D1', exp(2*t), t*exp(2*t), exp(4*t)),
        ('D2', t**2+2*t, t*(t+2), 0),
        ('D3', sin(t), cos(t), -1),
    ]
    for name, y1, y2, expected in pairs:
        zero(wronskian(y1, y2, t)-expected)
        if name == 'D2':
            zero(y1-y2)
        print(f'{name}: Wronskian/direct relation PASS')

    params = [
        (cos(t), sin(t), 1/cos(t), log(cos(t)), t),
        (exp(t), exp(-t), exp(2*t), exp(t)/2, -exp(3*t)/6),
        (exp(t), t*exp(t), exp(t)/(t+2)**2, -log(t+2)-2/(t+2), -1/(t+2)),
    ]
    for i, (y1, y2, f, u1, u2) in enumerate(params, 1):
        w = wronskian(y1, y2, t)
        zero(sp.diff(u1,t)+y2*f/w)
        zero(sp.diff(u2,t)-y1*f/w)
        zero(sp.diff(u1,t)*y1+sp.diff(u2,t)*y2)
        zero(sp.diff(u1,t)*sp.diff(y1,t)+sp.diff(u2,t)*sp.diff(y2,t)-f)
        print(f'E{i}: variation-of-parameters equations PASS')

    transforms = [
        (4*exp(-2*t)-3*exp(-5*t), 4/(s+2)-3/(s+5)),
        (3*exp(-t)+2*exp(-3*t), (5*s+11)/((s+1)*(s+3))),
        (exp(-2*t)+2*exp(-4*t), (3*s+8)/((s+2)*(s+4))),
        (2*cos(3*t)+3*sin(3*t), (2*s+9)/(s**2+9)),
        (t*exp(-2*t), 1/(s+2)**2),
        (exp(-4*t)*cos(t), (s+4)/((s+4)**2+1)),
    ]
    for i, (g, expected) in enumerate(transforms, 1):
        zero(sp.laplace_transform(g, t, s, noconds=True)-expected)
        print(f'F{i}: forward Laplace transform PASS')
    print('All 21 problem checks passed (including additional E method checks).')


if __name__ == '__main__':
    main()
