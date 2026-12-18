#!/usr/bin/env python3
"""Directed-integer certificate for the first nontrivial beta zero pair."""
from fractions import Fraction
from math import factorial, gcd, isqrt, prod

S = 10**30
ZERO = (0, 0)
ONE = (S, S)


def rounded(lo, hi, d=1):
    return lo // d, -((-hi) // d)


def rat(n, d=1):
    return rounded(n*S, n*S, d)


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def neg(a):
    return -a[1], -a[0]


def mul(a, b):
    values = (a[0]*b[0], a[0]*b[1], a[1]*b[0], a[1]*b[1])
    return rounded(min(values), max(values), S)


def times(a, n):
    assert n >= 0
    return a[0]*n, a[1]*n


def div(a, n):
    assert n > 0
    return rounded(*a, n)


def square(a):
    assert a[0] >= 0
    return rounded(a[0]**2, a[1]**2, S)


def sym(x):
    return -x, x


def reciprocal_nonnegative(a):
    assert a[0] > 0
    return S*S//a[1], -((-S*S)//a[0])


def atan_rational(k, n=24):
    partial = sum((Fraction((-1)**i, (2*i+1)*k**(2*i+1)) for i in range(n)), Fraction())
    nxt = partial + Fraction((-1)**n, (2*n+1)*k**(2*n+1))
    a, b = sorted((partial, nxt))
    return rat(a.numerator, a.denominator)[0], rat(b.numerator, b.denominator)[1]


PI = add(times(atan_rational(5), 16), neg(times(atan_rational(239), 4)))
QUARTER_PI = div(PI, 4)
EXP_TAIL = rat(2, 8**13*factorial(13))[1]
SINC_COS_TAIL = rat(13**64, factorial(64))[1]
SINHC_TAIL = rat(2, factorial(17))[1]
EXP_CLIP = rat(1, 10**12)[1]


def exp_pos_point(a):
    assert 0 <= a <= 32*S
    z = div((a, a), 256)
    t = p = ONE
    for k in range(1, 13):
        t = div(mul(t, z), k)
        p = add(p, t)
    p = add(p, (0, EXP_TAIL))
    for _ in range(8):
        p = square(p)
    return p


def exp_point(a):
    if a >= 0:
        return exp_pos_point(a)
    if a <= -30*S:
        return 0, EXP_CLIP
    return reciprocal_nonnegative(exp_pos_point(-a))


def exp_iv(a):
    return exp_point(a[0])[0], exp_point(a[1])[1]


