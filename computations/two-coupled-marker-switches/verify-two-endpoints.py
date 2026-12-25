#!/usr/bin/env python3
"""Exact finite checks for the no-common-sign BZ full-marker window.

The mathematical proof supplies the original W curve, the active strict
physical extractors, and the arbitrary named-source interpretation. This
only checks exact rational bounds and literal full coefficient synthesis.
"""
from fractions import Fraction as Q
from itertools import product
from math import gcd

d = Q(1,48_000_000)  # sigma = 1
g_min = Q(5,24)
curve_min = (3-Q(21,40)-Q(51,100))/(Q(68,100)+Q(3,20))
curve_max = (3-Q(49,100))/Q(65,100)
assert 2 < curve_min < curve_max < 4
assert 4*d*Q(2,5) < Q(1,48_000)
assert Q(5,2)+Q(67,1024) < 3
assert g_min-(5+Q(66,1024))*d > (Q(5,4)+Q(1,512))*d

def values_at(center, radius):
    return center-radius, center+radius

active = values_at(Q(37,4),Q(1,1024))
xi1 = values_at(Q(1,32),Q(1,1024))
xi2 = values_at(-Q(1,32),Q(1,1024))
omega = values_at(Q(0),Q(1,1024))
mixed_gaps, winning_slack = [], []
signs = ((-1,-1),(-1,1),(1,-1),(1,1))
for x in (-1,1):
    for e,f in signs:
        margins = [s+e*(y+x)+f*(z+x)-(10-o+Q(x,2))
                   for s,y,z,o in product(active,xi1,xi2,omega)]
        if e == f == x:
            assert min(margins) > 0
            winning_slack.append(min(margins))
        else:
            assert max(margins) < 0
        if e != f:
            mixed_gaps.append(-max(margins))
assert min(mixed_gaps) == Q(47,256)
assert min(winning_slack) == Q(191,256)
print("exact cutoff margins in units d: mixed exclusion 47/256, winning slack 191/256")

e1,e2,e3 = (1,0,0),(0,1,0),(0,0,1)
b1,b2,b3 = (1,2,0),(1,1,1),(1,0,3)
j,a,b,g = e1,e2,b2,b3
def mul(n,v):
    return tuple(n*x for x in v)
def add(*vs):
    return tuple(sum(xs) for xs in zip(*vs))
def pair(u,v):
    return tuple(x*y for x in u for y in v)

assert [v[1] for v in (b1,e1,b2,e2,b3,e3)] == [2,0,1,1,0,0]
assert [v[2] for v in (b1,e1,b2,e2,b3,e3)] == [0,0,1,0,3,1]
# Given the genuine strict frame cutoffs, test the exact integer extractor.
# pi/rho=1 means the appropriate actual projection fixes the original piece.
for v, pis, rhos, expected in (
    (b1,(1,),(0,1),1),(e1,(0,),(0,1),0),
    (b2,(0,1),(1,),0),(e2,(0,),(0,1),0),
    (b3,(0,1),(1,),0),(e3,(0,1),(0,),0),
):
    for pi,rho in product(pis,rhos):
        assert pi*(-3*v[0]+2*v[1]+rho*v[2]) == expected

# Use the literal unimodular basis j,a,b and fixed readout coordinates.
def to_basis(v):
    x,y,z = v
    return (x-z,y-z,z)
assert [to_basis(t) for t in (j,a,b,g)] == [(1,0,0),(0,1,0),(0,0,1),(-2,-3,3)]
def full_basis_tensor(u,v):
    return pair(to_basis(u),to_basis(v))
AA,AB,BA,BB = (full_basis_tensor(s,t) for s,t in ((a,a),(a,b),(b,a),(b,b)))
edge_ab = add(full_basis_tensor(a,g),mul(2,full_basis_tensor(a,j)))
edge_ba = add(full_basis_tensor(g,a),mul(2,full_basis_tensor(j,a)))
edge_bb = add(full_basis_tensor(g,b),mul(2,full_basis_tensor(j,b)),edge_ab)
assert [edge_ab,edge_ba,edge_bb] == [mul(3,add(K,mul(-1,AA))) for K in (AB,BA,BB)]
# All non-j internal nuisance blocks lie in the same 3 times zero-sum sublattice.
for s,t in product((j,a,b,g),repeat=2):
    if s in (j,g) or t in (j,g):
        q = full_basis_tensor(s,t)
        block = [q[i] for i in (4,5,7,8)]
        assert sum(block)==0 and all(z%3==0 for z in block)

def vp(n,p):
    s=0
    while n%p==0:
        n//=p
        s+=1
    return s

cases = [
    (-3,3),(3,3),(6,3),(6,12),(21,3),(15,45),
    (27,81),(105,210),(9,-27),(6,9),
]
num_cases = tested = retained = 0
for c1,c2 in cases:
    m1,m2 = (1,c1,c1),(1,c2,c2)
    n1 = add(mul(1-c1//3,e1),mul(c1//3,b3))
    n2 = add(mul(1-c2//3,e1),mul(c2//3,b3))
    assert m1 == add(mul(c1,b2),mul(1-c1,e1)) == add(mul(c1,e2),n1)
    assert m2 == add(mul(c2,b2),mul(1-c2,e1)) == add(mul(c2,e2),n2)
    target=pair(m1,m2)
    ordinary_common=add(pair(n1,n2),mul(c2,pair(n1,e2)),mul(c1,pair(e2,n2)))
    assert target == add(ordinary_common,mul(c1*c2,pair(e2,e2)))
    assert target[0]==1
    for p,h in product((2,3,5,7),range(1,5)):
        modulus=p**h
        count=0
        for z in range(modulus):
            need=c1*c2*z%modulus==0   # all-source scalar obstruction
            full_lower=all((x-y)*z%modulus==0 for x,y in zip(target,ordinary_common))
            internal=[v*z%modulus for i,v in enumerate(full_basis_tensor(m1,m2)) if i in (4,5,7,8)]
            literal_submodule_test=sum(internal)%modulus==0 and all(v%gcd(3,modulus)==0 for v in internal)
            assert need==full_lower==literal_submodule_test
            count+=need
        assert count==p**min(h,vp(c1,p)+vp(c2,p))
        if (c1,c2,p)==(3,3,3):
            assert count==3**min(h,2)
        num_cases+=1
        tested+=modulus
        retained+=count
print(f"marker pairs={len(cases)}; prime-depth cases={num_cases}; residues={tested}; retained={retained}")
print("exact no-common-sign additive divisor clock: PASS")
