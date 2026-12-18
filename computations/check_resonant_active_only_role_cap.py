#!/usr/bin/env python3
"""Exact numerical incompatibility for active-only half-rich resonance."""
from fractions import Fraction as Q
import sympy as S
mu=Q(234,10000)
trace=Q(1,2)-Q(64,3)*mu
assert trace==Q(8,10000)
# Exact bound on the transpose-compatible borrowed vector: copied=2,
# other minority y<=0 and third coordinate x unconstrained.
x,y=S.symbols("x y",real=True)
P=((2-x)**2+(2-y)**2+(x-y)**2)/3
assert S.expand(P-(2+S.Rational(2,3)*(x-1-y/2)**2-2*y+y*y/2))==0
upper=4*trace/2
lower=(4*(Q(192,10000)+Q(21,10000))-Q(1,16))/2
assert upper==Q(1,625) and lower==Q(227,20000)
assert lower-upper==Q(39,4000)
print("active-only resonant path/star impossible: trace cap 1/625 < count floor 227/20000")

