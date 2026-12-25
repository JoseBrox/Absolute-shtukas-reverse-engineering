#!/usr/bin/env python3
"""Actual affine W endpoint controls; F3 fixtures for bookkeeping only."""
from fractions import Fraction as F
from itertools import product
from random import Random

geom=0
for n,drift,theta in product((9,10,19,32),(F(1,16),F(1,80),F(3,32)),
                            (F(-1,65536),F(0),F(1,65536))):
    for m in range(n):
        for k in range(m+1,n+1):
            a=lambda i: -F(3,2)+i*drift/n-theta
            b=lambda i: F(3,2)+i*drift/n+theta
            f=lambda i: -1+i*drift/(16*n)+theta
            e=lambda i: 1-i*drift/(16*n)-theta
            assert a(k)<-F(1,8)<F(1,8)<b(m)
            for i in range(m,k):
                assert a(m)<=a(i)<a(i+1)<=a(k)<b(m)<=b(i)<b(i+1)<=b(k)
                assert f(i+1)<e(i+1)<e(i)
                assert e(i)-e(i+1)==drift/(16*n)
                if i+1<k: assert f(i+2)>f(i+1) and e(i+2)<e(i+1)
                geom+=1
print(f"{geom} exact original affine run/strip/terminal-interlacing controls.")

align=0
# Center alignment only. No numerical Gaussian or rank claim in this check.
for gap,x,y in product((F(1,3),F(1,2),F(5,8)),(F(1,128),F(1,256)),(F(1,32),F(1,64))):
    L=gap/5
    for v,z in product((-x/16,F(0),x/16),(-y/16,F(0),y/16)):
        assert abs(v)+x/8<x/(2*L) and abs(z)+y/8<y/(2*L)
        # J0 and I0 each fit within 1/8 of the old held receiver width 1/4.
        assert F(1,64)+x/16+F(1,64)<F(1,4)/(2*L)
        align+=1
print(f"{align} exact thin-source active/spectator containment controls.")

dim=7
zero=(0,)*dim
add=lambda x,y:tuple((a+b)%3 for a,b in zip(x,y))
at=lambda x,A:tuple(v if i in A else 0 for i,v in enumerate(x))
image=lambda S,A:{at(x,A) for x in S}
fix=lambda S,A:{x for x in S if at(x,A)==zero}
def length(S):
    x=len(S); k=0
    while x>1:
        assert x%3==0; x//=3; k+=1
    assert x==1
    return k
rng=Random(28002)
L=(0,1,2); O0=(3,); R=(4,5,6)
runs=credits=strict=0
for _ in range(128):
    basis=[]; spans=[{zero}]
    while len(basis)<6:
        v=tuple(rng.randrange(3) for _ in range(dim))
        if v not in spans[-1]:
            basis.append(v)
            spans.append({add(x,y) for x in spans[-1] for y in (zero,v,add(v,v))})
    Vp=image(fix(spans[6],O0),L)
    Vm=image(fix(spans[3],O0+R),L)
    assert Vm<=Vp
    local=gap=0
    for i in range(3):
        gplus=image(fix(Vp,L[i+1:]),(i,)); gminus=image(fix(Vm,L[i+1:]),(i,))
        O=O0+L[i+1:]+R[:i]; H=O+(i,); Hp=O+(R[i],)
        S,P=spans[6-i],spans[5-i]
        C={zero,basis[5-i],add(basis[5-i],basis[5-i])}
        N=fix(S,O); KL=fix(S,H); KR=fix(P,Hp)
        W=image(N,(i,)); U=image(KR,(i,))
        assert gminus<=U<=W<=gplus
        q=length(W)-length(U); local+=q
        gap+=length(gplus)-length(W)+length(U)-length(gminus)
        K={add(x,y) for x in KL for y in KR}
        assert q==length(N)-length(K)
        JC=lambda v:0 if v in P else (1 if add(v,add(basis[5-i],basis[5-i])) in P else 2)
        X=image(P,O); Y=image(C,O); XY=X&Y
        assert length({JC(x) for x in N})==length(C)-length(Y)+length(XY)
        cp=len({JC(x) for x in KL})
        kk={add(x,y) for x in KL&P for y in KR}
        assert len(N)*len(kk)*cp==len(K)*len(fix(P,O))*len({JC(x) for x in N})
        left=image(C,H); right=image(C,Hp); joint=image(C,H+Hp)
        assert length(joint)<=length(left)+length(right)-length(Y)
        credits+=length(Y)>0
    assert local+gap==length(Vp)-length(Vm)
    strict+=gap>0; runs+=1
print(f"{runs} exact graded-bank fixtures, {strict} with a strict algebraic ledger credit; {credits} positive raw observer credits (fixtures only).")
