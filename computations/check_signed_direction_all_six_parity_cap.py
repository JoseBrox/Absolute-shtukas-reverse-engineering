#!/usr/bin/env python3
"""Exact support symmetrization and loss cap for all six signed-direction parities."""
from fractions import Fraction as Q
from itertools import product
import sympy as S
m,g,p,a=symbols=S.symbols("m g p a")
cap=4*m+(12-32*m)**2/(4*(15/g-16-64*m))
assert cap.subs({m:S.Rational(3,128),g:S.Rational(9,512)})==S.Rational(132,1003)
M=Q(3,128)
assert Q(1,4)-4*M>4*M
assert M/4+3*Q(1,64)/4==Q(9,512)
words=list(product((1,-1),repeat=4))
for i in range(4):
    for h in range(5):
        W={w for w in words if w.count(1)==h}
        V={next(iter(W))}
        while True:
            V1=set(V)
            for w in V:
                for j in range(4):
                    if i!=j and w[i]!=w[j]:
                        z=list(w); z[i],z[j]=z[j],z[i]
                        V1.add(tuple(z))
            if V1==V: break
            V=V1
        assert V==W and Q(sum(w[i] for w in W),len(W))==Q(h,2)-1
def lb(k,n=32):
    x=Q(k-1,k+1);s=2*sum(x**(2*j+1)/Q(2*j+1) for j in range(n))
    return s,s+2*x**(2*n+1)/((2*n+1)*(1-x*x))
l2,h2=lb(2);l3,h3=lb(3)
pL=1-Q(3,8)*h3/l2;pH=1-Q(3,8)*l3/h2
assert pL>Q(2006,4949)
gap=lambda p:(10-Q(132,1003))*p*p-4*p
assert 2*(10-Q(132,1003))*pL-4>0 and gap(pL)>Q(1219,1000000)
print("all six signed-direction parities: loss cap 132/1003, absolute gap > .001219")
