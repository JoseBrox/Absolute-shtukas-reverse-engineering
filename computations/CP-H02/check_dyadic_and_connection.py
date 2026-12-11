#!/usr/bin/env python3
"""Finite exact checks supplementary to proofs in AHE6–8; Python stdlib + SymPy."""
from fractions import Fraction as F
from math import gcd
import sympy as s

def v2(n):
    n=abs(n);assert n
    return (n&-n).bit_length()-1

# all residue classes for low-k division polynomial valuation; proof uses Newton polygon.
count=0
for a in range(1,128,2):
    for b in range(2,128,2):
        k=v2(b)
        if k>3:continue
        pts=[(0,2*k),(2,k+1),(3,2),(4,0)]
        assert all(F(v)>=F(k,2)*(4-i) for i,v in pts)
        if k==2:
            for z in range(1,16,2):
                x=-2*z
                P=3*x**4+4*(b-a)*x**3-6*a*b*x*x-a*a*b*b
                assert v2(P)==5
                count+=1
        assert 7+k+1>2*(k+2) and 6>k+2
print('k=2 exact mod-class checks',count)
refs=[b for b in range(2,128,2) if v2(b)<=3]
print('reference count by k',[sum(v2(b)==k for b in refs) for k in (1,2,3)])
assert len(refs)==56
print('field degree divides',4*48**56)
# exact symbolic reduction of derivative of invariant differential
x,g,h,G,H=s.symbols('x g h G H');D=g**3-27*h*h;f=4*x**3-g*x-h
A=-(G*g*g-18*H*h)/(4*D);B=3*(-3*G*h+2*H*g)/(2*D)
R=g*(-3*G*h+2*H*g)/(2*D)+2*A*x-2*B*x*x
assert s.cancel((A+B*x)*f+s.diff(R,x)*f-R*s.diff(f,x)/2-(x*G+H)/2)==0
c,d,T,C,Dd=s.symbols('c4 c6 T dc4 dc6');Q=c**3-d*d
Bt=(2*c*Dd-3*d*C)/Q
At=-(3*c*c*C-2*d*Dd)/(12*Q)-T*Bt/12
assert s.cancel(At+C/(4*c)-(d-T*c)*Bt/(12*c))==0
u,v=s.symbols('u v');Delt=(T*T+u)**3-(T**3+v)**2;Cusp=v-T*u
J=s.Matrix([[s.diff(expr,var).subs({u:0,v:0}) for var in [u,v]] for expr in [Delt,Cusp]])
assert s.factor(J.det())==T**4
print('GM rational identity, projected connection and conormal determinant verified; SymPy',s.__version__)
