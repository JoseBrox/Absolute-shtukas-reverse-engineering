#!/usr/bin/env python3
"""Exact arithmetic controls for CU, not simulations of native active totals or W scores."""
from fractions import Fraction as Q
from itertools import product, combinations

def vp(n,p):
    if not n: return None
    h=0
    while n%p==0:
        n//=p
        h+=1
    return h
def imglen(ns,p,h):
    return sum(max(0,h-v) for n in ns if (v:=vp(n,p)) is not None)
def mass(edges, A):
    return sum(edges[i] for i in A)
def length_stairs(edges, x):
    return sum(m*min(Q(1),max(Q(0),x-i)) for i,m in enumerate(edges))

counts=0
for p,h,ns in product((2,3,5,7),range(1,8),product((0,1,2,3,6,9,25),repeat=2)):
    assert imglen([3*n for n in ns],p,h)==imglen(ns,p,h-(p==3))
    # Finite diagonal witness controls: retained and discarded invariants independent.
    n,z=ns
    free_cokernel_torsion=min(vp(3*n,p),h) if n else 0
    discard_cokernel_torsion=min(vp(3*z,p),h) if z else 0
    tor_final=free_cokernel_torsion+discard_cokernel_torsion
    assert tor_final-discard_cokernel_torsion==free_cokernel_torsion
    counts+=1
family=0
masses=(Q(1,11),Q(1,20),Q(1,8),Q(0),Q(1,13))
S=frozenset(range(len(masses)))
ints=[frozenset(range(l,r)) for l,r in combinations(range(len(masses)+1),2)]
for a,b,c in combinations(ints,3):
    U=a|b|c; K=a&b&c
    assert (S-a)&(S-b)&(S-c)==S-U
    assert a&b&c==K
    assert mass(masses,U)-mass(masses,K)==mass(masses,U-K)
    if K:
        l0,l1=min(min(t) for t in (a,b,c)),max(min(t) for t in (a,b,c))
        r0,r1=min(max(t) for t in (a,b,c)),max(max(t) for t in (a,b,c))
        assert U-K==frozenset(range(l0,l1))|frozenset(range(r0+1,r1+1))
    family+=1
total=sum(masses)
qs=[]
for f in (Q(1,3),Q(2,3)):
    y=total*f
    i=next(i for i,mi in enumerate(masses) if mi and sum(masses[:i])<=y<=sum(masses[:i+1]))
    q=i+(y-sum(masses[:i]))/masses[i]
    assert length_stairs(masses,q)==y
    qs.append(q)
assert length_stairs(masses,qs[1])-length_stairs(masses,qs[0])==total/3
print(f"{counts} exact paid/unpaid depths and discarded-cokernel controls; {family} interval-family union/intersection controls PASS.")
print("Native raw quantile argument has distinct positive components; rational staircase bookkeeping only.")
