#!/usr/bin/env python3
"""Exact arithmetic for the unequal-site overlapping parity bound."""
from fractions import Fraction as Q
import sympy as S
m,nu,p,q,D=S.symbols("m nu p q D")
M=S.Rational(3,128)
N=S.Rational(5,256)
R=S.Rational(1,48)
delta=p*(5*p-2)
X=m*(2*p-8*q)**2+6*(2*p-8*q)*q+9*D
G=6*D-16*q*q
raw=S.expand(X-4*G)
assert raw==S.expand(4*m*p*p+(12-32*m)*p*q+(16+64*m)*q*q-15*D)
assert S.factor(S.diff(raw,m))==4*(p-4*q)**2
cap=4*m+(12-32*m)**2/(4*(15/nu-16-64*m))
boundary=(S.Rational(1,16)-2*nu+2*M)/3
assert cap.subs({m:M,nu:N})==S.Rational(204,1501)
h=S.factor(cap.subs(m,boundary))
assert S.factor(h-(8192*nu**2-640*nu+105)/(16*(128*nu**2-55*nu+45)))==0
assert S.factor(S.diff(h,nu)+15*(24576*nu**2-47360*nu+1535)/(16*(128*nu**2-55*nu+45)**2))==0
assert 1535-47360*R>0
assert 15/R-16-64*M>0
assert S.Rational(1,16)-2*N==M
assert M< S.Rational(1,8)  # each mixed half has rank fraction 1/4
def logbox(k,n=30):
    x=Q(k-1,k+1)
    s=2*sum(x**(2*j+1)/Q(2*j+1) for j in range(n))
    return s,s+2*x**(2*n+1)/((2*n+1)*(1-x*x))
l2,h2=logbox(2);l3,h3=logbox(3)
pL=1-Q(3,8)*h3/l2; pH=1-Q(3,8)*l3/h2
assert Q(4056,10000)<pL<pH<Q(4057,10000)
gain=lambda u:2*u*(5*u-2)-Q(204,1501)*u*u
assert pL>Q(3002,7403)
# derivative of gain is positive on the entropy box
assert (20-Q(408,1501))*pL-4>0
assert gain(pL)>Q(51,100000)
print("unequal-site overlap loss cap 204/1501; absolute gap > .00051")
