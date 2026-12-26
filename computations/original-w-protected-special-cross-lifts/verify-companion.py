#!/usr/bin/env python3
"""Directed score guards and exact row/block algebra, not a native Hilbert model."""
from fractions import Fraction as Q
from itertools import product
from math import factorial
from random import Random
from sympy import Matrix,diag,eye

def atan_bounds(x,n=16):
    s=sum(((-1)**k)*x**(2*k+1)/(2*k+1) for k in range(n))
    t=s+((-1)**n)*x**(2*n+1)/(2*n+1)
    return min(s,t),max(s,t)
a,b=atan_bounds(Q(1,5)); c,d=atan_bounds(Q(1,239))
pi0,pi1=16*a-4*d,16*b-4*c
g0,g1=Q("0.39894"),Q("0.39895")
assert 2*pi1*g0*g0<1<2*pi0*g1*g1
def phi_bounds(x):
    terms=[((-1)**k)*x**(2*k+1)/(2**k*factorial(k)*(2*k+1)) for k in range(13)]
    u,v=sum(terms),sum(terms[:-1])
    return Q(1,2)+g0*min(u,v),Q(1,2)+g1*max(u,v)
for low,high,mass in ((".430",".431",Q(2,3)),(".674",".675",Q(3,4)),(".967",".968",Q(5,6))):
    assert phi_bounds(Q(low))[1]<mass<phi_bounds(Q(high))[0]

r=Q(1,192000000); eps=r/16384; w=r/8
tmin=Q(".967")-Q(1,96000)-r
tmax=Q(".968")-Q(1,96000)+r
cheapest=Q(".242")
assert Q(".674")-3*r-Q(".431")-3*r>cheapest
assert 2*(Q(".674")-3*r)>cheapest
assert 2*(Q("1.99")-tmax)>cheapest
assert Q(".81")-Q(".674")+4*r+eps<Q(".137")<cheapest
assert Q("1.2")-tmin+r+eps<Q(".234")<cheapest
assert w<cheapest and 2*r+2*eps<3*r<cheapest
assert Q(5,9)+Q(1,32)<Q(2,3)<Q(5,6)<Q(31,32)
assert -Q(1,2)+Q(1,128)<-Q(1,8)<Q(1,8)<Q(1,2)-Q(1,128)

def synth(k):
    A,B,C,D,E,F=k
    return A+B+C+E,2*A+C+D,C+3*E+F
tests=0
for u,x,v,p,h in product(range(-2,3),repeat=5):
    z=u+x+v
    k=(-3*u,v,6*u,p,-z-2*u,h+3*z)
    assert synth(k)==(-x,p,h)
    tests+=1
for A,B,x in product(range(-4,5),repeat=3):
    left=(A,0,-2*A,0,A-x,0)
    right=(0,B,0,0,-x-B,0)
    for k,target in ((left,-Q(A,3)),(right,Q(B))):
        assert synth(k)[:2]==(-x,0)
        E,C=k[4],k[2]
        assert -Q(C,3)-E-x==target
for C,E,F,h in product(range(-1,2),repeat=4):
    if C+3*E+F==h:
        assert Q(F-h,3)==-Q(C,3)-E
        # The terminal read acts linearly and kills C.
        assert Q(F-h+C,3)==-E
assert 54==9+36+9 and 2==1+1 and 63==54+9

rng=Random(280920)
for _ in range(18):
    A=Matrix(5,3,[rng.randrange(-3,4) for _ in range(15)])
    B=Matrix(5,2,[rng.randrange(-3,4) for _ in range(10)])
    U=A.row_join(B)
    assert U*U.T==A*A.T+B*B.T
    assert (2*eye(3)).row_join(diag(1,3,0))*(2*eye(3)).row_join(diag(1,3,0)).T==diag(5,13,4)
print('Original directed quantile brackets, six right-read margins, and common-thin/right-band insets checked.')
print('Exact signed same-output tuples:',tests,'; both nonsilent defect signs and the terminal-plus read checked.')
print('Eighteen exact ambient orthogonal-block Grams; no orthogonality assumed after least-lift restriction.')
print('No measured native singular floor, canonical count, or word-length-uniform full ratio is claimed.')
