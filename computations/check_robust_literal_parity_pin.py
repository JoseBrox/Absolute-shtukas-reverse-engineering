#!/usr/bin/env python3
"""Rational bound and integer Grassmann repair checks."""
from fractions import Fraction as Q
from itertools import product
eps=Q(1,10**20)
a=Q(9,4)*Q(1,10**10)
b=10*eps+(6*Q(16,5)+4*Q(9,4))*Q(1,10**10)
margin=Q(1,5100)-a-eps
assert margin>0 and margin**2>b
for r in range(1,40):
    m=2*r; n=4*r
    for a0,e0 in product(range(r+1),repeat=2):
        keep=m-e0-max(0,r-a0-e0)
        missed=m-keep
        assert missed<=r-a0+e0
        assert Q(8,n)*missed<=2*Q(4,n)*(r-a0+e0)
print("finite rank repair constants and literal parity pin tolerance 10^-20 checked")
