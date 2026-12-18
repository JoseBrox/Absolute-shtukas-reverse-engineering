#!/usr/bin/env python3
"""Exact sparse-tail congruences in finite inverse-power bases."""
from fractions import Fraction as Q
from itertools import product


def vp(x,p):
    if not x: return float("inf")
    k=0
    while x%p==0:
        x//=p
        k+=1
    return k


def add(a,b):
    out=dict(a)
    for i,x in b.items(): out[i]=out.get(i,0)+x
    return {i:x for i,x in out.items() if x}


def mul(a,b,degree,p):
    out={}
    for i,x in a.items():
        for j,y in b.items():
            k,h=divmod(i+j,degree)
            out[h]=out.get(h,0)+Q(x*y,p**k)
    return {i:x for i,x in out.items() if x}


periodic=0
for p,d,offset,count in product((2,3,5),(1,2,3),(0,1,2),(1,2,3)):
    i0=d+offset
    N=i0+(count-1)*d
    deg=p**N
    S={p**(N-i):Q(1) for i in range(i0,N+1,d)}
    T={0:Q(1)}
    for _ in range(p**d):
        T=mul(T,S,deg,p)
    first=p**(N-i0+d)
    rhs={0:Q(1,p)} if first==deg else {first:Q(1)}
    err=add(add(T,{i:-x for i,x in S.items()}),add({i:-x for i,x in rhs.items()},{1:Q(1)}))
    assert all(vp(x.numerator,p)-vp(x.denominator,p)-Q(i,deg)>=0 for i,x in err.items())
    args=[Q(1,p**i) for i in range(i0,N+1,d)]
    lim=Q(1,p**i0)/(1-Q(1,p**d))
    assert lim-sum(args)==Q(1,p**(N+d))/(1-Q(1,p**d))
    periodic+=1
# Exact cutoff inequalities for sparse square-index tails on rational
# nonboundary value probes; the unread residual is bounded geometrically.
checks=0
for p in (2,3,5):
    H=[i*i for i in range(1,16)]
    S=sum((Q(1,p**i) for i in H),Q())
    bound=S+Q(1,(p-1)*p**H[-1])
    for gap in (Q(1,5),Q(1,20),Q(1,64),Q(1,257)):
        nu=bound+gap
        j=next(k for k,i in enumerate(H) if Q(1,p**i)<=nu-bound)
        for m in range(j+1):
            g=sum((Q(1,p**i) for i in H[:m]),Q())
            assert nu-Q(1,p**H[m])>=g
            checks+=1
print(f"{periodic} exact higher-Frobenius progression congruences; {checks} sparse cutoff inequalities")
