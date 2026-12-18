#!/usr/bin/env python3
"""Independent audit of the invariant reveal-six mark on the 240 diagram."""
from fractions import Fraction as Q
from itertools import product,permutations
from pathlib import Path
import runpy
import sympy as S
D=runpy.run_path(Path(__file__).with_name("check_full_six_disjoint_quarter_products.py"))
M=D["M"]; old=D["seen"]; table=D["table"]; canon=D["canon"]
words=tuple(product((-1,1),repeat=4)); G=((3,0,0),(0,-2,1),(0,1,1))
typ=[(sum(q>0 for q in w[:2]),sum(q>0 for q in w[2:])) for w in words]
g=[G[a][b] for a,b in typ]
J=[sum(w) for w in words]
assert sum(g)==0 and sum(z*z for z in g)==30
assert all(sum(z*w[i] for z,w in zip(g,words))==0 for i in range(4))
assert sum(g0*j for g0,j in zip(g,J))==0 and sum(z*z for z in J)==64
assert all(G[1][r]==G[2][r] and G[r][1]==G[r][2] for r in (0,2))
R=[(j+1) if (a==2)^(b==2) else 0 for j,(a,b) in enumerate(typ)]
assert len(set(R))==7 and R.count(0)==10
def part(A):
    d={};return tuple(d.setdefault(a,len(d)) for a in A)
def obs(w,g0,h0):
    x,y,z,t=w; a=(x,y,x*y); b=(z,t,z*t)
    return a[g0[0]],a[g0[1]],b[h0[0]],b[h0[1]]
idx={w:j for j,w in enumerate(words)}
for a,b in product(permutations(range(3)),repeat=2):
    assert part(R)==part([R[idx[obs(w,a,b)]] for w in words])
assert part(R)==part([R[idx[w[2:]+w[:2]]] for w in words])

H=S.Symbol("H",positive=True)
JJ=M["B",(0,1,2,3)][0]
new={};keys=set(old);comps=[];inds=[]
for name,(W,_,norm) in M.items():
    A=table(R,W);k=canon(A)
    assert k not in keys
    weight=S.expand(old[canon(table(JJ,W))][2])
    # Independent simpler signature for this partition with one large row.
    sig=tuple(sorted((A[0][j],sum(rr[j] for rr in A[1:])) for j in range(len(A[0]))))
    prev=new.setdefault(sig,(name,weight,k))
    assert (prev[1],prev[2])==(weight,k)
    if all(sum(c!=0 for c in col)==1 for col in zip(*A)):
        assert weight==4;comps.append((name,"R coarse"))
    if all(sum(c!=0 for c in row)==1 for row in A):
        assert S.expand(H*weight/4-norm)==0;comps.append((name,"W coarse"))
    if all(A[i][j]*16==sum(A[i])*sum(row[j] for row in A)
            for i,j in product(range(len(A)),range(len(A[0])))):
        assert weight==0;inds.append(name)
assert len(new)==len({z[2] for z in new.values()})==35
assert comps==[(("B",(0,1,2,3)),"R coarse")] and not inds
assert canon(table(R,R)) not in {z[2] for z in new.values()}|keys
assert len(M)==240 and len(keys)==308
print("reveal6/merge10: independent 241 audit, 29161 pairs / 344 classes; one new nontrivial comparable, no independent old mark")

# Literal conditioned partition and its two inherited rank profiles.
for Aword in product((-1,1),repeat=2):
    if Aword==(1,1):continue
    assert part([R[idx[Aword+Bword]] for Bword in product((-1,1),repeat=2)])==(0,0,0,1)
def lnbox(k,N=48):
    x=Q(k-1,k+1); L=2*sum(x**(2*j+1)/Q(2*j+1) for j in range(N))
    return L,L+2*x**(2*N+1)/((2*N+1)*(1-x*x))
L2,H2=lnbox(2);L5,H5=lnbox(5)
Hlo=Q(27,8)-Q(5,8)*H5/L2; Hhi=Q(27,8)-Q(5,8)*L5/H2
vlo=(Hlo-Hhi**2/4)*Q(8,15)
assert Q("1.9237")<Hlo<Hhi<Q("1.9239") and vlo>Q(".72")**2
u,v=S.symbols("u v")
for aa,expect in ((0,u-3*v/4),(1,u+v/4)):
    score=[u*(2*aa-2+sum(w))+v*G[aa][sum(q>0 for q in w)] for w in product((-1,1),repeat=2)]
    assert S.expand(sum(z*w[0] for z,w in zip(score,product((-1,1),repeat=2)))/4-expect)==0
print("invariant nonorigin physical quarter restriction, actual literal bit pairing changes by > .72")
