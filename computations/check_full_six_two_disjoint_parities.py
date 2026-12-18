#!/usr/bin/env python3
"""Exact 209-mark literal full-six star with two disjoint standalone parities."""
from fractions import Fraction as Q
from itertools import product,combinations,combinations_with_replacement
from pathlib import Path
import runpy
import sympy as S
base=runpy.run_path(Path(__file__).with_name("check_two_orientations_literal_all_six.py"))
s,t=base["s"],base["t"]; n=60000; atoms=base["atoms"]; I=base["I"]
p,a,b=base["p"],base["a"],base["b"]; q=base["q0"]
lo,hi=base["box"][p];al,ah=base["box"][a];bl,bh=base["box"][b]
ql=s*al+t*bl; qh=s*ah+t*bh
assert 2*lo+8*ql-2*max(ah,bh)>0
assert 2-2*hi-8*qh+2*min(al,bl)>0
L={w:[] for w in atoms};D0=(0,)*12; blank=(D0,None)
def word(j,k,v,s0,t0):
    # sites j,k are mover pair, v=(their tested signs); other sites have s0,t0.
    w=[0]*4
    w[j],w[k]=v
    for i,z in zip((i for i in range(4) if i not in (j,k)),(s0,t0)):
        w[i]=z
    return tuple(w)
for j,k in ((0,1),(2,3)):
    for other in (-1,1):
        frac=Q(2 if other==-1 else 1,3)
        target=word(j,k,(1,1),other,other)
        for i,source_v in ((j,(-1,1)),(k,(1,-1))):
            source=word(j,k,source_v,other,other)
            # Schedules are mirrored by positional minority label and selector.
            for minor,m in enumerate(h for h in range(4) if h!=i):
                d=tuple(2*(1-2*int(h==m)) if k0==i else 0 for k0,h in I)
                for arm,r,mass in [("ordinary",r,s/24) for r in product((-1,1),repeat=3)]+[("rich",None,t/3)]:
                    nr=n*frac*mass
                    assert nr==int(nr); nr=int(nr)
                    L[source]+=[(D0,(arm,minor,r,"source"))]*nr
                    L[target]+=[(d,(arm,minor,r,"target"))]*nr+[(tuple(-x for x in d),(arm,minor,r,"target"))]*nr

double=[w for w in atoms if w[0]!=w[1] and w[2]!=w[3]]
singly=[w for w in atoms if w[0]!=w[1] and w[2]==w[3]==1]
def fill(words,d,nr):
    assert nr% (2*len(words))==0
    q=nr//(2*len(words))
    for w in words:
        L[w]+=[(d,None)]*q+[(tuple(-x for x in d),None)]*q
for i in range(4):
    fill(double,tuple(int(i==h) for h,k in I),int(8*(s+t)*n/3))
for k in range(12):
    fill(double if k==0 else singly,tuple(int(j==k) for j in range(12)),int(n*(Q(1,4)-Q(32,3)*(s+t))))
for w,A in L.items():
    assert len(A)<=n//16
    A.extend([blank]*(n//16-len(A)))
    assert all(sum(d[i] for d,_ in A)==0 for i in range(12))
for i,j in product(range(12),repeat=2):
    assert sum(d[i]*d[j] for L0 in L.values() for d,_ in L0)==int(i==j)*n//4
for j,k in ((0,1),(2,3)):
    for w in atoms:
        if w[j]!=w[k]:
            swap=list(w);swap[j],swap[k]=w[k],w[j]
            assert L[w]==L[tuple(swap)]
            assert all(t is None or t[-1]=="source" for _,t in L[w])

marks=dict(base["marks"])
for j,k in ((0,1),(2,3)):
    marks["P",j,k]=([w[j]*w[k] for w in atoms],None,1)
seen={}; C=J=0
for u,v in combinations_with_replacement(marks,2):
    U,x,nu=marks[u];V,y,nv=marks[v]
    R=base["tab"](U,V);K=base["canon"](R)
    if u[0]==v[0]=="P": value=int(u==v)
    elif u[0]=="P" or v[0]=="P":
        if u[0]=="P": _,j,k=u;z=y
        else: _,j,k=v;z=x
        value=min((z[j],z[k]),key=lambda x0:S.sympify(x0).subs(p,base["q"](base["p0"])))
    else:value=base["cov"](u,v,x,y)
    value=S.expand(value)
    uv=seen.setdefault(K,(u,v,value))
    assert uv[2]==value,(u,v,value,uv)
    if all(sum(a!=0 for a in col)==1 for col in zip(*R)): assert value==nu; C+=1
    if u!=v and all(sum(a!=0 for a in row)==1 for row in R): assert value==nv; C+=1
    if all(R[i][j]*16==sum(R[i])*sum(row[j] for row in R) for i,j in product(range(len(R)),range(len(R[0])))):
        assert value==0; J+=1
print("FULL SIX PLUS BOTH DISJOINT PARITIES", len(marks),len(marks)*(len(marks)+1)//2,len(seen),C,J)
