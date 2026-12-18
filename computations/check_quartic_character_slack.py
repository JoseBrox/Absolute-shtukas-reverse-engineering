#!/usr/bin/env python3
"""Exact slack checks for exponent-four character populations."""
from fractions import Fraction as F
from itertools import product
from math import comb, gcd, isqrt

def primes(limit):
    return [p for p in range(3,limit+1) if all(p%d for d in range(2,isqrt(p)+1))]

def cases(p,D):
    return [(a,j) for d in (2,4) if (p-1)%d==0 for a in ((p-1)//d,) if a<=D
            for j in (2,4) if d%j==0]

def slack(a,j,D,k,l):
    return sum(comb(v+k-1,k-1)*(min(l*a, w)-F(l*w,j))
               for v in range(D+1) for w in ((D-v+1)%(a*j),))

def budgets(D):
    return {p:max((j-1 for a,j in cases(p,D)),default=0)
            for p in primes(4*D+1)}

def half_rounding_budget(D,p,j):
    maxima=budgets(D)
    return F(sum(v for r,v in maxima.items() if r!=p)+j-1,2)

def val(x,p):
    e=0
    while x%p==0:
        x//=p
        e+=1
    return e

def local_min(n,p):
    t=p-1
    out=0
    while t<n:
        q,r=divmod(n,t)
        out+=(t-r)*comb(q,2)+r*comb(q+1,2)
        t*=p
    return out

def quartic_class(x,p,g):
    return next(j%4 for j in range(p-1) if pow(g,j,p)==x%p)

def pos_order(n,p):
    return [r+1+p*q for a in range(n) for q,r in (divmod(a,p-1),)]

def pure_84_witness():
    block=[tuple((r*v+s)%4 for v,s in zip((1,1,2),w))
           for w in [(0,0,0),(0,3,1)] for r in range(4)]
    extra=[(0,0,0),(1,1,2),(2,3,3),(3,2,3),(0,3,1)]
    rows=block*10+extra
    assert len(rows)==85 and all(sum(r)%4==0 for r in rows)
    all_none=0
    for i,p,g in [(0,5,2),(1,13,2),(2,29,2)]:
        nodes=pos_order(84,p)
        assert sum(val(abs(a-b),p) for j,a in enumerate(nodes) for b in nodes[:j])==local_min(84,p)
        for c in range(4):
            need=sum(quartic_class(x,p,g)==c for x in nodes)
            have=sum(row[i]==c for row in rows)
            assert need==21 and have>=need
            all_none+=need*c
    assert all_none%4==2

if __name__=="__main__":
    checked=0
    for k,D in [(1,2)]+[(2,d) for d in range(2,28)]:
        for p in primes(4*D+1):
            if p==3:
                continue  # protect balanced bit-3 counts by an integral slice
            for a,j in cases(p,D):
                budget=half_rounding_budget(D,p,j)
                q=comb(D+k+1,k+1)
                for l in range(1,j):
                    center=F(l*q,j)
                    down=(center-budget).__ceil__()
                    up=(center+budget).__floor__()
                    deviation=max(center-down,up-center)
                    assert slack(a,j,D,k,l)>=(budget if k>=2 else deviation),(k,D,p,a,j,l,budget,deviation)
                checked+=1
    for D in range(28,301):
        M=(D//2+1)*((D+1)//2+1)
        assert M>=8*D
    pure_84_witness()
    print(f"{checked} exact finite class-slack checks; pure quartic 84→85 witness")
