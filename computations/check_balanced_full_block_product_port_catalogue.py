#!/usr/bin/env python3
"""Exact stable full-block balanced independent product obstruction."""
from fractions import Fraction as Q
from pathlib import Path
import runpy
from itertools import product
from collections import Counter
from functools import cache
import sympy as S

D=runpy.run_path(Path(__file__).with_name("check_full_six_disjoint_parity_products.py"))
M=D["marks"]; base=D["base"]; atoms=base["atoms"]; table=base["tab"]; canon=base["canon"]; old=D["seen"]
p,K,Mx,a,b=map(lambda s:base[s],("p","K","M","a","b"))
box=base["box"]
subst={K:2*p-4*p*p,Mx:p*p+base["G"]/2-base["d"]/2}
keys=[z for z in M if z[0] in ("B","P","PB","PP","C")]
pairs=tuple((i,j,s) for i in range(4) for j in range(4) if i!=j for s in (-1,1))
names=tuple(S.symbols("d0:24")); sym=dict(zip(pairs,names)); params=set(names)
def pure(z,e):
    if z[0]=="B":return sum(1 if j<2 else e for j in z[1])
    if z[0]=="P":return 1 if z[1]<2 else e
    if z[0]=="PP":return 1+e
    if z[0]=="PB":return (1 if z[1]<2 else e)+sum(1 if j<2 else e for j in z[3])
    _,i,j,s,C=z
    return (1 if i<2 else e)+sum(1 if k<2 else e for k in C)+(1 if j<2 else e)/S.Integer(2)+sym[i,j,s]
def key(X):
    seen={};return tuple(seen.setdefault(x,len(seen)) for x in X)
phys={key(T0):z for z,(T0,_,_) in M.items()}
def mult(U,V):
    k=[x*y for x,y in product(U,V)]; return min(k),max(k)
def ev(f):
    L=H=Q(0)
    for deg,c in S.Poly(f,p,a,b).terms():
        k=(Q(c),Q(c))
        for v,d in zip((p,a,b),deg):
            for _ in range(d):k=mult(k,box[v])
        L+=k[0];H+=k[1]
    return L,H
@cache
def reject(f):
    f=S.expand(f.subs(subst))
    if f==0:return False
    lo,hi=ev(f)
    return lo>0 or hi<0
def eqs(Y,e):
    C=set();seen={}
    for z in keys:
        X,_,norm=M[z]; W=table(Y,X);key0=canon(W); E=pure(z,e)
        rhs=[]
        if key0 in old:rhs.append(old[key0][2])
        if key0 in seen:rhs.append(seen[key0])
        seen[key0]=E
        if all(W[i][j]*16==sum(W[i])*sum(q[j] for q in W)
               for i,j in product(range(len(W)),range(len(W[0])))):
            rhs.append(0)
        if all(sum(c!=0 for c in col)==1 for col in zip(*W)):rhs.append(2+2*e)
        if all(sum(c!=0 for c in row)==1 for row in W):rhs.append(norm)
        for b0 in rhs:
            f=S.expand(E-b0)
            if f!=0:
                if not (f.free_symbols&params) and reject(f):return z[0]
                C.add(f)
    # A rational nullspace yields an exact compatibility check even
    # when the nonzero right-hand sides are actual real entropy scores.
    H,b0=S.linear_eq_to_matrix(sorted(C,key=str),names)
    if any(reject(S.expand(n.dot(b0))) for n in H.T.nullspace()):
        return "linear inconsistent"
    if collect is not None:
        collect.append((tuple(Y),H,b0))
    return None
collect=None
words=tuple(product((-1,1),repeat=2))
U0=tuple(z for z in M if z[0]=="U" and z[-1]==())
rnames=tuple(S.symbols("u0:24")); assert len(U0)==len(rnames)==24
Uread=dict(zip(U0,rnames))
old_pure=pure
def pure(z,e):
    if z[0]=="U":
        return Uread[(*z[:-1],())]+sum(1 if j<2 else e for j in z[-1])
    if z[0]=="UP":
        _,i,j,a0,b0=z
        return Uread[("U",i,j,a0,b0,())]+(e if i<2 else 1)
    return old_pure(z,e)
keys+= [z for z in M if z[0] in ("U","UP")]
names+=rnames; params.update(rnames)


bindex={w:i for i,w in enumerate(words)}
balanced=((0,0,1,1),(0,1,0,1),(0,1,1,0))
surv=[];aliases=[];fails=Counter();collect=[]
for rr in product(balanced,repeat=4):
    d=dict(zip(words,rr));Y=[(w[:2],d[w[:2]][bindex[w[2:]]]) for w in atoms]
    if key(Y) in phys:aliases.append(phys[key(Y)]);continue
    fail=eqs(Y,S.Rational(1,2))
    if fail is None:surv.append(rr)
    else:fails[fail]+=1
assert set(aliases)=={("B",(0,1,2)),("B",(0,1,3)),("PB",2,3,(0,1))}
assert fails=={"P":14,"B":28,"linear inconsistent":28}
assert len(surv)==8
for rr,(Y,H,b0) in zip(surv,collect,strict=True):
    sol,=tuple(S.linsolve((H,b0),names))
    reads={z:S.expand(v.subs(subst)) for z,v in zip(pairs,sol)}
    for i in (0,1):
        for sig in (-1,1):
            assert reads[i,1-i,sig]==0
            assert reads[i,2,sig]==-S.Rational(1,4)
print("81 stable products: 3 old aliases, 70 immediate table failures, 8 exact rank obstructions")

mu=Q(234,10000)
d=Q(1,4)-32*mu/3
# Three equally represented minority positions at a target, with both
# opposite signs: conditional mean of the cross sign is -own sign/3.
v=0
for i in (0,1):
    for sig,minority in product((-1,1),range(3)):
        own=2*sig*(-1 if minority==0 else 1)
        cross=2*sig*(-1 if minority==1 else 1)
        v+=Q(1,6)*(cross+Q(own,3))**2
v/=2
assert v==Q(32,9)
inside=2*mu*v+d
assert inside==Q(1668,10000) and d==Q(4,10000)
assert inside/4 < Q(205,1000)**2 and d/2 < Q(15,1000)**2
assert Q(205+15,1000)<Q(1,4)
print("exact disjoint-sector variance obstruction passed")
