"""Finite actual labelled sensor moments and the joint CP391 coefficient read."""
from itertools import combinations, product
from fractions import Fraction as Q
import sympy as sp

zero,one,z=(0,0),(1,0),(0,1)
zt=(-1,-1)
T=(zero,one,z,zt)
labels=(one,z,zt,one)
def add(a,b):
    return (a[0]+b[0],a[1]+b[1])
def mul(a,b):
    x,y=a
    u,v=b
    return (x*u-y*v,x*v+y*u-y*v)
def scale(n,a):
    return (n*a[0],n*a[1])
def red(a,n):
    return tuple(c%n for c in a)
def A(x):
    return tuple(scale(-1,add(x[j],x[k])) for j,k in ((1,2),(0,2),(0,1)))
def sums(X):
    r=zero
    for a in X:
        r=add(r,a)
    return r
assert sums(labels)==sums(mul(w,w) for w in labels)==one
assert sums(labels[:3])==sums(mul(w,w) for w in labels[:3])==zero
Y={x:A(x) for x in product(T,repeat=3)}
for r,num in enumerate((16,40,58,64)):
    for F in combinations(range(3),r):
        profiles={tuple(red(y[i],4 if i in F else 2) for i in range(3)) for y in Y.values()}
        assert len(profiles)==num
for x,y in Y.items():
    c=sums(scale(2,a) for a in y)
    assert all(v%4==0 for v in c)
    C=tuple(v//4 for v in c)
    assert tuple(red(add(a,C),2) for a in y)==tuple(red(a,2) for a in x)
    for yr in Y.values():
        for i in range(3):
            if red(y[i],2)==red(yr[i],2):
                assert red(mul(y[i],y[i]),4)==red(mul(yr[i],yr[i]),4)
                for w in labels:
                    assert red(scale(2,mul(w,y[i])),4)==red(scale(2,mul(w,yr[i])),4)
y,yp=Y[(one,z,zt)],Y[(zero,zt,z)]
assert all(mul(a,a)==mul(b,b) for a,b in zip(y,yp))
assert any(red(scale(2,a),8)!=red(scale(2,b),8) for a,b in zip(y,yp))
for t in T[1:]:
    a,b=Y[(zero,zero,t)],Y[(t,t,zero)]
    assert a[:2]==b[:2] and a[2]!=b[2]
    assert red(a[2],2)==red(b[2],2)
a,d=Q(1,4),Q(1,2)
assert (2*a+d+2,a+3)==(3,Q(13,4))

Z,D=sp.symbols('Z D')
tags=tuple((8*j+3*k)%24 for j in (0,1,2,0) for k in (*range(8),0))
numeric=tuple(sorted(set(tags)))
assert len(tags)==36 and numeric==tuple(range(24))
phi=sp.Poly(sp.cyclotomic_poly(24,Z),Z)
def moments(S):
    return tuple(sp.Poly(sum(Z**((r*k)%24) for r in S),Z).rem(phi).as_expr() for k in range(3))
assert moments(tags)==(36,1,1) and moments(numeric)==(24,0,0)
for p,h in product((2,3,5),(1,2,3)):
    n=p**h
    seen={}
    for x in range(n):
        trace=(36*x%n,36*x*x%n,2*x%n)
        assert seen.setdefault(trace,2*x%n)==2*x%n
        assert (3*x-trace[-1])%n==x
    assert len(seen)==n//sp.gcd(n,2)
def vp2(n):
    n=abs(int(n))
    return (n & -n).bit_length()-1 if n else float('inf')
def gval(poly,d):
    f=sp.Poly(poly,Z,D).rem(sp.Poly(Z*Z+Z+1,Z,D))
    return min((v*d+vp2(c) for (j,v),c in f.terms()),default=float('inf'))
for kappa in (0,-2,1):
    v=[kappa*x+D*Z**j for x,j in product(range(2),range(3))]
    A0=sp.Matrix(3,6,lambda i,j:v[j]**i)
    for u,d in product((Q(1,4),Q(1)),(Q(1,2),Q(1),Q(3,2))):
        vals=[min(sum(I)*u+gval(A0.extract(I,J).det(),d)
                  for I in combinations(range(3),k) for J in combinations(range(6),k)) for k in (1,2,3)]
        m=min(d,vp2(kappa))
        assert vals==[0,u+m,3*u+d+2*m]
print("64 assignment profiles, typed dyadic carry, actual seed traces and 18 clustered Gauss minor cases.")