def cos_and_sinc(y, want_cos, want_sinc):
    """Fixed-point polynomial at midpoint, then Lipschitz enlargement."""
    assert 0 <= y[0] <= y[1] <= 13*S
    c = (y[0]+y[1])//2
    r = max(c-y[0], y[1]-c)
    z = square((c, c))
    t = ONE
    a = ONE if want_cos else None
    b = ONE if want_sinc else None
    for k in range(1, 32):
        t = neg(div(mul(t, z), (2*k-1)*(2*k)))
        if want_cos:
            a = add(a, t)
        if want_sinc:
            b = add(b, div(t, 2*k+1))
    if want_cos:
        a = add(a, sym(r+SINC_COS_TAIL))
    if want_sinc:
        b = add(b, sym((r+1)//2+SINC_COS_TAIL))
    return a, b


def sinhc_half(x):
    z = square(div(x, 2))
    assert z[1] <= S
    term = p = ONE
    for k in range(1, 8):
        term = div(mul(term, z), (2*k)*(2*k+1))
        p = add(p, term)
    return add(p, (0, SINHC_TAIL))


def w_cell(e2x, e3x_over_2):
    xn = mul(QUARTER_PI, e2x)
    a = exp_iv(neg(xn))
    b = exp_iv(neg(times(xn, 9)))
    c = exp_iv(neg(times(xn, 25)))
    theta = add(a, times(neg(b), 3))
    theta = max(0, theta[0]), theta[1]+5*c[1]
    return mul(theta, e3x_over_2)


def checks(N=8000):
    assert N % 50 == 0
    assert Fraction(8, 3) < sum(Fraction(1, factorial(j)) for j in range(5))
    assert Fraction(8, 3)**4 > 50 and Fraction(3, 8)**30 < Fraction(1, 10**12)
    assert exp_pos_point(S)[1] < 3*S and 3*S < PI[0] < PI[1] < 4*S
    assert rat(61,20)[1] < PI[0] and Fraction(61,10)*Fraction(16,25) < 4
    bound_tail = 81*Fraction(3,8)**37*(Fraction(2,73)+Fraction(1,73**2))
    assert bound_tail < Fraction(1,10**10)
    C_before, C_after, lower = ZERO, ZERO, ZERO
    e2x, e3x_over_2 = ONE, ONE
    e2increment = exp_iv(rat(2, N))
    e3increment = exp_iv(rat(3, 2*N))
    for j in range(2*N):
        x = rat(j,N)[0], rat(j+1,N)[1]
        next_e2x, next_e3x_over_2 = mul(e2x, e2increment), mul(e3x_over_2, e3increment)
        W = w_cell((e2x[0], next_e2x[1]), (e3x_over_2[0], next_e3x_over_2[1]))
        e2x, e3x_over_2 = next_e2x, next_e3x_over_2
        ca, _ = cos_and_sinc(times(x, 6), True, False)
        cb, sc = cos_and_sinc(div(times(x, 61), 10), True, 25*j < 16*N)
        C_before = add(C_before, mul(W, ca))
        C_after = add(C_after, mul(W, cb))
        wx2 = mul(W, square(x))
        if 2*j < N:
            correction = mul(wx2, sc)
        else:
            side = (min(0, sc[0]), min(0, sc[1])) if 25*j < 16*N else rat(-1,4)
            correction = mul(mul(wx2, sinhc_half(x)), side)
        lower = add(lower, correction)
    C_before, C_after, lower = (div(v, N) for v in (C_before, C_after, lower))
    cutoff_tail = rat(1, 10**10)[1]
    C_before, C_after = (add(v, sym(cutoff_tail)) for v in (C_before, C_after))
    lower = add(lower, (-cutoff_tail, 0))
    assert lower[0] > rat(1968,10**7)[1]
    assert C_before[0] > rat(1034,10**7)[1]
    assert C_after[1] < rat(-7193,10**7)[0]
    return lower, C_before, C_after


def check_conductor_obstructions():
    ds = (9241, 18481, 46201, 55441)
    M, r = 8*3*5*7*11, 13
    assert all(x % M == 1 for x in ds)
    assert all(x % (j*j) for x in ds for j in range(2, isqrt(x)+1))
    assert all(gcd(a,b) == 1 for i,a in enumerate(ds) for b in ds[:i])
    assert tuple(pow(d,(r-1)//2,r) for d in ds) == (r-1,r-1,1,1)
    assert prod(ds) == 437448436025961361
    # At varying conductor q=4*9241 the explicit Bennett et al. lower bound
    # is strictly greater than 7: use 8 < log(qT/(2*pi*e)), ell < 12,
    # log(1+ell) < 3, and pi < 22/7. No floating log evaluation.
    q, T = 4*ds[0], Fraction(61,10)
    assert Fraction(q)*T/24 > 3**8
    assert Fraction(q)*(T+2)/6 < Fraction(8,3)**12
    assert 13 < Fraction(8,3)**3 and PI[1] < rat(22,7)[0]
    assert q*(T+2)/8 > 3**2  # hence ell>2 >1.567
    lower = T*8*Fraction(7,22) + Fraction(1,4) - Fraction(22737,100000)*12 - 6 + Fraction(1,2)
    assert lower > 7


if __name__ == "__main__":
    check_conductor_obstructions()
    for label, (a,b) in zip(("Im/(sigma*t) lower bound", "F(6i)", "F(6.1i)"), checks()):
        print(f"{label}: bounded from below by {a}/{S} (quadrature upper endpoint {b}/{S})")
