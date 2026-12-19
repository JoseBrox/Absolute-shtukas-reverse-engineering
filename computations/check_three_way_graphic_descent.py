#!/usr/bin/env python3
"""Exact three-request graphic test on an actual highest triadic tag lane."""
from itertools import combinations, product
from math import gcd

edges=list(combinations(range(4),2))
def cycle(seq):
    v=[0]*6
    for a,b in zip(seq,seq[1:]+seq[:1]):
        v[edges.index(tuple(sorted((a,b))))]=1 if a<b else -1
    return sum(1<<j for j in range(6) if v[j]),tuple(v[3:])
cycles=[cycle(tuple(V)) for V in combinations(range(4),3)]
cycles += [cycle(t) for t in ((0,1,2,3),(0,1,3,2),(0,2,1,3))]
assert [v for _,v in cycles]==[
    (1,0,0),(0,1,0),(0,0,1),(1,-1,1),(1,0,1),(0,1,-1),(-1,1,0)]
def det(M):
    if len(M)==1:return M[0][0]
    return sum((-1)**j*x*det([row[:j]+row[j+1:] for row in M[1:]])
               for j,x in enumerate(M[0]))
def smith_profile(rows):
    r,d=0,1
    for k in range(1,min(3,len(rows))+1):
        m=gcd(*(det([[rows[i][j] for j in C] for i in I])
                for I in combinations(range(len(rows)),k)
                for C in combinations(range(3),k)))
        if not m: break
        r,d=k,m
    return r,d

G=[sum(1<<i for i,(V,_) in enumerate(cycles) if V&E==V) for E in range(64)]
P=[smith_profile([v for i,(_,v) in enumerate(cycles) if E>>i&1]) for E in range(128)]
assert all(d==1 for r,d in P if r<=2)
assert all(d in (1,2) for r,d in P)
assert [i for i,(r,d) in enumerate(P) if d==2]==[112]
hist={}
live=[]
for a,b,c in product(range(64),repeat=3):
    all_=G[a|b|c]; pair=G[a|b]|G[a|c]|G[b|c]
    r=P[all_][0]-P[pair][0]; d=P[pair][1]
    hist[r,d]=hist.get((r,d),0)+1
    if r:live.append((a,b,c,all_,pair))
    if d==2:assert {a,b,c}=={12,18,33}
assert hist=={(0,1):259954,(1,1):2184,(0,2):6}
# Rank over A agrees with each integer rank: all nonzero Smith
# invariants above are 1 or 2, both units in the actual O/3.
nested=0
for a,b,c,F,L in live:
    rk=P[L][0]
    for x,y,z,f,l in live:
        if x&a!=x or y&b!=y or z&c!=z:continue
        nested+=1
        assert P[L|f][0]==rk+1
assert nested==21444

# Exact actual lane witness. Work in A=F81[eps]/eps²; only
# 0 and eps with F3 coefficients are needed for this test.
def diff(a,b):return tuple((u-v)%3 for u,v in zip(a,b))
z=(0,0); eps=(0,1)
def marks(X,l,r):return (diff(l,X),diff(l,r),diff(r,X))
# Wire order: delta_L, eta, delta_R.
want=(z,z,eps)
for omit,values in enumerate(((z,eps,eps),(z,z,eps),(z,z,z))):
    got=marks(*values)
    assert all(got[j]==want[j] for j in range(3) if j!=omit)
assert diff(diff(want[0],want[1]),want[2])!=z
def degree(Vj,coeff_order): return 3*Vj+7*coeff_order
assert degree(8,2)==38 and degree(9,2)==41
caps=((39,40,41),(40,41,39),(41,39,40))
assert all(all(38<N<=41 for N in q) for q in caps)
print("262144 graphic request triples, 21444 nested two-lane phases and actual nilpotent triangle passed.")
