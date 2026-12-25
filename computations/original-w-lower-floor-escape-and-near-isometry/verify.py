#!/usr/bin/env python3
"""EY exact linear controls; no native W metric or tightness is inferred."""
from fractions import Fraction as F
from itertools import product
from math import isqrt

def dot(a,b): return sum(x*y for x,y in zip(a,b))
def plus(a,b): return [x+y for x,y in zip(a,b)]
def scale(k,a): return [k*x for x in a]
def t(A): return [list(z) for z in zip(*A)]
def mv(A,x): return [dot(row,x) for row in A]
def mm(A,B): return [[dot(a,b) for b in t(B)] for a in A]
def aplus(A,B): return [plus(a,b) for a,b in zip(A,B)]
def ascale(k,A): return [scale(k,a) for a in A]
def ident(n): return [[F(i==j) for j in range(n)] for i in range(n)]
def norm2(x): return dot(x,x)
def proj(x,v): return scale(dot(x,v)/norm2(v),v)
def ivsqrt(x):
    assert x>=0
    M=10**14
    r=isqrt((x.numerator*M*M)//x.denominator)
    return F(r,M), F(r+1,M)
def hi(x): return ivsqrt(F(x))[1]
def lo(x): return ivsqrt(F(x))[0]

for x,y in product(range(2),repeat=2):
    g=lambda x,y:(x,(x+y)%2)
    assert g(*g(x,y))==(x,y) and g(x,y)[0]==x

# Exact normalized triangular obstructions, with rational prescribed K.
sharp=0
for s,d in product([1,-1],range(1,13)):
    K=F(d+1,d); lam=K-1/K
    g=[[F(-s),lam],[0,F(s)]]
    e=ident(2); gram=mm(t(g),g); q=aplus(ascale(K*K,e),ascale(-1,gram))
    assert mm(g,g)==e and q[0][0]>=0 and q[1][1]>=0 and q[0][0]*q[1][1]-q[0][1]**2==0
    w=[lam,0]; u=[0,F(1)]
    assert mv(g,w)==scale(-s,w) and mv(g,u)==plus(scale(s,u),w)
    skew=aplus(t(g),ascale(-1,g))
    assert mm(t(skew),skew)==ascale(lam*lam,e)
    assert -(dot(mv(g,w),u)-dot(w,mv(g,u)))==norm2(w)
    sharp+=1

# Exact isometric model of the two literal orthogonal strips, with deep escape
# on two fixed ordinary floor words. Its ordinary row vectors are rational.
escaped=0
for s,tail,mag in product([1,-1],range(1,11),range(1,4)):
    A=F(mag)
    g=[[F(s),0,0,0],[0,F(s),0,0],[0,0,F(-s),0],[0,0,0,F(s)]]
    w=[A,0,A,0]; u=[s*A/2,0,-s*A/2,A]
    rw=plus(mv(g,w),scale(s,w)); ru=plus(plus(mv(g,u),scale(-s,u)),scale(-1,w))
    z0=[0,F(tail),0,0]
    assert dot(w,u)==0 and dot(w,z0)==dot(u,z0)==0
    assert dot(rw,u)==A*A and dot(w,ru)==-A*A and norm2(w)==2*A*A
    assert proj(rw,z0)==proj(ru,z0)==[0]*4
    escaped+=1

# General exact ordinary parity flags under rational Euclidean shears.
tests=0
for s,a,b,c,d,tilt in product([1,-1],range(-1,2),range(-1,2),range(-1,2),range(-1,2),[-2,0,2]):
    e=ident(4); e0,e1,e2,e3=e
    w=[F(a,3),F(c,4),F(1),0]; u=[F(b,3),F(d,4),F(1,5),F(1)]
    rw=[F(2*s*a,3),0,0,0]; ru=[F(-a,3),F(b,3),0,0]
    ga=scale(s,e0); gb=scale(-s,e1)
    gc=plus(plus(scale(-s,w),rw),plus(scale(-w[0],ga),scale(-w[1],gb)))
    gd=plus(plus(plus(scale(s,u),w),ru),
            plus(plus(scale(-u[0],ga),scale(-u[1],gb)),scale(-u[2],gc)))
    g=t([ga,gb,gc,gd]); gram=mm(t(g),g)
    assert mm(g,g)==e
    assert mv(g,w)==plus(scale(-s,w),rw) and mv(g,u)==plus(plus(scale(s,u),w),ru)
    skew=aplus(t(g),ascale(-1,g))
    assert mm(t(skew),skew)==aplus(aplus(gram,mm(g,t(g))),ascale(-2,e))
    assert mm(gram,mm(g,t(g)))==e
    z0=[F(tilt),F(1),0,0]
    Rw=plus(rw,scale(-1,proj(rw,z0))); Ru=plus(ru,scale(-1,proj(ru,z0)))
    Tw=[rw[0]-tilt*rw[1],0,0,0]; Tu=[ru[0]-tilt*ru[1],0,0,0]
    assert norm2(Rw)<=norm2(Tw) and norm2(Ru)<=norm2(Tu)
    assert plus(rw,scale(-1,Tw))==scale(rw[1],z0) and plus(ru,scale(-1,Tu))==scale(ru[1],z0)
    defect=dot(mv(g,w),u)-dot(w,mv(g,u))
    assert norm2(w)+2*s*dot(w,u)==dot(rw,u)-dot(w,ru)-defect
    K=hi(sum(norm2(row) for row in g))
    wh,uh=hi(norm2(w)),hi(norm2(u)); wl,ul=lo(norm2(w)),lo(norm2(u))
    assert wl>0 and ul>0 and K>=1
    # Finite bound with a certified rational norm upper K, no floating point.
    lhs=wh/ul
    rhs=2*abs(dot(w,u))/(wl*ul)+(K-1/K)+hi(norm2(Rw))/wl+hi(norm2(Ru))/ul
    rhs+=(K+1)*hi(norm2(proj(u,z0)))/ul + (K+1+lhs)*hi(norm2(proj(w,z0)))/wl
    assert wl/uh<=rhs
    tests+=1

print(f"EY 4 original bit involutions; {sharp} exact sharp skew/ambient distortion checks.")
print(f"EY {escaped} exact persistent-floor controls and {tests} rational approximate floor/score-tail checks.")
print("EY finite algebra controls only; no native Gram, Gaussian tightness or full W model is inferred.")
