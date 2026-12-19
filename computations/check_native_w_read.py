#!/usr/bin/env python3
"""Exact placed CP361 w controls on actual CP274/291 word lanes.

The seven labels below mark an ordered selection of CP274 neutral rows;
not a new tensor carrier and not an inherited degree label.
"""
from fractions import Fraction as Q
from itertools import permutations, product
from math import comb, factorial
from collections import deque

n=240000
ordinary=Q(192,10000)*n/8; rich=Q(42,10000)*n/8
c=Q(8,3)*(Q(192,10000)+Q(42,10000))*n/16
s=n*(Q(1,4)-Q(32,3)*(Q(192,10000)+Q(42,10000)))/16
occupied=int(8*(ordinary+rich)+4*c+12*s)
assert occupied==9432 and n//16-occupied==5568
row=tuple(range(occupied,occupied+7)) # order from this explicitly marked roster
words=tuple(range(16)); one=(1,2,4,8); anchored={0,*one}
unit=lambda j:tuple(int(i==j) for i in words)
flips=tuple(i+j for i in one for j in one if i<j)
edges=tuple((u,u^f) for f in flips for u in words if u<(u^f))
assert len(edges)==48 and len(set(edges))==48
pinnames=(0,1)
def observe(v):return tuple(v[u]+v[w] for u,w in edges)+tuple(v[w] for w in pinnames)
# Integral inverse on valid CP291 outputs using a spanning tree per parity.
def recover(obs):
    out={u:x for u,x in zip(pinnames,obs[-2:])}
    q=deque(pinnames)
    while q:
        u=q.popleft()
        for k,(a,b) in enumerate(edges):
            if a==u or b==u:
                w=b if a==u else a
                if w not in out:
                    out[w]=obs[k]-out[u];q.append(w)
    return tuple(out[j] for j in words)
assert all(recover(observe(unit(j)))==unit(j) for j in words)

pair_basis=((0,1,0,0),(0,0,1,0),(0,-1,-1,0))
def pair_column(u,I):
    if u==0:return (1,0,0,0)
    if u==3:return (0,0,0,1)
    return pair_basis[I[u-1]]
def action(v,a,b,sw):
    z=[0]*16
    for u,c in enumerate(v):
        for x,t in enumerate(pair_column(u%4,a)):
            for y,d in enumerate(pair_column(u//4,b)):
                z[y+4*x if sw else x+4*y]+=c*t*d
    return tuple(z)
def support(v):return {j for j,x in enumerate(v) if x}
G=tuple(product(tuple(permutations(range(3))),tuple(permutations(range(3))),range(2)))
def ret(v,J):
    assert support(v)<=anchored
    z=list(v)
    for i in one:
        if not i&J:z[0]+=z[i];z[i]=0
    return tuple(z)
def fix(v,mask,pat):
    return tuple(t if j&mask==pat else 0 for j,t in enumerate(v))
def mod(x,m):
    x=Q(x)
    return x.numerator*pow(x.denominator,-1,m)%m
def dp(v,m):
    return tuple(comb(j,m)*v[j-m] if j>=m else 0 for j in range(7))

# The actual CP291 word operators never mix the explicitly selected old
# row labels. Split M/J preserves their exact coefficients, not only ranks.
closure=[]
for g in G:
    for j in anchored:
        y=action(unit(j),*g)
        assert support(y)<=anchored and recover(observe(y))==y
    closure.append(action(unit(1),*g))
assert all(unit(j) in closure for j in one)
assert ret(unit(1),0)==unit(0)
assert all(ret(ret(unit(i),J),K)==ret(unit(i),J&K) for i in anchored for J,K in product(words,repeat=2))
# Binomial coefficient action on the old chosen rows.
for i,a,b in product(range(7),repeat=3):
    v=tuple(int(j==i) for j in range(7))
    out=dp(dp(v,b),a)
    assert out==tuple(comb(a+b,a)*t for t in dp(v,a+b))
assert len(row)==len(set(row))==7

w={2:Q(-2,5),4:Q(-2,125),6:Q(-52,9375)}
C=[w.get(j,Q(0)) for j in range(7)]
D=[factorial(j)*c for j,c in enumerate(C)]
assert [mod(c,8) for c in C]==[0,0,6,0,6,0,4]
assert [mod(d,9) for d in D]==[0,0,1,0,3,0,6]
assert mod(D[6],128)==64 and mod(3*C[6],3)==1
for p,depth in ((2,7),(3,2)):
    q=p**depth
    for n,r in enumerate(row):
        v=tuple(D[n]*t for t in unit(1))
        assert tuple(mod(t,q) for t in recover(observe(v)))==tuple(mod(t,q) for t in v)
        for g in G:
            out=action(v,*g)
            assert tuple(mod(t,q) for t in recover(observe(out)))==tuple(mod(t,q) for t in out)

# Intersect the actual retained color-12 plus-graph rows with fractional
# degree-six repair. A polar vector admits a lift in the exact kernel iff
# opposite polar values occur on each color pair. (The disjoint pair system
# makes this both necessary and sufficient.)
color=tuple((u,u^3) for u in words if u<(u^3))
def residues(active,rows):
    data=set()
    for x in product(range(3),repeat=len(active)):
        z=dict(zip(active,x))
        if all((z.get(i,0)+z.get(j,0))%3==0 for i,j in rows):
            data.add(tuple(z.get(j,0) for j in words))
    return data
assert len(residues(tuple(sorted(anchored)),((1,2),)))==3**4
assert len(residues(tuple(sorted(anchored)),color))==3
for bit in (4,8):
    for spectator in (0,bit):
        old_rows=tuple((i,j) for i,j in color if i&bit==spectator)
        assert all(j&bit==spectator for i,j in old_rows)
        active=tuple(sorted(j for j in anchored if j&bit==spectator))
        cut=residues(active,old_rows)
        full=residues(tuple(sorted(anchored)),color)
        assert cut=={fix(v,bit,spectator) for v in full}
        assert len(cut)==(3 if spectator==0 else 1)

print('CP274 neutral roster: 5,568 existing labels; seven explicitly selected.')
print('CP291 split actual plus-graph reads and all 72 word actions; CP360 anchored port compositions.')
print('Exact degree-six ordinary/divided marks at 2 & 3; 5-word minimal polar closure.')
print('Old color-12 exact restriction: one polar line, retained on both specified plus spectator sheets only.')
