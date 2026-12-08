#!/usr/bin/env python3
"""Exact checks for CP-C03. Requires Python 3 and SymPy; no numerical regulators."""
from fractions import Fraction as Q
from math import comb, gcd, lcm, prod
import sympy as sp

q = sp.symbols('q')
counts = dict(cocycle=0, horizontal=0, jet=0, periodic=0, hasse=0,
              hypergeometric=0, depths=0, symbolic=0)
def qi(n, z):
    return sum(z**i for i in range(n))

def coeff(s, m, n, z):
    return Q(0) if n < 1 or n % m == 0 else Q(1, qi(n,z)**s)

for z in (1, 2, 3):
    for m in range(1, 7):
        for n in range(1, 13):
            d1, d2 = (coeff(s,m,n,z) for s in (1,2))
            assert (z**n-1)*d1 == (z-1)*(n%m != 0)
            assert (z**n-1)*d2 == (z-1)*d1
            # Central equation in the reflection chart after division by [m]^2.
            assert z**n*d2-(z-1)*z**n*d1+(z-1)**2 == d2+(z-1)**2*(n%m==0)
            counts['horizontal'] += 3
            for r in range(1, 7):
                for s in (1,2):
                    rhs = coeff(s,m,n,z)
                    if n%m==0:
                        rhs += coeff(s,r,n//m,z**m)/qi(m,z)**s
                    assert coeff(s,m*r,n,z)==rhs
                    counts['cocycle'] += 1

C=sp.Poly(1,q,domain=sp.ZZ)
for N in range(1,11):
    if N>1: C *= sp.Poly(sp.cyclotomic_poly(N,q),q,domain=sp.ZZ)
    assert C.eval(1)==lcm(*range(1,N+1))
    for n in range(1,N+1):
        assert C.rem(sp.Poly(qi(n,q),q,domain=sp.ZZ)).is_zero
        counts['jet']+=1
    for m in range(1,9):
        numerator=sp.Poly(qi(m,q)*C.as_expr().subs(q,q**m),q,domain=sp.ZZ)
        d,r=numerator.div(C)
        assert r.is_zero and d.eval(1)==m
        counts['jet']+=1

def periodic(s,p,k,z,t):
    mod=p**k
    val=sum(pow(t,n,mod)*pow(qi(n,z),-s,mod) for n in range(1,mod) if n%p)
    return val*pow(1-pow(t,mod,mod),-1,mod)%mod

for p in (2,3,5,7):
    for k in (1,2):
        for z in (1+p,1+2*p):
            for t in range(2*p+1):
                if t%p==1: continue
                for s in (1,2):
                    assert periodic(s,p,k,z,t)==periodic(s,p,k+1,z,t)%p**k
                    counts['periodic']+=1

A=lambda n: Q(comb(2*n,n)**2,16**n)
for n in range(1,257):
    assert 0<A(n)<=Q(1,n+1)
    counts['hypergeometric']+=1
for p in sp.primerange(3,44):
    p=int(p)
    for x in range(2,p):
        H=sum(comb(2*n,n)**2*pow(16,-n,p)*pow(1-x,n,p) for n in range(p))%p
        ap=-sum((0 if z*(z-1)*(z-x)%p==0 else (1 if pow(z*(z-1)*(z-x)%p,(p-1)//2,p)==1 else -1)) for z in range(p))
        assert (H==0)==(ap%p==0)
        counts['hasse']+=1

# Symbolic differential and horizontal tame-symbol calculation.
u,x=sp.symbols('u x'); a=1-u; P=u*a*(1-x*u)
vu=(-a*sp.diff(P,u)-2*P)/(P-a*a)
vx=-a*sp.diff(P,x)/(P-a*a)
gu=-2/(1-u)-2/u; gx=-1/(x-1)
assert sp.cancel(vu*gx-vx*gu)==-1/(x-1)
assert sp.rem(sp.expand((1-u)**2+u*u*(x-1)),x*u*u-2*u+1,u)==0
counts['symbolic']+=2
X,Y=sp.symbols('X Y')
# Pullback of v^2=u(1-u)(1-xu), with x=1-(1-X^2)(1-Y^2).
xx=1-(1-X*X)*(1-Y*Y); uu=X**-2; vv=(1-uu)*Y/X
assert sp.cancel(vv**2-uu*(1-uu)*(1-xx*uu))==0
assert sp.cancel(sp.diff(uu,X)/vv-2/((1-X*X)*Y))==0
counts['symbolic']+=2

def depth_check(a,b):
    c=a+b
    assert gcd(a,b)==1
    e=[int(v) for n in (a,b,c) for v in sp.factorint(n).values()]
    M=lcm(*e) if e else 1
    assert all(M%v==0 for v in e)
    assert gcd(*(M//v for v in e))==1  # primitive common saturation
    counts['depths']+=1

for a in range(1,51):
    for b in range(1,51):
        if gcd(a,b)==1: depth_check(a,b)
for k in range(2,17):
    depth_check(1,2**k); depth_check(1,2**k-1)
depth_check(2,3**10*109)
assert 2+3**10*109==23**5
for K in (11,23,43,97):
    pp=list(map(int,sp.primerange(3,K+1)))
    assert lcm(*pp)==prod(pp)
    counts['depths']+=1
print(counts)
print('total',sum(counts.values()))
