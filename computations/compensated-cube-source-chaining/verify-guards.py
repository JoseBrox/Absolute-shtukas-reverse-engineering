#!/usr/bin/env python3
"""Native single-block cylinder guard and a separate conditional-drift control."""
from itertools import product
from math import comb
from fractions import Fraction as F

# H23 center; on an actual positive-width upper-axis strip only 1− is
# 3-paid. Original columns 3e1,e2,b3; arithmetic basis b3,e2,e3.
original=((3,0,0),(0,1,0),(1,0,3))
transformed=((3,0,-9),(0,1,0),(1,0,0))
for col,(u,v,w) in zip(original,transformed):
    assert col==(u,v,3*u+w)
# Retain b3,e2 and original 3e1−3b3=-9e3; a unimodular column move.
assert all(transformed[0][i]-3*transformed[2][i]==(0,0,-9)[i] for i in range(3))
right_width=F(5,6)-F(3,4)
left_width=F(408-400,480)
assert right_width*left_width==F(1,720)
exp=(0,0,2)
h=3
product_length=sum(max(0,h-(i+j)) for i,j in product(exp,repeat=2))
fresh_cylinder_length=sum(max(0,h-max(i,j)) for i,j in product(exp,repeat=2))
assert product_length==16 and fresh_cylinder_length==17
assert max(0,h-(2+2))==0<max(0,h-max(2,2))==1
print("W native H23: exponent-4 product axis disappears mod 27; factor cylinders retain one digit")

# This is NOT a native W datum. It isolates why an integrated mean is
# not enough to discard multiscale drift in a shared-component mixture.
for N in (2,4,8,16,32):
    same_component_tail=F(N,2)
    false_independent_tail=sum(F(comb(N,k),2**N)*max(0,2*k-N)
                               for k in range(N+1))
    assert 0<false_independent_tail<same_component_tail
    assert false_independent_tail**2<=F(N,4)
print("distinct logical control: shared component has N/2 tail despite zero integrated drift")
