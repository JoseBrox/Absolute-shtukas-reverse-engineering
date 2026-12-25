#!/usr/bin/env python3
"""EA exact interval and coupled-filter controls; not a realization of W."""
from fractions import Fraction as Q
from itertools import product
from math import gcd
from random import Random

B=Q(1,48000);D=B;r=D/4000
assert Q(33,20)*r<3*r*Q(17,30)
assert Q(2,5)*(D/2+3*r)<B and Q(2,5)*3*r<B
guards=0
for theta in (Q(0),r/256,-r/256,r/512,-r/512):
    tau=-r+theta
    ts=[Q(s)*r for s in (-3,Q(-3,4),Q(3,4),3)]
    def cut(V,e):
        a,b=(V[i] for i in e)
        return min(a,b)-tau,max(a,b)+tau
    core=(-r/8,r/8)
    for i,E in enumerate(((0,1),(1,2),(2,3))):
        e,f=cut(ts,E)
        if i==0: assert e<f<core[0]
        if i==1: assert f<core[0]<core[1]<e
        if i==2: assert core[1]<e<f
    e,f=min(ts)-tau,max(ts)+tau
    assert e<core[0]<core[1]<f
    for A,heads in (((-Q(3,2),Q(3,2),Q(3,2),-Q(3,2)),(1,0,1)),
                    ((-Q(3,2),-Q(3,2),Q(3,2),-Q(3,2)),(0,1,1))):
        A=[a*r for a in A]
        a,b=min(A)-tau,max(A)+tau
        assert a< -r/4<r/4<b
        for want,E in zip(heads,((0,1),(1,2),(2,3))):
            lo,hi=cut(A,E)
            assert int(lo<hi)==want
            if want: assert (lo,hi)==(a,b)
        guards+=1
print(f"{guards} exact compensated threshold, cube and actual coupling-path guards.")

# Exact nested projection identity (6), and paid ambient shift, no division.
def cut(v,j):
    return tuple(x if i<j else 0 for i,x in enumerate(v))
def addv(v,w,m):
    return tuple((a+b)%m for a,b in zip(v,w))
def sub(v,w,m):
    return tuple((a-b)%m for a,b in zip(v,w))
def pay(v,m):
    return tuple(3*a%m for a in v)
identities=0
for m,f,e,fe in product((3,4,9,27),range(1,5),range(1,5),range(1,5)):
    if fe>f: continue
    for values in product(range(2),repeat=4):
        C=(1,0,0,0); F=tuple(int(i>=f and i%2) for i in range(4))
        y3=addv(addv(C,pay(values,m),m),F,m)
        W=cut(y3,f); WE=cut(y3,fe); Wc=cut(W,e); v=sub(W,Wc,m)
        k=cut(sub(cut(values,f),cut(values,fe),m),e)
        assert sub(Wc,WE,m)==sub(pay(k,m),cut(v,fe),m)
        assert all(not x or fe<=i<e for i,x in enumerate(k))
        identities+=1
print(f"{identities} exact literal terminal projection and paid drift identities.")

# Exact finite module fibre counts with both terminal and covered head entries.
rng=Random(270608)
def span(gens,m):
    S={(0,0)}
    for g in gens:
        S={addv(s,tuple(k*x%m for x in g),m) for s in S for k in range(m)}
    return S
filters=0
for m in (3,4,5,9):
    paid=tuple(product(range(0,m,gcd(3,m)),repeat=2))
    for _ in range(40):
        trial=lambda:pay((rng.randrange(m),rng.randrange(m)),m)
        M=span((trial(),),m)
        caps=[span((trial(),),m) for _ in range(2)]
        Ie=[{addv(a,b,m) for a in M for b in cap} for cap in caps]
        relay=(rng.randrange(3),rng.randrange(3))
        fibres={v:{q for q in paid if all(addv(q,cut(v,s),m) in I
                                           for s,I in zip(relay,Ie))} for v in paid}
        terminal={v for v in fibres if fibres[v]}
        X=fibres[(0,0)]
        assert M<=X
        assert sum(len(fibres[v]) for v in paid)==len(terminal)*len(X)
        for v in terminal:
            q0=next(iter(fibres[v]))
            assert fibres[v]=={addv(q0,q,m) for q in X}
        filters+=1

# Pure algebra of the two opposite constrained fibres; does not assert an
# actual mixed image from an invented block.
for m in (2,3,5,9,27):
    vals=range(0,m,gcd(3,m))
    for v in vals:
        allowed1={q for q in vals if q%m==0 and (q+v)%m==0}
        allowed2={q for q in vals if (q+v)%m==0}
        assert allowed1==({0} if not v else set())
        assert allowed2=={(-v)%m}
print(f"{filters} exact coupled image, admissible-projection and filtration controls.")
print("No finite control asserts a native AV image or unrestricted gluing.")
