#!/usr/bin/env python3
"""Independent reference-table and robust norm tests for five nonlinear marks."""
from pathlib import Path
from itertools import product, permutations, combinations, chain
from collections import Counter
from fractions import Fraction as Q
import runpy
import sympy as S
D=runpy.run_path(Path(__file__).with_name("check_full_six_disjoint_quarter_products.py"))
O=D["M"]; base=D["base"];tab=base["tab"];canon=base["canon"];old=D["seen"];p=D["p"]
W=list(product((1,-1),repeat=4))
assert W==base["atoms"]
H=S.Symbol("H")
h1=2+3*p/2;h3=H-(1-p)/2
codes=("0123400050006000","0000123452346234","0123044405550666","0111200030004000","0123400040004000")
R=[tuple(map(int,X)) for X in codes]
h=[H,h1,h1,h3,h3]
co=[(H/4,H/4),(1,3*p/4),(3*p/4,1),(h3/2,0),(0,h3/2)]
A=O["B",(0,1)][0];B=O["B",(2,3)][0]
def sig(X,Y):
    T=tab(X,Y)
    sizes=Counter(X)
    grp=[tuple(i for i in sorted(sizes) if sizes[i]==k) for k in sorted(set(sizes.values())-{1})]
    return min(tuple(sorted(tuple(row[i] for i in chain.from_iterable(pg))+
              (sum(row[i] for i in sizes if sizes[i]==1),) for row in zip(*T)))
              for pg in product(*(permutations(G) for G in grp)))
def marg(X):return tuple(sorted(Counter(X).values()))
def native(X,Y):
    T=tab(X,Y)
    return (all(sum(x!=0 for x in col)==1 for col in zip(*T)),
            all(sum(x!=0 for x in row)==1 for row in T),
            all(16*x==sum(T[i])*sum(r[j] for r in T) for i,r in enumerate(T) for j,x in enumerate(r)))
def cost(X):
    c=S.Integer(4)
    for n in Counter(X).values():
        pi=S.factorint(n)
        assert set(pi)<={2,3,5}
        for k,r in pi.items():
            l={2:1,3:S.Rational(8,3)*(1-p),5:S.Rational(8,5)*(S.Rational(27,8)-H)}[k]
            c-=S.Rational(n*r,16)*l
    return S.expand(c)
assert [cost(X) for X in R]==h
assert set(map(marg,R)).isdisjoint({marg(P) for P,_,_ in O.values()})
# Same exact old constraints regardless of raw estimates; prove every
# reference class and all comparables against the actual old diagram.
counts=[]
for i,X in enumerate(R):
    y={}
    for z,(Y,_,hn) in O.items():
        a,b=co[i]
        c=S.expand(a*old[canon(tab(A,Y))][2]+b*old[canon(tab(B,Y))][2])
        q=sig(X,Y)
        assert y.setdefault(q,c)==c
        r,rr,ind=native(X,Y)
        assert not ind
        if r:assert c==h[i]
        if rr:assert c==hn
    counts.append(len(y))
assert counts==[35,68,68,68,68]
for C,total in (((0,1,2),2),((1,2,3,4),4)):
    seen={}
    for i,j in combinations(C,2):
        X,Y=R[i],R[j]
        z=min((marg(X),marg(Y),sig(X,Y)),(marg(Y),marg(X),sig(Y,X)))
        value=S.expand(2*sum(x*y for x,y in zip(co[i],co[j])))
        assert seen.setdefault(z,value)==value and native(X,Y)==(False,False,False)
    assert len(seen)==total
assert native(R[0],R[3])==native(R[0],R[4])==(False,True,False)
# Explicit old comparable forcing the coefficient bound for arbitrary R3/4.
for i,q,slot in ((3,("U",2,3,1,1,(0,1)),0),(4,("U",0,1,1,1,(2,3)),1)):
    assert native(R[i],O[q][0])==(True,False,False)
# h0 and p certified, then robust norm-repair contradiction.
def box(k,N=48):
    x=Q(k-1,k+1);l=2*sum(x**(2*i+1)/Q(2*i+1) for i in range(N))
    return l,l+2*x**(2*N+1)/((2*N+1)*(1-x*x))
l2,u2=box(2);l3,u3=box(3);l5,u5=box(5)
pL,pH=1-Q(3,8)*u3/l2,1-Q(3,8)*l3/u2
HL,HU=Q(27,8)-Q(5,8)*u5/l2,Q(27,8)-Q(5,8)*l5/u2
sL,sH=HL-(1-pL)/2,HU-(1-pH)/2
reqL=sL*sL*(1/HU-Q(1,4))
capHi=sH-sL*sL/(2*(1+pH))
assert reqL-capHi>Q(".0284")
assert reqL-(sH-sL*sL/2)>0
# At fixed projection coefficients (h3/2,0), residual retuning has an
# even larger obstruction in raw covariance units.
dL=sL*(1-HU/4); r0H=HU-HL**2/4; r3H=sH-sL*sL/2
assert (dL-Q(".29"))**2>r0H*r3H and dL>Q(".29")
# The four fill Walsh modes are orthogonal to all singleton degree-one
# fills, to constants, and to one another.
m=((0,1),(5,1),(0,4),(5,4));X=list(product((-1,1),repeat=6))
for u in m:
    assert sum(t[u[0]]*t[u[1]] for t in X)==0
    assert all(sum(t[u[0]]*t[u[1]]*t[j] for t in X)==0 for j in range(6))
    assert all(sum(t[u[0]]*t[u[1]]*t[w[0]]*t[w[1]] for t in X)==64*int(u==w) for w in m)
print("five older-reference profiles exact; 2 and 4 admissible new-new classes in two stated catalogues")
print("R0 cannot coexist with R3/R4 under arbitrary all-port-stable grade repair; robust squared norm gap > .0284 (fixed moments: raw covariance gap > .29)")
