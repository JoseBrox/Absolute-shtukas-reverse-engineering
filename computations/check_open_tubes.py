#!/usr/bin/env python3
"""Exact rational-point checks for the open tube formulas (stdlib only).
The analytic and capacity statements are proved in the note, not by sampling.
"""
from fractions import Fraction as Q
from math import gcd, prod


def vp(x,p):
    x=Q(x)
    assert x
    def v(n):
        n=abs(n); k=0
        while n%p==0:
            n//=p; k+=1
        return k
    return v(x.numerator)-v(x.denominator)


def primes(n):
    p=2
    while p*p<=n:
        if n%p==0:
            yield p
            while n%p==0:
                n//=p
        p+=1
    if n>1:
        yield n


def small(T_num,T_den,p):
    # G is an analytic unit for |s|<1 at odd p and |s|<1/16 at 2.
    return bool(T_den) and (not T_num or vp(T_num/T_den,p)>(4 if p==2 else 0))


def D(s,n):
    return prod(1+x*s for x in n)


def samples(p,k,n):
    ans={Q(0),Q(1),Q(-1),Q(1,2),Q(2,3)}
    for i in range(-min(k+1,7),min(k+1,7)+1):
        ans.add(Q(p)**i)
        ans.add(-Q(p)**i)
    for x in n:
        alpha=-Q(1,x)
        ans.add(alpha)
        for j in range(1,min(k+2,8)):
            ans.add(alpha+Q(p)**j)
            ans.add(alpha-Q(p)**j)
    return ans


def check():
    triples=orbit_tests=pair_tests=small2_tests=0
    cases={(a,b) for a in range(1,16) for b in range(1,16) if gcd(a,b)==1}
    # Deep local degenerations at all three boundaries.
    for p in (2,3,5,7):
        for k in (3,6,9):
            v=p**k
            cases.update(((1,v),(v,1),(1,v-1),(v-1,1)))
    for a,b in sorted(cases):
        c=a+b; gam=a*b*c; ns=(a,b,-c)
        triples+=1
        S=[p for p in primes(gam) if p!=2]
        # Full S may make degree huge. Test selected subsets plus M=1.
        Ms={1}
        if S:
            Ms.add(S[0])
        if len(S)>1 and S[0]*S[1]<=35:
            Ms.add(S[0]*S[1])
        for p in primes(gam):
            k=vp(gam,p)
            K=k-(3 if p==2 else 0)
            units=tuple(x for x in ns if x%p)
            assert len(units)==2
            points=samples(p,k,ns)
            if K<=0:
                assert p==2
                for t in points:
                    if t and 3*vp(t,p)<=-K:
                        continue
                    for M in Ms:
                        for d in range(1,M+1):
                            if M%d:
                                continue
                            s=(1+t)**d-1
                            assert small(2*gam*s**3,D(s,ns),p)
                            small2_tests+=1
                    assert small(2*gam*t**3,D(t,ns[:2]),p)
                    small2_tests+=1
                continue
            for M in Ms:
                ds=[d for d in range(1,M+1) if M%d==0]
                N=2*sum(ds); degree=N+M
                for t in points:
                    ss=[(1+t)**d-1 for d in ds]
                    L=prod(D(s,units) for s in ss)
                    in_tube=not t or (bool(L) and vp(L,p)-degree*vp(t,p)<K)
                    if in_tube:
                        assert all(small(2*gam*s**3,D(s,ns),p) for s in ss)
                    orbit_tests+=1
            degree=3 if c%p==0 else 4
            for t in points:
                L=D(t,units)
                in_tube=not t or (bool(L) and vp(L,p)-degree*vp(t,p)<K)
                in_pair=small(2*gam*t**3,D(t,ns),p) and small(2*gam*t**3,D(t,ns[:2]),p)
                assert in_tube==in_pair,(a,b,p,t,k,in_tube,in_pair)
                pair_tests+=1
    print('primitive triples:',triples,'power-orbit tube membership tests:',orbit_tests,
          'bounded-degree exact intersection tests:',pair_tests,'small-2-adic tests:',small2_tests)


def check_arch():
    count=0
    for a in range(1,101):
        for b in range(1,101):
            c=a+b; g=a*b*c; r=Q(1,2*c)
            beta=a*a+a*b+b*b
            # Majorants valid on the complex disc |t|<r.
            assert 2*g*r**3 < 1-beta*r*r-g*r**3
            assert 2*g*r**3 < (1-a*r)*(1-b*r)
            # Balanced-size contribution in the bounded-degree pair.
            assert a*b<=c*c
            count+=1
    print('exact Archimedean majorant tests:',count)


if __name__=='__main__':
    check()
    check_arch()
