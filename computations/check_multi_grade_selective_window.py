#!/usr/bin/env python3
"""Replay adjoining absolute-grade chambers on all old carried pins."""
from functools import cache
from itertools import combinations, product
from pathlib import Path
from runpy import run_path
import sympy as sp

A=run_path(str(Path(__file__).with_name("check_tag_mixed_global_grade_record.py")))
tags,ids,reps,mn,S,p,q,a,f,base,width,left,right=(
    A[k] for k in ('tags','ids','reps','mn','S','p','q','a','f','base','width','left','right'))
absolute,range_,probe=(A[k] for k in ('absolute','range_','probe'))
bot=base-f-width
top=base+2*a-f
c1=base+16*q-a-f
c2=base-f
assert all(range_(v-u)[0]>0 for u,v in zip(
    (bot,left,c1,c2,right),(left,c1,c2,right,top)))

@cache
def admitted(z,inclusive):
    z=sp.expand(z)
    if not z: return inclusive
    lo,hi=range_(z)
    assert lo>0 or hi<0,(z,lo,hi)
    return lo>0

def arm(n): return {(n,0),(n,1)}

def read(g,l,t,inc):
    take={z for z,zg in g.items() if admitted(zg-t,inc)}
    pin=l if S in take and l not in take else None
    gone=set(g)-take-{S,pin}
    return S in take,frozenset(gone),pin

def expected(d,M,E,k,ph,region):
    s=d[0]
    n=mn(M,s)
    cross=frozenset(E) not in M
    label=dict(zip(E,ph))
    active=n in E
    lowfill=ph[0]!=ph[1]
    sel=s not in E and s!=k
    x=True
    zero=set()
    pin=None
    if region=='lower':
        if cross and sel and lowfill:
            if label[n]==1: zero.add((n,0))
            else: pin=(n,1)
    else:
        above=region=='upper'
        if cross and sel:
            j=next(z for z in E if z!=n)
            t=(n,0 if label[n]==1 else 1)
            if label[j]==1:
                pin=t
                if above and lowfill: zero|=arm(j)
            else: zero.add(t)
        if not cross and lowfill:
            if sel and region in ('middle2','upper'):
                x=False
                j=next(z for z in E if label[z]==1)
                if above: zero|=arm(j)
            elif active and region in ('middle1','middle2','upper'):
                if label[n]==1: zero.add((n,1))
                else: pin=(n,0)
    return x,frozenset(zero),pin

count=changed=0
for M in reps:
    for E in combinations(ids,2):
        for k in set(ids)-set(E):
            for ph in product((-1,1),repeat=2):
                for d in tags:
                    g,l=absolute(d,M,E,k,ph)
                    lo=expected(d,M,E,k,ph,'lower')
                    hi=expected(d,M,E,k,ph,'upper')
                    m0=expected(d,M,E,k,ph,'middle0')
                    m1=expected(d,M,E,k,ph,'middle1')
                    m2=expected(d,M,E,k,ph,'middle2')
                    assert read(g,l,bot,True)==(True,frozenset(),None)
                    assert read(g,l,bot,False)==read(g,l,left,True)==lo
                    assert read(g,l,left,False)==read(g,l,c1,True)==m0
                    assert read(g,l,c1,False)==read(g,l,c2,True)==m1
                    assert read(g,l,c2,False)==read(g,l,right,True)==m2
                    assert read(g,l,right,False)==read(g,l,top,True)==hi
                    if hi[0] and not read(g,l,top,False)[0]: changed+=1
                    count+=1
assert changed

rows=[S]+[(j,k) for j in (0,1,3) for k in (0,1)]
forms=[(True,frozenset(),None)]
forms += [(True,frozenset({(j,0)}),None) for j in (0,1,3)]
forms += [(True,frozenset(),(j,1)) for j in (0,1,3)]

def yes(h,F,n):
    x,Z,L=F
    return (x or not h[S]%n) and all(not h[j]%n for j in Z) and (
            L is None or not (h[L]-h[S])%n)

def projection(x,W): return tuple(v for j,v in zip(rows,x) if j in W)

def mask(s,bits,rows):
    return {z for z in rows if all(not b or (j in {s,z[0]})==(b==1) for j,b in enumerate(bits))}

W=[set(U) for U in {frozenset(mask(2,bits,rows)) for bits in product((-1,0,1),repeat=4)}]
assert len(W)==12
pool=list(product((0,1),repeat=len(rows)))
mods=[{v for v in pool if yes(dict(zip(rows,v)),F,2)} for F in forms]
for bits in product((0,1),repeat=len(forms)):
    F=[P for P,b in zip(mods,bits) if b]
    if not F: continue
    common=set.intersection(*F)
    for U in W:
        assert {projection(v,U) for v in common}==set.intersection(*(
            {projection(v,U) for v in P} for P in F))
assert len(mask(2,(0,0,1,0),rows))==7

