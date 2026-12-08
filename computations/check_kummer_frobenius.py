#!/usr/bin/env python3
"""Exact arithmetic checks for the F0.5c-A checkpoint; Python stdlib only."""
from fractions import Fraction as Q
from math import gcd, isqrt


def factors(n):
    out = {}
    d = 2
    while d*d <= n:
        while n % d == 0:
            out[d] = out.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def vp(x, p):
    x = Q(x)
    assert x
    def v(n):
        n = abs(n)
        k = 0
        while n % p == 0:
            k += 1
            n //= p
        return k
    return v(x.numerator) - v(x.denominator)


def frac(x):
    return x - x.__floor__()


def check_contraction():
    count = local = chars = 0
    for a in range(1, 41):
        for b in range(1, 41):
            if gcd(a, b) != 1 or a == b:
                continue
            c = a+b
            fa, fb, fc = map(factors, (a,b,c))
            n, fn = (a, fa) if a > 1 else (b, fb)
            p, q = min(fn), min(fc)
            A, C = n*fn[p]//p, c*fc[q]//q
            g = gcd(A,C)
            d = {p:C//g, q:A//g}
            def L(f):
                return sum((Q(k*d.get(p,0),p) for p,k in f.items()), Q(0))
            la, lb, lc = map(L, (fa,fb,fc))
            W = la-lb
            assert a*la+b*lb == c*lc and W
            assert la-lc == Q(b,c)*W and lb-lc == -Q(a,c)*W
            assert W == Q(W) and (c*(lc-lb) == a*W)
            count += 1
            S = set(fa)|set(fb)|set(fc)
            for ell in (5,7,11):
                for p in S|{ell}:
                    ku = fa.get(p,0)-fc.get(p,0)
                    kv = fb.get(p,0)-fc.get(p,0)
                    k = fa.get(p,0)+fb.get(p,0)+fc.get(p,0)
                    t = Q((ell-3)*fc.get(p,0),ell)
                    nu = vp(W,p)-2*int(p==ell)+Q(ku+kv,ell)-t
                    assert nu >= Q(k,ell)-int(k>0)-2*int(p==ell)
                    # Test both unramified and ramified base valuation conventions.
                    for e in (1, ell-1):
                        vals = []
                        for i in range(ell):
                            for j in range(ell):
                                s = Q(e*(i*ku+j*kv),ell)
                                sp = Q(e*((i+1)*ku+(j+1)*kv),ell)
                                nchar = e*nu+frac(s+e*t)-frac(sp)
                                assert nchar.denominator == 1
                                assert nchar >= -e*(int(k>0)+2*int(p==ell))
                                vals.append(nchar)
                        assert sum(vals) == ell**2*e*nu
                        chars += len(vals)
                    local += 1
    print('primitive triples:', count, 'prime/ell checks:', local, 'character checks:', chars)


def check_power_and_carries():
    count = 0
    for ell in (5,7,11):
        for ku in range(-9,10):
            for kv in range(-9,10):
                for i,j in [(0,0),(1,2),(ell-1,ell-1)]:
                    s = Q(i*ku+j*kv,ell)
                    for m,n in [(2,3),(3,7),(ell,2),(ell+1,ell+2)]:
                        ms = m*s
                        im,jm = m*i%ell,m*j%ell
                        sr = Q(im*ku+jm*kv,ell)
                        assert ms-sr == (m*i//ell)*ku+(m*j//ell)*kv
                        assert ms.__floor__() == sr.__floor__()+(ms-sr)
                        cm = (m*frac(s)).__floor__()
                        cn = (n*frac(ms)).__floor__()
                        assert (m*n*frac(s)).__floor__() == n*cm+cn
                        assert 0 <= cm <= m-1
                        count += 1
    print('power/carry identities:', count)


def check_new_primes():
    count = 0
    for m in (3,5,7,9):
        for p in range(3,250):
            if any(p%d==0 for d in range(2,isqrt(p)+1)) or m%p==0:
                continue
            for r in range(1,p-1):
                if (pow(r,m,p)+1)%p:
                    continue
                n = next(n for n in (r+p,r+2*p) if (1+n**m)%(p*p))
                assert p<=n<3*p and (n*(n+1))%p
                assert vp(1+n**m,p)==1
                count += 1
    print('simple new-ramification examples:', count)


if __name__ == '__main__':
    check_contraction()
    check_power_and_carries()
    check_new_primes()
