#!/usr/bin/env python3
"""Exact scalar and triangular calibration checks for AP28U."""
from fractions import Fraction as Q
from itertools import product

def g(q,s,w=1):
    return 1+(s*s+(1+s)**2+(1+q*s)**2)/Q(w)

s=Q(-22,75)
az=9*g(3,s)+g(7,s)
assert az==Q(1282,75) and 36+8+(99+51)*s==0
alpha=g(7,Q(-8,51))
assert alpha==Q(89,51) and g(2,Q(-1,2))==Q(3,2)
eps=Q(1,4)
C=70*(1+eps**2)*az
assert C==Q(152558,120) and C>=alpha and C>=Q(3,2)*(1+eps**2)
# A real T-crop triangular model respecting T^2=T. No W claims.
for a,b in product(range(-4,5), repeat=2):
    sp=eps/(1+abs(a))
    sq=(1+abs(b)*sp)/eps
    def norm(u,x,z):
        return (sp*u)**2+x*x+(sq*z)**2
    for u,x,z in product((-1,0,1), repeat=3):
        t=(a*x,x,0)
        p=(u+b*z,0,0)
        w=(0,0,z)
        assert norm(*t)<= (1+eps**2)*norm(u,x,z)
        assert norm(*p)<= (1+eps**2)*norm(u,x,z)
        assert norm(*w)<=norm(u,x,z)
        assert norm(*t)+norm(*w)<= (1+eps**2)*norm(u,x,z)
# Exterior weight: no cancellation by redefining the target or prime map.
m=Q(1)
for j in range(2,257):
    m*=g(7,0,2**j)
    assert m<3
assert sum(Q(2,2**j) for j in range(2,257))==1-Q(1,2**255)
print("exact joint dual and calibrated constant",az,alpha,C)
print("checked 2187 rational triangular crop controls")
print("verified 255 coherent weighted exterior prefixes; analytic uniform cap is e")
print("scope: controls do not assert an unprovided physical realization")
