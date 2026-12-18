#!/usr/bin/env python3
"""Exact signed commuting matrices and the sharply stationary weighted sheet."""
from fractions import Fraction
from itertools import product

from sympy import Matrix, ZZ, eye, kronecker_product as kp, symbols, zeros
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form

T=Matrix([[-1,1],[0,1]])
N=eye(2)+T
E=Matrix([[0,0],[1,0]])
I=eye(2)
phase=eye(4)+kp(N,E)
fold=kp(T,I)
recv=eye(4)[[1,3],:]
assert phase*fold==fold*phase
assert phase*(eye(4)-kp(N,E))==eye(4)
a,b,c,d=symbols("a b c d")
F=Matrix([[a,b],[c,d]])
assert T*F-F*T==Matrix([[c,-a-2*b+d],[2*c,-c]])
assert T*Matrix([1,-1])-Matrix([1,-1])==Matrix([-3,0])
assert Matrix.hstack(Matrix([1,1]),N*Matrix([1,1])).det()==1
assert Matrix.hstack(Matrix([1,-1]),N*Matrix([1,-1])).det()==-3

def mon(u, D, m):
    out=zeros(D)
    for col in range(D):
        out[(col+u)%D,col]=m**((col+u)//D)
    return out

def source(a0,b0,D,m):
    out=zeros(4*D)
    U,V=mon(a0,D,m),mon(b0,D,m)
    for w in (0,1):
        rr=slice(D*w,D*(w+1))
        ss=slice(D*(w+2),D*(w+3))
        out[rr,rr]=U
        out[ss,rr]=-U
        out[ss,ss]=V
    return out

def snf(A):
    d=smith_normal_form(A,domain=ZZ)
    return [abs(int(d[i,i])) for i in range(min(d.shape)) if d[i,i]]

def val(x,p):
    s=0
    while x%p==0:
        x//=p
        s+=1
    return s

def image_depth(A,p,h):
    return sum(max(h-val(x,p),0) for x in snf(A))

def normal_sheet(a0,b0,D,m):
    U,V=mon(a0,D,m),mon(b0,D,m)
    return Matrix.vstack(Matrix.hstack(U,zeros(D)),Matrix.hstack(-U,V))

runs=0
for p,D,a0,b0 in product((2,3,5),(3,7),(0,1,5),(5,7,10)):
    assert a0<=b0
    src=source(a0,b0,D,p)
    off=kp(recv,eye(D))*src
    on=kp(recv*phase,eye(D))*src
    r=min(b0-a0,D) if p==3 else 0
    assert hermite_normal_form(off)==hermite_normal_form(normal_sheet(a0,b0,D,p))
    assert hermite_normal_form(on)==hermite_normal_form(normal_sheet(a0,a0+r,D,p))
    runs+=1

# One global root order U^7=6 has both genuine local boundaries.
D=7;m=6
src=source(5,7,D,m)
off=kp(recv,eye(D))*src
on=kp(recv*phase,eye(D))*src
for p,h in product((2,3,5),range(1,5)):
    increase=image_depth(on,p,h)-image_depth(off,p,h)
    assert increase == (2 if p==2 else 0)
    assert Fraction(increase,8*D) == (Fraction(1,28) if p==2 else 0)
top=kp(kp(Matrix([1,1]),I),mon(8,D,m))
top_off=kp(recv,eye(D))*top
top_on=kp(recv*phase,eye(D))*top
assert snf(top_on)==sorted(snf(top_off)*2)
print(f"{runs} exact local range/Smith checks, one global 2/3 boundary, and the primitive top determinant passed")
