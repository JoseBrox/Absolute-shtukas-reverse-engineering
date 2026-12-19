#!/usr/bin/env python3
"""Verify one absolute cutoff on all of the actual 168-row active pins."""
from functools import cache
from itertools import combinations, product
from pathlib import Path
from runpy import run_path
import sympy as sp

A=run_path(str(Path(__file__).with_name("check_rotating_quarter_common_record.py")))
D=A['D']
B=D['B']
placed,one,phase,ids,reps,mn,tags,S=(A[k] for k in (
    'placed','one','phase','ids','reps','mn','tags','S'))
p,q,a=(A[k] for k in ('p','q','a'))
f=sp.Symbol('fill')
pL,pH,aL,aH,bL,bH=(B[k] for k in ('pL','pH','aL','aH','bL','bH'))
qL=B['s']*aL+B['t']*bL
qH=B['s']*aH+B['t']*bH
from fractions import Fraction as Q
assert pL>Q(2,5) and 2*pH+aH<2 and aL>8*qH and qL>0
assert 2*pH-4*pH*pH-12*(B['s']*aH*aH+B['t']*bH*bH)>Q(1,9)
assert 2*pL-4*pL*pL<Q(4,25)
bounds={p:(pL,pH),q:(qL,qH),a:(aL,aH),f:(Q(1,3),Q(2,5))}
lam=p+4*q
base=-2*lam-1
width=2*p-8*q+a
clock=base-f
left=base+f-width
right=base+8*q-f

@cache
def range_(x):
    x=sp.expand(x)
    g=x.subs({v:0 for v in bounds})
    L=H=g
    for v,(lo,hi) in bounds.items():
        c=x.coeff(v)
        assert not c.free_symbols
        L+=min(c*lo,c*hi)
        H+=max(c*lo,c*hi)
    return L,H

@cache
def part(x):
    L,H=range_(x)
    assert L>=0 or H<0,(x,L,H)
    return L>=0

def absolute(d,M,E,k,eps):
    g,l=placed(d,M,E,k,eps)
    s=d[0]
    baseline=lam*sum(1 if j==s else -1 for j in E)+(1 if s==k else -1)+eps[0]*eps[1]*f
    return {t:sp.expand(z+baseline) for t,z in g.items()},l

@cache
def at(d,M,E,k,eps):
    g,l=absolute(d,M,E,k,eps)
    T=frozenset(t for t,x in g.items() if part(x-clock))
    assert S in T
    return T-{S},l if l not in T else None

@cache
def probe(s,n,side,outer,carry=None):
    j,k=(v for v in ids if v not in (s,n))
    if carry==j:
        j,k=k,j
    E=tuple(sorted((n,j)))
    moved=1 if side==0 else -1
    eps=tuple(moved if u==n else outer for u in E)
    return one((s,n,j,k),n),E,k,eps

probes=left_hits=right_hits=0
for s,n,side,outer in product(ids,ids,(0,1),(-1,1)):
    if s==n: continue
    for carry in set(ids)-{s,n}:
        M,E,k,eps=probe(s,n,side,outer,carry)
        for d in tags:
            g,l=absolute(d,M,E,k,eps)
            T,P=at(d,M,E,k,eps)
            missing={(n,side)} if d[0]==s else set()
            assert set(g)-{S}-set(T)==missing
            assert P==((n,side) if d[0]==s and outer==1 else None)
            for t,v in g.items():
                if t in missing:
                    assert range_(left-v)[0]>=0
                    left_hits+=int(sp.expand(left-v)==0)
                else:
                    assert range_(v-right)[0]>=0
                    right_hits+=int(sp.expand(v-right)==0)
            probes+=1
assert left_hits and right_hits

full=0
for M in reps:
    for E in combinations(ids,2):
        for k in set(ids)-set(E):
            for eps in product((-1,1),repeat=2):
                typ={}
                for d in tags:
                    T,P=at(d,M,E,k,eps)
                    s=d[0]
                    allT={(j,b) for j in ids if j!=s for b in (0,1)}
                    missing=allT-set(T)
                    assert len(missing)<=1 and all(j==mn(M,s) for j,b in missing)
                    assert P is None or P in missing
                    if s in typ: assert typ[s]==(T,P)
                    typ[s]=T,P
                    full+=1

rows=[(d,t) for d in tags for t in (S,*[(j,b) for j in ids if j!=d[0] for b in (0,1)])]
d0,d1=[d for d in tags if d[0]==0][:2]
u=(1,0)
def contains(coeff,flags,m):
    for d in tags:
        T,P=at(d,*flags)
        x=coeff.get((d,S),0)
        for key in ((j,b) for j in ids if j!=d[0] for b in (0,1)):
            if key not in T and (coeff.get((d,key),0)-(x if key==P else 0))%m:
                return False
    return True
for m in (2,3,4,6):
    k={(d0,u):1,(d1,u):-1,(tags[-1],(0,0)):1}
    v={(d0,u):1,(d1,u):-1,(d0,S):1,(d1,S):-1}
    g={z:(v.get(z,0)-k.get(z,0))%m for z in rows}
    F,G=probe(0,1,0,1),probe(0,1,0,-1)
    assert contains(v,F,m) and contains(g,G,m)
    assert v[d0,S]%m!=0 and (v[d0,S]+v[d1,S])%m==0
    assert all(contains({(d,S):1,(d,u):1},F,m) for d in (d0,d1))
    assert not contains({(d0,S):1,(d0,u):1},G,m)
def agg(z):
    return {(s,t):sum(v for (d,u),v in z.items() if d[0]==s and u==t)
            for s in ids for t in (S,*[(j,b) for j in ids if j!=s for b in (0,1)])}
assert not any(agg({(d0,u):1,(d1,u):-1}).values())
print(f"{probes} selective tagged probes, {full} common-clock profiles, sharp window endpoints and tag-mixed witnesses passed.")
