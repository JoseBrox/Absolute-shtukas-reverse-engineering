#!/usr/bin/env python3
"""Exact local tests for A4: trace-dual functionals and multiplication maps."""
from fractions import Fraction as Q
from math import gcd, isqrt


def vp(x, p):
    if not x:
        return float('inf')
    x = Q(x)
    def v(n):
        n = abs(n); k = 0
        while n % p == 0:
            n //= p; k += 1
        return k
    return v(x.numerator)-v(x.denominator)


def factors(n):
    p = 2
    while p*p <= n:
        if n % p == 0:
            k = 0
            while n % p == 0:
                k += 1; n //= p
            yield p,k
        p += 1
    if n > 1:
        yield n,1


def trace_model():
    funcs = mults = 0
    # E=Q_p[pi]/(pi^e-p), O_E basis pi^i; trace-dual basis pi^-i/e.
    for p in (2,3,5,7,11):
        for e in range(1,13):
            for k in range(1,13):
                g = [Q((-1)**i*(i+1))*Q(p)**((3*i+2*k)%9-4)
                     if (i+k)%5 else Q(0) for i in range(e)]
                if not any(g):
                    continue
                vE = min(e*vp(x,p)+i for i,x in enumerate(g) if x)
                vals = []
                for j in range(e):
                    # trace of g*pi^-j/e by the monomial trace formula.
                    v = sum((x*Q(p)**((i-j)//e)
                             for i,x in enumerate(g) if (i-j)%e==0),Q(0))
                    assert v == g[j]
                    vals.append(vp(v,p))
                assert min(vals) == vE//e
                funcs += 1
                for kc in range(4):
                    for bad in (0,1):
                        # M=pi^-delta O_E, T_A=pi^(e*kc-bad-delta) O_E.
                        # Matrix of multiplication g in those integral bases:
                        # multiply g*pi^j by pi^(-e*kc+bad).
                        entries = []
                        for j in range(e):
                            col = [Q(0)]*e
                            for i,x in enumerate(g):
                                shift = i+j-e*kc+bad
                                n,r = divmod(shift,e)
                                col[r] += x*Q(p)**n
                            entries.extend(vp(x,p) for x in col)
                        assert min(entries) == (vE-e*kc+bad)//e
                        mults += 1
    print('trace-dual functional checks:',funcs,'multiplication norm checks:',mults)


def support_bound():
    triples = checks = 0
    for a in range(1,36):
        for b in range(1,36):
            if gcd(a,b)!=1:
                continue
            c=a+b; triples+=1
            for ell in (5,7,11,13):
                for p,k in factors(a*b*c):
                    if p==ell:
                        continue
                    e=1 if k%ell==0 else ell
                    assert e*k>=ell
                    checks+=1
    print('primitive triples:',triples,'local Kummer support inequalities:',checks)


def trace_section_family():
    # The proof uses two distinct large primes p<q<2p and a multiplier
    # m q = p mod ell^2, so the two Kummer arguments split locally at ell.
    ps=[p for p in range(2,500) if all(p%d for d in range(2,isqrt(p)+1))]
    count=0
    for ell in (5,7,11,13):
        for p,q in zip(ps,ps[1:]):
            if p<=ell**2 or q>=2*p:
                continue
            m=p*pow(q,-1,ell**2)%(ell**2)
            a=ell**ell*p; b=m*q; c=a+b
            assert gcd(a,b)==1 and (m*q-p)%(ell**2)==0
            assert vp(Q(a,c),p)==1 and vp(Q(b,c),p)==0
            assert vp(Q(a,c),q)==0 and vp(Q(b,c),q)==1
            assert vp(Q(p,c)-1,ell)>=2 and vp(Q(b,c)-1,ell)>=2
            count+=1
    print('trace-one obstruction family checks:',count)


if __name__=='__main__':
    trace_model()
    support_bound()
    trace_section_family()
