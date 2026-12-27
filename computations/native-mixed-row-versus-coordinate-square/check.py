#!/usr/bin/env python3
"""Exact coefficient controls, not a reconstruction of the native EX graph."""
from fractions import Fraction as Q
from math import gcd
from itertools import product

b3=(1,0,3)
ordered={(i,j):b3[i]*b3[j] for i,j in product(range(3),repeat=2)}
assert ordered[(0,2)] == ordered[(2,0)] == 3
assert sum(v*v for v in ordered.values()) == 100
assert sum(ordered[(i,i)]**2 for i in range(3)) == 82

# The original e1,e3 plane and determinant-one completion e3.
l=(b3[0],b3[2])
mu=(0,1)
assert l[0]*mu[1]-l[1]*mu[0]==1
def mul(v,w):
    return (v[0]*w[0],v[0]*w[1]+v[1]*w[0],v[1]*w[1])
rows=(mul(l,l),mul(l,mu),mul(mu,mu))
assert rows==((1,6,9),(0,1,3),(0,0,1))
axis=(1,0,9)
weights=(Q(1),Q(1,2),Q(1))
def bil(v,w):
    return sum(a*b*t for a,b,t in zip(v,w,weights))
assert bil(rows[0],rows[0])==100 and bil(axis,axis)==82
assert rows[0][1]/Q(2) == ordered[(0,2)]
assert Q(bil(rows[0],rows[0]),bil(axis,axis))==Q(50,41)
orthogonal=[]
for v in rows:
    y=tuple(Q(i) for i in v)
    for w in orthogonal:
        c=bil(y,w)/bil(w,w)
        y=tuple(a-c*b for a,b in zip(y,w))
    orthogonal.append(y)
assert [bil(v,v) for v in orthogonal] == [100,Q(1,2),Q(1,100)]
raw=tuple(ordered.values())
assert all(gcd(*a)==1 and max(map(abs,a))==9 for a in (raw,rows[0],axis))
print("Primitive coefficient maxima ordered/symmetric/axis: 9,9,9.")
print("Squared norms full/axis: 100,82; ratio 50/41; degree-two GS squares 100,1/2,1/100.")

controls=0
for h in range(1,10):
    cap=3**h
    got={a for a in range(cap) if (6*a)%cap == 0}
    assert got=={0,cap//3,2*cap//3}
    controls+=cap
assert controls==29523
print("Formal fresh pullback: 29523 residues at depths 1..9; last layer of length one.")

marked=0
for h, a, b in product(range(1,13),(1,2,4,5,7,8),(1,2,4,5,7,8)):
    cap=3**h
    ordered_mark=3*a*b%cap
    symmetric_mark=6*a*b%cap
    assert (ordered_mark!=0)==(symmetric_mark!=0)==(h>=2)
    assert symmetric_mark==2*ordered_mark%cap
    assert (axis[1]*a*b)%cap==0
    marked+=1
assert marked==432
print("432 marked coefficient controls: ordered 3 times, symmetric 6 times, axis zero.")
print("Controls only: no active Gram, native rank, or fresh EX solution computed.")
