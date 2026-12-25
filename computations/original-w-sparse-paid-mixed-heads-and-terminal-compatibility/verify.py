#!/usr/bin/env python3
"""DY exact local masks, paid identity, and quotient controls; not a W realization."""
from fractions import Fraction as Q
from itertools import product
from math import gcd
from random import Random

B=Q(1,48000); D=B; r=D/4000
assert Q(63,40)*r<Q(17,30)*3*r
assert Q(2,5)*(D/2+3*r/2)<B and Q(2,5)*3*r<B
guards=0
for th in (Q(0),r/256,-r/256,r/512,-r/512):
    tau=-r+th
    aa=tuple(r*x for x in (-3,Q(3,2),-Q(3,2),3,0,Q(1,16),-Q(1,16)))
    tt1=tuple(r*x for x in (-Q(3,2),Q(3,2),-Q(3,2),Q(3,2),0))
    tt2=tuple(r*x for x in (0,0,0,0,0,-Q(3,2),Q(3,2)))
    def H(indices):
        vals=[aa[i] for i in indices]
        return min(vals)-tau,max(vals)+tau
    def T(indices,tt):
        vals=[tt[i] for i in indices]
        return max(vals)+tau,min(vals)-tau  # terminal (f,e]
    h12,h34=H((0,1)),H((2,3))
    assert h12[0]<h34[0]<h12[1]<h34[1]
    assert H(range(5))==(h12[0],h34[1])==H(range(7))
    assert h34[0]<-r/4<r/4<h12[1]
    for e in ((1,4),(4,2),(4,5),(4,6)):
        a,b=H(e)
        assert b<a
    for e in ((0,1),(2,3)):
        l,u=T(e,tt1); assert u<l
        l,u=T(e,tt2); assert l< -r/4<r/4<u
    for n,tt in ((5,tt1),(7,tt2)):
        l,u=T(range(n),tt); assert u<l
    for e in ((1,4),(4,2)):
        l,u=T(e,tt1); assert l<u
    for e in ((4,5),(4,6)):
        l,u=T(e,tt2); assert l<u
    guards+=1
print(f"{guards} exact original-cube, covered-head and two-terminal-configuration phase controls.")

row_controls=0
for m in (2,3,5,9,27):
    for A,B,C,D,E in product(range(4),repeat=5):
        y1=A+B+C+E
        y2=2*A+C+D
        W=C+3*E
        assert (W+2*y2-3*y1 - (4*A+2*D+3*(C+E-y1)))%m==0
        row_controls+=1
print(f"{row_controls} exact literal paid-head row identities.")

def add(A,B,m):
    return {tuple((x+y)%m for x,y in zip(a,b)) for a in A for b in B}
def proj(A,inds):
    return {tuple(x if i in inds else 0 for i,x in enumerate(a)) for a in A}
def subgroup(vecs,m):
    A={(0,0,0)}
    for v in vecs: A=add(A,{tuple(k*x%m for x in v) for k in range(m)},m)
    return A

rng=Random(270407)
controls=0
for m in (2,3,5,9):
    for _ in range(32):
        scopes=rng.choice((({0},{1}),({0,1},{1,2}),({0},{0}),({1},{1,2}), (set(),{2})))
        C=set.union(*scopes); U=set(range(3))-C
        draw=lambda: tuple(3*rng.randrange(m)%m for i in range(3))
        M=subgroup((draw(),draw()),m)
        edges=[add(M,subgroup((draw(),),m),m) for E in scopes]
        z=range(0,m,gcd(3,m)); paid=set(product(z,repeat=3))
        compatible=set(paid)
        for E,I in zip(scopes,edges):
            test=proj(I,E)
            compatible={q for q in compatible if next(iter(proj({q},E))) in test}
        assert M<=compatible
        AC=proj(compatible,C)
        PU=proj(paid,U); MC=proj(M,C)
        assert compatible==add(PU,AC,m)
        assert len(compatible)*len(PU&M)*len(MC)==len(M)*len(PU)*len(AC)
        for E,I in zip(scopes,edges):
            residual=proj(paid,C-E)
            assert AC<=add(proj(I,C),residual,m)
        controls+=1
print(f"{controls} exact sparse paid-image, split-quotient and one-edge capacity controls.")
print("No finite control asserts a native AV image or unrestricted gluing.")
