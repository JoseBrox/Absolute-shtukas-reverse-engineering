#!/usr/bin/env python3
"""Exact three-output table obstruction, independent signed reads and carry constraints."""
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
    if collect is not None:
        collect.append((tuple(Y),H,b0))
    return None
collect=None
words=tuple(product((-1,1),repeat=2))
# Every independent conditional (2,1,1) output profile: choose the two
# labeled singleton locations in each B row, with global exchange removed.
rowtypes=[]
for i,j in product(range(4),repeat=2):
    if i!=j:
        P=[0]*4; P[i]=1; P[j]=2;rowtypes.append(tuple(P))
def swap_out(P):return tuple(3-t if t else 0 for t in P)
bindex={w:i for i,w in enumerate(words)}
Q3={}; valid3=[]; aliases3=[]
for rr in product(rowtypes,repeat=4):
    if rr[0]>swap_out(rr[0]):continue
    d=dict(zip(words,rr));Y=[d[w[:2]][bindex[w[2:]]] for w in atoms]
    if key(Y) in phys:
        aliases3.append(phys[key(Y)]);continue
    Q0=eqs(Y,S.Rational(3,4))
    if Q0 is None:valid3.append(rr)
    else:Q3[Q0]=Q3.get(Q0,0)+1
assert sum(Q3.values())+len(valid3)+len(aliases3)==10368
print("three output conditional marks: aliases",aliases3,"fail",Q3,"survive",len(valid3),valid3[:5])


# All old unused-coordinate and complementary parity singleton carries:
# choose common actual spectator slots. An all-port K jointly reduces
# these slots, so Cov(K,U*carry)=Cov(K,U)+Cov(K,carry), although K,U
# need not otherwise split. No assertion of this additivity for Q_AB.
U0=tuple(z for z in M if z[0]=="U" and z[-1]==())
rnames=tuple(S.symbols("u0:24")); assert len(U0)==len(rnames)==24
Uread=dict(zip(U0,rnames))
old_pure=pure
def pure(z,e):
    if z[0]=="U":
        return Uread[(*z[:-1],())]+e*sum(j>=2 for j in z[-1])
    if z[0]=="UP":
        _,i,j,a0,b0=z
        return Uread[("U",i,j,a0,b0,())]+e*int(i<2)
    return old_pure(z,e)
keys+= [z for z in M if z[0] in ("U","UP")]
names+=rnames; params.update(rnames)
qc={};surv=[];collect=[]
for rr in valid3:
    d=dict(zip(words,rr));Y=[d[w[:2]][bindex[w[2:]]] for w in atoms]
    result=eqs(Y,S.Rational(3,4))
    if result is None:surv.append(rr)
    else:qc[result]=qc.get(result,0)+1
print("after actual spectator-carry identities: fail",qc,"survive",len(surv),surv[:3])

assert Q3=={"P":200,"B":6932,"PB":768,"linear inconsistent":1760,"C":576}
assert len(valid3)==128 and len(aliases3)==4
assert qc=={"linear inconsistent":80} and len(surv)==48


# Companion affine identity, verified in every free parameter.
signpatterns=Counter()
for rr,(Y,H,b0) in zip(surv,collect,strict=True):
    sol,=tuple(S.linsolve((H,b0),names))
    values={k:S.expand(v.subs(subst)) for k,v in zip(pairs,sol)}
    sg=[]
    for i,ip in ((2,3),(3,2)):
        signs=[]
        for sigma in (-1,1):
            if all(S.expand(values[i,j,sigma]-values[i,ip,sigma])==-S.Rational(3,8)
                and S.expand(values[i,j,-sigma]-values[i,ip,-sigma])==S.Rational(3,8)
                for j in (0,1)):
                signs.append(sigma)
        assert len(signs)==1, (rr,i,values)
        sg+=signs
    signpatterns[tuple(sg)]+=1
assert sum(signpatterns.values())==48
assert Q(3,32)<Q(5,16)**2
print("all 48 affine sign witnesses:",dict(signpatterns))
# The concluding square completion checks the exact strict rank gap.
u,v=S.symbols("u v")
lhs=2*((u-S.Rational(3,8))**2+(v-S.Rational(3,8))**2)+4*(u*u+v*v)+S.Rational(1,64)
rhs=S.Rational(3,8)+6*(u-S.Rational(1,8))**2+6*(v-S.Rational(1,8))**2+S.Rational(1,64)
assert S.expand(lhs-rhs)==0
print("every three-output novel physical rule ruled out by affine and actual rank inequalities")
