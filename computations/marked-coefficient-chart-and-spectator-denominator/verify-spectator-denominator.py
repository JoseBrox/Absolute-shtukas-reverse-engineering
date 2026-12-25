#!/usr/bin/env python3
"""CT arithmetic/metric controls, not evidence for the native BQ score admissions."""
from fractions import Fraction as Q
from itertools import product
from math import gcd
checks=0
for a,b,p,h in product((1,3,7),(1,3,7),(2,3,5,7),(1,2)):
    m=p**h
    # Matrices come from two separate graph coordinates of the form (z,3Jz).
    K={z for z in range(m) if 3*a*z%m==0}
    D={z for z in range(m) if 3*b*z%m==0}
    J={(z,w) for z,w in product(range(m),repeat=2) if 3*a*z%m==0 and 3*b*w%m==0}
    assert J==set(product(K,D))
    assert {z for z,w in J}==K
    assert len(K)==gcd(3*a,m) and len(D)==gcd(3*b,m)
    # Tor in A/(P+B) and A/(P+N) checked on codomain torsion with m acting.
    T_d={y for y in range(3*b) if m*y%(3*b)==0}
    T_k={x for x in range(3*a) if m*x%(3*a)==0}
    assert len(T_d)==len(D) and len(T_k)==len(K)
    assert {(z,w) for z,w in product(T_k,T_d) if z==0}=={(0,w) for w in T_d}
    assert len(T_k)*len(T_d)//len(T_d)==len(K)
    checks+=1
# Unsaturated D=3M: D/3D has 3 elements despite zero ambient residue.
assert len(set(x%9 for x in range(0,9,3)))==3
assert {x%3 for x in range(0,9,3)}=={0}
assert {(3*3*z)%9 for z in range(9)}=={0}
assert len({(3*3*z)%27 for z in range(27)})==3
# Fixed positive spectator Gram H=[[5,2],[2,3]], quotient along second coord.
q=Q(5)-Q(4,3)
assert q==Q(11,3)
for c in (-3,-1,1,7):
    for x in (-2,1,4):
        y=-Q(2,3)*x
        val=5*x*x+4*x*y+3*y*y
        assert val==q*x*x
        assert (5*(c*x)**2+4*(c*x)*(c*y)+3*(c*y)**2)/val==c*c
print(f"{checks} exact joint-graph Tor/cokernel and marked-grade controls.")
print("Unsaturated D differs from ambient residue; fixed spectator quotient norm cancels in coefficient ratio.")
