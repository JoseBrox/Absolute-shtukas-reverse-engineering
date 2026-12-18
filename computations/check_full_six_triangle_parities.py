#!/usr/bin/env python3
"""Exact full-six literal atlas with three overlapping standalone parities."""
from fractions import Fraction as Q
from itertools import product,combinations_with_replacement
from pathlib import Path
import runpy
import sympy as S
base=runpy.run_path(Path(__file__).with_name("check_two_orientations_literal_all_six.py"))
s,t,n=base["s"],base["t"],60000;atoms=base["atoms"];I=base["I"]
p,a,b=base["p"],base["a"],base["b"];lo,hi=base["box"][p]
al,ah=base["box"][a];bl,bh=base["box"][b];ql=s*al+t*bl;qh=s*ah+t*bh
assert 2*lo+8*ql-2*max(ah,bh)>0
assert 2-2*hi-8*qh+2*min(al,bl)>0

# Exact A-linear primitive high-source (dual) block ranks for all statuses.
Z,J=base["O"],base["J"]; mul,det3,sm=(base[k] for k in ("mul","det3","sm"))
source=(Z,Z,J)
def pure(i): return (J,Z,Z) if i==0 else (Z,J,Z)
def highest(i,c):
    return (J,Z,mul(c)) if i==0 else (Z,J,mul(c))
for a0,b0 in product(base["palette"],repeat=2):
    for i in (0,1):
        ha=highest(i,a0); hb=highest(i,b0)
        expected=0 if a0==b0 else 1
        assert abs(det3(*sm(ha,hb,pure(1-i))))==expected
        assert abs(det3(*sm(ha,source,highest(1-i,b0))))==1

L={w:[] for w in atoms}; D0=(0,)*12; blank=(D0,None)
def put_into(i,target,source,direction,fraction):
    assert target[i]==direction and source[i]==-direction
    assert all(target[j]==source[j] for j in range(4) if j!=i)
    for m0,m in enumerate(j for j in range(4) if j!=i):
        d=tuple(2*(1-2*int(j==m)) if h==i else 0 for h,j in I)
        for arm,r,mass in [("ordinary",r,s/24) for r in product((-1,1),repeat=3)]+[("rich",None,t/3)]:
            nr=n*fraction*mass
            assert nr==int(nr);nr=int(nr)
            L[source]+=[(D0,(arm,m0,r,direction,"s"))]*nr
            L[target]+=[(d,(arm,m0,r,direction,"t"))]*nr+[(tuple(-z for z in d),(arm,m0,r,direction,"t"))]*nr

for i,direction,outer in product(range(3),(-1,1),(-1,1)):
    t0=(direction,direction,direction,outer);s0=list(t0);s0[i]=-direction
    put_into(i,t0,tuple(s0),direction,Q(1,4))
for comp in (-1,1):
    put_into(3,(comp,comp,comp,1),(comp,comp,comp,-1),1,Q(1,2))

oneplus={w1:[w for w in atoms if w[:3].count(1)==1 and w[3]==w1] for w1 in (-1,1)}
def fill(words,d,nr):
    assert nr%6==0
    k=nr//6
    for w in words:L[w]+=[(d,None)]*k+[(tuple(-z for z in d),None)]*k
for i in range(4):
    fill(oneplus[-1 if i<2 else 1],tuple(int(i==h) for h,k in I),int(8*(s+t)*n/3))
for j in range(12):
    fill(oneplus[-1],tuple(int(j==i) for i in range(12)),int(n*(Q(1,4)-Q(32,3)*(s+t))))
for w,A in L.items():
    assert len(A)<=n//16
    A.extend([blank]*(n//16-len(A)))
    assert all(sum(d[i] for d,_ in A)==0 for i in range(12))
for i,j in product(range(12),repeat=2):
    assert sum(d[i]*d[j] for L0 in L.values() for d,_ in L0)==int(i==j)*n//4
for j,k in ((0,1),(0,2),(1,2)):
    for w in atoms:
        if w[j]==w[k]:continue
        swap=list(w);swap[j],swap[k]=w[k],w[j]
        assert L[w]==L[tuple(swap)]
        assert all(t is None or t[-1]=="s" for _,t in L[w])

marks=dict(base["marks"])
for j,k in ((0,1),(0,2),(1,2)):
    marks["P",j,k]=([w[j]*w[k] for w in atoms],None,1)
seen={}; C=J0=0
for u,v0 in combinations_with_replacement(marks,2):
    U,x,nu=marks[u];V,y,nv=marks[v0]
    R=base["tab"](U,V);K=base["canon"](R)
    if u[0]==v0[0]=="P": value=int(u==v0)
    elif u[0]=="P" or v0[0]=="P":
        if u[0]=="P": _,j,k=u;z=y
        else: _,j,k=v0;z=x
        value=min((z[j],z[k]),key=lambda x0:S.sympify(x0).subs(p,base["q"](base["p0"])))
    else:value=base["cov"](u,v0,x,y)
    value=S.expand(value)
    uv=seen.setdefault(K,(u,v0,value))
    assert uv[2]==value,(u,v0,value,uv)
    if all(sum(a!=0 for a in col)==1 for col in zip(*R)): assert value==nu; C+=1
    if u!=v0 and all(sum(a!=0 for a in row)==1 for row in R): assert value==nv; C+=1
    if all(R[i][j]*16==sum(R[i])*sum(row[j] for row in R) for i,j in product(range(len(R)),range(len(R[0])))):
        assert value==0; J0+=1
print("FULL SIX PLUS TRIANGLE OF OVERLAPPING STANDALONE PARITIES", len(marks),len(marks)*(len(marks)+1)//2,len(seen),C,J0)
