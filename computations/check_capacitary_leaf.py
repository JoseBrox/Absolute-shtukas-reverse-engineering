#!/usr/bin/env python3
"""Exact polynomial/valuation checks for F0.5c-B; no numerical capacity claims."""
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


def vp(x,p):
    x=Q(x)
    assert x
    return factors(abs(x.numerator)).get(p,0)-factors(x.denominator).get(p,0) if max(abs(x.numerator),x.denominator)<10000 else vlarge(x,p)


def vlarge(x,p):
    def v(n):
        n=abs(n)
        k=0
        while n%p==0:
            n//=p
            k+=1
        return k
    return v(x.numerator)-v(x.denominator)


def poly(roots):
    c=[1]
    for r in roots:
        t=[0]*(len(c)+1)
        for i,k in enumerate(c):
            t[i]-=r*k
            t[i+1]+=k
        c=t
    return c


def check():
    triples=clusters=logchecks=products=0
    primes=[p for p in range(5,50) if all(p%d for d in range(2,isqrt(p)+1))]
    for a in range(1,41):
        for b in range(1,41):
            if gcd(a,b)!=1 or a==b:
                continue
            c=a+b
            roots=(-a,-b,c)
            plus=(a,b,-c)
            D=poly(roots)
            N=poly(plus)
            assert D==[-a*b*c,-(a*a+a*b+b*b),0,1]
            assert [x-y for x,y in zip(N,D)]==[2*a*b*c,0,0,0]
            triples+=1
            for p,k in factors(a*b*c).items():
                if p==2:
                    continue
                assert len({r%p for r in roots})==3
                assert len({r%p for r in plus})==3
                for r in roots:
                    s=next(s for s in plus if s%p==r%p)
                    assert vp(r-s,p)==k
                    assert vp(D[1]+3*r*r,p)==0
                clusters+=1
            # The cube of the computed capacitary norm is |2ABC|_v.
            # Test product formula after three rational rescalings.
            for scale in (Q(1),Q(1,c*c),Q(7,3*c)):
                P=2*a*b*c*scale**3
                product=abs(P)
                for p in set(factors(P.numerator))|set(factors(P.denominator)):
                    product *= Q(p)**(-vp(P,p))
                assert product==1
                products+=1
            # Coefficient of t^(3p) in log(N/D).
            for p in primes:
                if a*b*c%p:
                    n=3*p
                    coeff=Q(2*(c**n-a**n-b**n),n)
                    assert vp(coeff,p)==-1
                    logchecks+=1
    print('primitive triples:',triples,'odd bad-prime clusters:',clusters,
          'scaled product-formula cases:',products,'logarithm coefficient checks:',logchecks)


if __name__=='__main__':
    check()