for b,rank in [((1,0,0,0),78),((-1,0,0,0),90),((1,1,0,0),24),((1,-1,-1,-1),6)]:
    assert sum(len(mask(d[0],b,[S]+[(j,k) for j in ids if j!=d[0] for k in (0,1)]))
               for d in tags)==rank

def stage(s,n,b,outer,zc=None):
    if zc is None:
        M,E,k,eps=probe(s,n,b,outer)
    else:
        k=next(i for i in ids if i not in (s,n,zc))
        M,E,_,eps=probe(s,n,b,outer,k)
    return M,E,k,eps
@cache
def rec(d,P):
    g,l=absolute(d,*P)
    return read(g,l,top,True)

def inside(h,P,m):
    for d in tags:
        x,Z,L=rec(d,P)
        v={j:h.get((d,j),0)%m for j in Z|{S,L}}
        if not yes(v,(x,Z,L),m): return False
    return True

for s,m,j in product(ids,ids,ids):
    if len({s,m,j})!=3: continue
    k=next(i for i in ids if i not in (s,m,j))
    site=[d for d in tags if d[0]==s]
    x0,x1=site[:2]
    A1=stage(s,m,1,1,j)
    H1=stage(s,m,0,1)
    for mod in (2,4):
        diff={(x0,S):1,(x1,S):1,(x1,(k,0)):1}
        v={(d,(m,0)):-diff.get((d,S),0) for d in site}
        assert inside(v,A1,mod) and inside(
            {z:v.get(z,0)-diff.get(z,0) for z in set(v)|set(diff)},H1,mod)
        for side in (0,1):
            t=(j,side)
            B=stage(s,j,side,1,k if side else None)
            diff={(x0,t):1,(x1,S):1,(x1,(k,1)):1}
            v={}
            for d in site:
                v[d,S]=v[d,(m,1)]=diff.get((d,S),0)-diff.get((d,t),0)
                for b in (0,1):
                    v[d,(k,b)]=diff.get((d,(k,b)),0)
            assert inside(v,A1,mod) and inside(
                {z:v.get(z,0)-diff.get(z,0) for z in set(v)|set(diff)},B,mod)
            assert v[x0,(m,1)]%mod!=0
print(f"{count} absolute old profiles on both walls; exact lower literal ranks and upper displaced-pair controls verified.")

T=[(s,n,b) for s in ids for n in ids if n!=s for b in (0,1)]
for Fs in combinations(T,3):
    for i,j in combinations(ids,2):
        ports={(i,j,0),(i,j,1),(j,i,0),(j,i,1)}
        assert ports-set(Fs)
def lowprobe(s,n,b):
    return probe(s,n,b,-1 if b==0 else 1)
@cache
def lowrec(d,S0):
    g,l=absolute(d,*S0)
    return read(g,l,left,True)
def lowinside(h,F,n):
    for d in tags:
        x,Z,L=lowrec(d,F)
        v={j:h.get((d,j),0)%n for j in Z|{S,L}}
        if not yes(v,(x,Z,L),n): return False
    return True
def phys(d,t):
    return (d[0],) if t==S else tuple(sorted((d[0],t[0])))
def wordread(h,w,n):
    return sum(a for (d,t),a in h.items() if phys(d,t)==w)%n
for s,j,b in T:
    rest=[(s,j,1-b),(j,s,0),(j,s,1)]
    Fs=tuple(lowprobe(*t) for t in rest)
    F=lowprobe(s,j,b)
    site=[d for d in tags if d[0]==s]
    d0,d1=site[:2]
    d2=next(d for d in tags if d[0]==j)
    diff={(d0,(j,b)):1,(d2,(s,0)):-1,(d0,S):1,(d1,S):-1}
    v={(d,(j,b)):diff.get((d,(j,b)),0)-b*diff.get((d,S),0) for d in site}
    w=tuple(sorted((s,j)))
    for n in (2,4):
        assert wordread(diff,w,n)==wordread(diff,(s,),n)==0
        assert all(lowinside(v,P,n) for P in Fs)
        assert lowinside({z:v.get(z,0)-diff.get(z,0) for z in set(v)|set(diff)},F,n)
        assert wordread(v,w,n)==1 and wordread(v,(s,),n)==wordread(v,(j,),n)==0
print("Lower full physical-word sum: arity-three free ports and arity-four aggregate displacements verified.")

d=(0,1,2,3)
g0,l0=absolute(d,*stage(0,1,1,1,2))
R0=read(g0,l0,top,True)
pi=(0,2,1,3)
d1=tuple(pi[z] for z in d)
g1,l1=absolute(d1,*stage(0,2,1,1,1))
R1=read(g1,l1,top,True)
def perm(z):
    return S if z==S else (pi[z[0]],z[1])
x,Z,L=R0
assert R1==(x,frozenset(map(perm,Z)),perm(L))
def observed_rank(F,j):
    x,Z,L=F
    return sum(t not in Z and (t!=L or x) for t in arm(j))
assert observed_rank(R0,1)==observed_rank(R1,2)==2
assert observed_rank(R1,1)==0
print("Upper-clock true transported positive mask rank 2; frozen former positive mask rank 0.")
