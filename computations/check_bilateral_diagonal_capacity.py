"""Exact algebra/rational checks for capacity, rarity and limit slopes."""
from fractions import Fraction as F
from check_asymmetric_hidden_phase import p,A,c
from check_tail_visible_phase import eps,sigp

assert eps[0]*F(2,3)/(sigp[1]**2+F(1,100)**2*F(2,3))>F(29,100)
assert F(64,100)**2*F(29,100)/(16*F(3,100))>F(24,100)
assert sigp[0]>F(64,100)
assert F(3,4)*A[0]+eps[0]>p[1]
assert F(7,10)*c[1]+eps[1]<p[0]
assert F(3,4)+2*eps[0]/A[1]>F(142,100)
assert F(9,10)*A[1]<F(3,4)*A[0]+eps[0]

# Rational Chebyshev example m=2, nodes 1,0,-1. Exact signed weights
# for evaluation at t>1 minus evaluation at the node 1.
for t in (F(101,100),F(6,5),F(3,2),F(2)):
    nodes=[F(1), F(0), F(-1)]
    weights=[]
    for j,x in enumerate(nodes):
        l=F(1)
        for k,y in enumerate(nodes):
            if j!=k:l*=(t-y)/(x-y)
        weights.append(l-int(j==0))
    assert sum(weights)==0 and all(w*(-1)**j>0 for j,w in enumerate(weights))
    assert sum(map(abs,weights))==2*t*t-2
print("Chebyshev capacity identity, fixed-cut rarity exponent and limiting slopes checked.")
