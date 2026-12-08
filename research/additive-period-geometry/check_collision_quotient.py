#!/usr/bin/env python3
"""Finite exact coefficient tests for the collision Kummer-log formula AP29."""
from fractions import Fraction as F


def vp(a, p):
    if not a:
        return float('inf')
    a = F(a)
    n, d = abs(a.numerator), a.denominator
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    while d % p == 0:
        d //= p
        v -= 1
    return v


def sigma(n, k):
    return sum(d**k for d in range(1, n+1) if n % d == 0)


def weight(l, m, k):
    # g(q,z) product after norm over zeta^m=+/-1.
    a = l % (2*m)
    return (2*a)**k + (2*(2*m-a))**k


def coeff(n, m, k):
    if n % 2 == 0:
        return F(0)
    return sum(-F(2*weight(l,m,k), n//l) for l in range(1,n+1,2)
               if n % l == 0)


def main():
    counts = dict(coefficients=0, smoothing=0, valuation=0, depletion=0)
    for p in (2,3,5,7,11):
        c = 5 if p != 5 else 13
        for level in range(1,5):
            m = p**level
            for k in (2,4,6,8):
                for n in range(1,64,2):
                    # Product expansion and limiting Lambert coefficients.
                    got = coeff(n,m,k)
                    want = -F(2**(k+2)*sigma(n,k+1),n)
                    assert vp(got-want,p) >= level-vp(n,p)
                    counts['coefficients'] += 1
                # The smooth multiplication permutes odd exponents mod 2m.
                for a in range(1,min(2*m,101),2):
                    ap = (c*a) % (2*m)
                    assert ap % 2 == 1
                    assert (pow(c,k,m)*(2*a)**k-(2*ap)**k) % m == 0
                    counts['smoothing'] += 1
        for k in (2,4,6,8):
            def f(n):
                return F(sigma(n,k+1),n) if n>0 and n%2 else F(0)
            for n in range(1,151):
                z=f(n)
                if p!=2:
                    if n%p==0:
                        z-=F(1+p**(k+1),p)*f(n//p)
                    if n%(p*p)==0:
                        z+=p**(k-1)*f(n//(p*p))
                assert z==(f(n) if n%p else 0)
                assert vp(z,p)>=0
                counts['depletion'] += 1
        for depth in (1,2,4,8):
            for k in (2,4,6,8,16):
                t = p**depth
                vals = [F(sigma(n,k+1),n)*t**n for n in range(1,100,2)]
                assert all(vp(z,p)>depth for z in vals[1:])
                assert vp(sum(vals),p)==depth
                counts['valuation'] += 1
    print(counts, 'total', sum(counts.values()))


if __name__ == '__main__':
    main()
