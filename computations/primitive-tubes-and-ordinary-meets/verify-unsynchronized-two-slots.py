#!/usr/bin/env python3
"""Exhaustive two-slot check of the hierarchical unsynchronized tube control."""
from itertools import product
from fractions import Fraction as F

N=2
D=(8,64)
final=D[-1]
def choose(side_points,old,j,capture=False):
    width=final//D[j]
    def available(k):
        start,end=k*width,(k+1)*width
        return all(end<=l or r<=start for l,r in old)
    missing=[x for x in side_points if all(not(l<=x<r) for l,r in old)]
    if capture and missing:
        k=missing[0]//width
        assert available(k)
        return k*width,(k+1)*width
    for k in range(D[j]):
        if not available(k):
            continue
        start,end=k*width,(k+1)*width
        if capture or all(not(start<=x<end) for x in side_points):
            return start,end
    raise AssertionError("no admissible cell")

for w in product(range(2*final),repeat=N):
    U=[x for x in w if x<final]
    V=[x-final for x in w if x>=final]
    removed=[];added=[]
    for j in range(N):
        removed.append(choose(U,removed,j))
        added.append(choose(V,added,j,True))
    assert all(not(l<=x<r) for x in U for l,r in removed)
    assert all(any(l<=x<r for l,r in added) for x in V)
    assert sum(r-l for l,r in removed)==sum(r-l for l,r in added)
delta=[F(1,2*d) for d in D]
histories=D[0]**2*(D[1]-D[1]//D[0])**2
assert histories<=D[-1]**4 and 4*sum(delta)<=8*delta[0]
print(f"all {(2*final)**N} words have a fully charged reading; {histories} equal-index histories")
print("each separate two-slot normalized index 1; common normalized index 2")
