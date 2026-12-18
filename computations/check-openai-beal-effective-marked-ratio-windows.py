"""Exact checks for finitely marked ratio-window selection on E9."""
from fractions import Fraction as F
from math import gcd, lcm


B = 34992
Q = (F(73), F(595))


def add(P, Q, p=None):
    if P is None:
        return Q
    if Q is None:
        return P
    x, y = P
    z, w = Q
    if x == z and (y + w == 0 if p is None else (y + w) % p == 0):
        return None
    n, d = (3*x*x, 2*y) if x == z else (w-y, z-x)
    s = n/d if p is None else n*pow(d % p, -1, p) % p
    a = s*s-x-z
    b = s*(x-a)-y
    return (a,b) if p is None else (a % p,b % p)


def mul(P, m, p=None):
    Q = None
    while m:
        if m & 1:
            Q = add(Q, P, p)
        m //= 2
        if m:
            P = add(P, P, p)
    return Q


def valuation(z, p):
    def iv(n):
        assert n
        v = 0
        while n % p == 0:
            n //= p
            v += 1
        return v
    return iv(z.numerator)-iv(z.denominator)


def depth(P, p):
    if P is None:
        return 10**9
    X,Y = P
    return valuation(-X/Y,p)


def check_seeds():
    assert depth(mul(Q,2),2) == 1
    P = mul(Q,3)
    assert P == (F(587359987541570953,2974800420476361),
                 -F(449124902039929747817071565,162250764312308573520891))
    assert depth(P,3) == 1
    assert depth(mul(Q,4),2) >= 2 and depth(mul(Q,9),3) >= 2
    ps = (5,7,11,13,73,271,919)
    for p in ps:
        frequencies = [0]*p
        for y in range(p):
            frequencies[y*y % p] += 1
        m = 1+sum(frequencies[(x**3-B) % p] for x in range(p))
        Qp = (73 % p,595 % p)
        assert (Qp[1]**2-Qp[0]**3+B) % p == 0
        assert mul(Qp,m,p) is None
    assert depth(mul(Q,6),2) >= 1 and depth(mul(Q,6),3) >= 1
    return len(ps)


def check_ratios():
    # Exact projective hits in one progression retaining the 2,3 marks.
    P = mul(Q,6)
    point = Q
    targets = {0:(25,26), 3:(34,35), 6:(44,45), 9:(57,58), 12:(71,72)}
    for k in range(13):
        if k in targets:
            X,Y = point
            x, y = (Y+324)/(6*X),(Y-324)/(6*X)
            assert x > y > 0 and x**3-y**3 == 9
            lo,hi = (F(j,1000) for j in targets[k])
            assert lo < (y/x)**3 < hi
            assert all(valuation(z,p) == -1 for z in (x,y) for p in (2,3))
            h = lcm(x.denominator,y.denominator)
            m,n = int(h*x),int(h*y)
            assert gcd(m,n,h) == 1 and m**3 == n**3+9*h**3
        if k != 12:
            point = add(point,P)
    return len(targets)


if __name__ == "__main__":
    print(f"exact bad-prime seeds and depth raises; {check_seeds()} good-prime reduction multipliers")
    print(f"{check_ratios()} disjoint exact ratio-window hits retaining 2,3 local marks")
