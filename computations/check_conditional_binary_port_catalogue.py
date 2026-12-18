#!/usr/bin/env python3
"""Exact nonlinear row-selector obstruction under all-ray port stability."""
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
    if z[0]=="B":return e*sum(j>=2 for j in z[1])
    if z[0]=="P":return e*int(z[1]>=2)
    if z[0]=="PP":return e
    if z[0]=="PB":return e*(int(z[1]>=2)+sum(j>=2 for j in z[3]))
    _,i,j,s,C=z
    return e*(int(i>=2)+sum(k>=2 for k in C)+S.Rational(int(j>=2),2))+sym[i,j,s]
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
        if all(sum(c!=0 for c in col)==1 for col in zip(*W)):rhs.append(2*e)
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
    return None
words=tuple(product((-1,1),repeat=2))
out={}
for bal in (True,False):
    choices=(product(tuple(product(range(3),(-1,1))),repeat=4) if bal else product(words,repeat=4))
    e=S.Rational(1,2) if bal else p
    old_alias=[];fail=Counter();pass0=[]
    for u in choices:
        if bal and u[0][1]!=1:continue
        d=dict(zip(words,u))
        if bal:
            Y=[s*(w[2],w[3],w[2]*w[3])[j] for w in atoms for j,s in [d[w[:2]]]]
        else:Y=[int(w[2:]==d[w[:2]]) for w in atoms]
        if key(Y) in phys:
            old_alias.append(phys[key(Y)]);continue
        f=eqs(Y,e)
        if f is None:pass0.append(u)
        else:fail[f]+=1
    out[bal]=(old_alias,fail,pass0)
    print("balanced",bal,"aliases",old_alias,"failure",dict(fail),"survived",len(pass0),pass0[:8])
assert out[True][1]=={"B":597,"C":32,"PB":16} and not out[True][2]
assert out[False][1]=={"B":204,"linear inconsistent":48} and not out[False][2]
assert set(out[False][0])=={("U",2,3,a,b,()) for a,b in product((-1,1),repeat=2)}
assert set(out[True][0])=={("B",(2,)),("B",(3,)),("P",2,3)}
print("no new binary mark independent of full A survives all-ray ports and old240 pure/split constraints")

