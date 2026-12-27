#!/usr/bin/env python3
"""Exact coefficient-only controls; this does not build the native EX carrier."""
from fractions import Fraction
from itertools import product
from math import gcd

def v3(n):
    assert n != 0
    k = 0
    while n % 3 == 0:
        k += 1
        n //= 3
    return k

def signed_v3(x):
    x = Fraction(x)
    return v3(x.numerator) - v3(x.denominator)

# Expand actual b2 coefficient copies. The other fixed unit factors do not change entries.
coordinate_checks = 0
for m in range(1, 7):
    points = tuple(product(range(3), repeat=m))
    w = tuple(1 for _ in points)
    a = 3**m
    j = points.index((1,)*m)
    assert w[j] == 1 and sum(t*t for t in w)==a
    normalized = tuple(Fraction(t,a) for t in w)
    assert sum(r*t for r,t in zip(normalized,w))==1
    assert sum(r*r for r in normalized)==Fraction(1,a)
    assert normalized[j] == Fraction(1,a)
    for k in range(m):
        for axis in (0,1):
            replacement = tuple(int(pt[k]==axis) for pt in points)
            assert replacement[j] == axis
            assert sum(t*x for t,x in zip(w,replacement)) == a//3
            assert sum(t*x for t,x in zip(normalized,replacement)) == Fraction(1,3)
            coordinate_checks += 1
assert coordinate_checks == 42
print("Literal b2 word powers: m=1..6; 42 one-filler tests; reverse-square 3^m.")

# Squared Euclidean norms and C_3/log(3), retaining the sign of the latter.
orders=0
for N in (20,27,64):
    m=N-2
    a=3**m
    def rank_one_controls(number_of_equal_nonzero_entries, entry):
        entry = Fraction(entry)
        return (number_of_equal_nonzero_entries * entry**2, -signed_v3(entry))
    assert rank_one_controls(a, 1) == (a,0)                       # insertion or raw transpose
    assert rank_one_controls(1, 1) == (1,0)                       # native selector
    assert rank_one_controls(a, Fraction(1,a)) == (Fraction(1,a),m)
    assert rank_one_controls(1, a) == (a*a,-m)                    # raw scalar composite
    for p in (1,2,4,5,7,8):
        assert (3*p)%9 and (3*a*p)%9==0
        assert p%3 and (3*p)%3==0                # normalized one-filler vs native
        for h in range(1,N+3):
            cap=3**h
            assert cap//gcd(cap,3*p)==3**max(h-1,0)
            assert cap//gcd(cap,3*a*p)==3**max(h-N+1,0)
            orders+=1
assert orders==702
print("Exact rank-one squared norms and C_3 signs: N=20,27,64.")
print("702 depth/order controls; first surviving caps 3^2 (native), 3^N (unnormalized reverse).")
print("Controls only: no active Gram, scored competitor realization, or native rank evaluated.")
