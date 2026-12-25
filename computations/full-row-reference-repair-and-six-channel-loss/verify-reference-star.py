#!/usr/bin/env python3
"""CX checks original BQ coefficients and nested strip algebra only, not physical admissibility."""
from fractions import Fraction as Q
from itertools import product
from random import Random

cols=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
def syn(W):
    if isinstance(W[0],int):return tuple(sum(W[k]*cols[k][j] for k in range(6)) for j in range(3))
    return tuple(tuple(sum(W[k][i]*cols[k][j] for k in range(6)) for i in range(len(W[0]))) for j in range(3))
rng=Random(17041)
n=6
checks=0
for p,h,a,t in product((2,3,7),range(1,5),range(n+1),range(n+1)):
    if a>t:continue
    mod=p**h
    tau=mod//3 if p==3 else 0
    for _ in range(3):
        W=[tuple(rng.randrange(mod) for _ in range(n)) for s in range(6)]
        b=list(W[1]);e=list(W[4])
        for i in range(a):b[i]=rng.randrange(3)*tau
        for i in range(t,n):e[i]=rng.randrange(3)*tau
        W[1]=tuple(b);W[4]=tuple(e);out=syn(W)
        d=[((b[i] if i<a else 0)-(e[i] if i>=t else 0))%mod for i in range(n)]
        B=tuple((b[i]-d[i])%mod for i in range(n))
        E=tuple((e[i]+d[i])%mod for i in range(n))
        assert not any(B[:a]) and not any(E[t:]) and all((3*x)%mod==0 for x in d)
        W[1]=B;W[4]=E
        assert all((u-v)%mod==0 for a0,b0 in zip(out,syn(W)) for u,v in zip(a0,b0))
        checks+=1
reprs=0
for h,c,x in product(range(1,6),range(-8,9),range(-8,9)):
    mod=3**h
    f=mod//3
    assert syn((3*f*c,f*(c-x),-6*f*c,0,f*(x+2*c),0))==(0,0,mod*x)
    assert syn((3*c,c-x,-6*c,0,x+2*c,0))==(0,0,3*x)
    if x%3: assert f*x%mod!=0
    assert 2*3*c-6*c==0
    reprs+=1
assert Q(68,32)/100<Q(22,1000)
assert Q(68,32)/100<Q(23,1000)
print(f"{checks} exact anchored two-strip repairs with the original six literal coefficient columns.")
print(f"{reprs} old-reference representative and terminal→earlier triangular response controls.")
