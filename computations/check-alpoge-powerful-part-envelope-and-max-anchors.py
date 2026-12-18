#!/usr/bin/env python3
"""Exact powerful-part envelope factors, Pell controls, and marked max recovery."""

from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, isqrt, prod


def vp(n,p):
    assert n>0
    a=0
    while n%p==0:
        n//=p
        a+=1
    return a


def factor(n):
    out={}
    for p in range(2,isqrt(n)+1):
        if p*p>n:
            break
        if n%p==0:
            out[p]=vp(n,p)
            n//=p**out[p]
    if n>1:
        out[n]=1
    return out


def powerful(n):
    return prod(p**a for p,a in factor(n).items() if a>=2)


def ps(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,isqrt(p)+1))]


def tail(k,p,h):
    q=p**h; s=0
    while q<=k:
        s+=k//q
        q*=p
    return s


def block_checks():
    seen=0
    for k in range(1,13):
        radical=prod(ps(k))
        base=prod(powerful(i) for i in range(1,k+1))
        slack=prod(p**(2*max(0,k//p-1)+tail(k,p,3)) for p in ps(k))
        assert slack*radical**2*base==factorial(k)**2
        assert F(factorial(k+1)**2,slack)==(k+1)**2*radical**2*base
        assert F(factorial(k+1)**2,slack)<=(k+1)**(2*k)
        assert base<=2**(6*k)  # weaker simple integer check; analytic bound is in note
        correction=prod(powerful(i) for i in range(1,k))
        assert correction==prod(p**(2*((k-1)//p**2)+tail(k-1,p,3)) for p in ps(k-1))
        for n in range(1,131):
            fields=[factor(i) for i in range(n+1,n+k+1)]
            S=prod(p**a for f in fields for p,a in f.items() if a>=2)
            ll=prod(p**max(f.get(p,0) for f in fields)
                    for p in set(p for f in fields for p in f) if max(f.get(p,0) for f in fields)>=2)
            assert S%ll==0 and correction%(S//ll)==0
            assert prod(F(n+i,n) for i in range(1,k+1))<=factorial(k+1)
            seen+=1
        if k>=2:
            # At the endpoint (k!)^2, all potentially shared primes have exactly
            # the grade profile of offsets 1,...,k-1; no factorization of huge
            # block members is needed to verify the sharp multiplicative ratio.
            n=factorial(k)**2-1
            for p in ps(k-1):
                vv=[vp(n+i,p) for i in range(1,k+1)]
                m=max(vv)
                assert sum(a for a in vv if a>=2)-(m if m>=2 else 0)==sum(vp(i,p) for i in range(1,k) if vp(i,p)>=2)
    return seen


def adaptive_checks():
    checked=0
    for k in range(1,81):
        a=400*(k+7)**2
        H=k*(1+factorial(k+1))
        assert H.bit_length()<=a+1
        for L in (4*a,4*a+13,5*a-1,5*a,17*a+11,100*a):
            J=L//a-2
            assert J>=2 and F(1,J)<=F(a,L-3*a)
            # This is the real integer argument in the pinned tower; never build the tower.
            source=4*(1+50*(k+7)**2*(2*(J-1)+3))
            assert source==a*J+a//2+4 and source<=L-1
            # The analytic proof bounds the relative log cost by 2^(3-7L/4).
            assert L.bit_length()<=(7*L)//4-3
            assert (2*k*(k+1)).bit_length()<=L
            checked+=1
    return checked


def pell_checks():
    m,s=1,0
    for t in range(1,25):
        m,s=3*m+4*s,2*m+3*s
        assert m*m-2*s*s==1 and s%2==0
        if t<=4:
            assert powerful(m*m)==m*m and powerful(2*s*s)==2*s*s
    # Exact periodicity control to preserve the small primes of offsets 2,3,4.
    M=2**3*3**2
    m,s=1,0
    for order in range(1,M*M+1):
        m,s=(3*m+4*s)%M,(2*m+3*s)%M
        if (m,s)==(1,0):
            break
    else:
        raise AssertionError('norm-one Pell powers did not return')
    return order


def marked_controls():
    checked=0
    for p,d in ((2,4),(3,3)):
        for k in range(1,5):
            for a in product(range(d),repeat=k):
                r=max(a)
                moduli=[p**j for j in a]
                diag={tuple(t%m for m in moduli) for t in range(p**r)}
                orders=[]
                for i,A in enumerate(a):
                    o=next(q for q in range(A+1) if tuple((p**q)%m if j==i else 0 for j,m in enumerate(moduli)) in diag)
                    assert o==min(A,max(a[:i]+a[i+1:],default=0))
                    orders.append(o)
                b=max(orders)
                if r==b:
                    assert tuple(orders)==a
                else:
                    anchor=a.index(r)
                    assert tuple(r if i==anchor else o for i,o in enumerate(orders))==a
                    # Reducing the unique maximal coordinate to the runner-up is
                    # surjective on quotients, with identical quotient size.
                    assert prod(moduli)//p**r==prod(p**o for o in orders)//p**b
                    for i,o in enumerate(orders):
                        if o==b:
                            lift=tuple(r if j==i else t for j,t in enumerate(orders))
                            assert prod(p**l for l in lift)//p**r==prod(p**t for t in orders)//p**b
                for ls in combinations(range(k), min(2,k)):
                    sub=[a[i] for i in ls]
                    assert {tuple(x[i] for i in ls) for x in diag}=={tuple(t%p**s for s in sub) for t in range(p**max(sub))}
                checked+=1
    assert [tuple(vp(x,7) for x in block) for block in ((49,50,51),(48,49,50))]==[(2,0,0),(0,2,0)]
    assert [tuple(vp(x,5) for x in block) for block in ((2,3),(3,4))]==[(0,0),(0,0)]
    assert [vp(sum(block),5) for block in ((2,3),(3,4))]==[1,0]
    return checked


if __name__=='__main__':
    print('exact block envelopes:',block_checks(),'; symbolic adaptive cutoffs:',adaptive_checks(),
          '; Pell return modulo 72:',pell_checks(),'; marked max/restriction controls:',marked_controls())
