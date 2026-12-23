#!/usr/bin/env python3
"""Exact native moving-right/moving-upper strict q=3 benchmark."""
from fractions import Fraction as F
from sympy import Matrix, eye, diag, kronecker_product, ZZ
from sympy.matrices.normalforms import hermite_normal_form as hnf, smith_normal_form

def integer(A):
    assert all(x.q==1 for x in A)
    return A.applyfunc(int)
def smith(A):
    B=smith_normal_form(integer(A),domain=ZZ)
    return tuple(abs(int(B[i,i])) for i in range(A.rows))
def exponent(a,p):
    k=0
    while a%p==0:
        a//=p
        k+=1
    assert a==1
    return k

I=eye(3); e1,e2,e3=[I[:,j] for j in range(3)]
b2=Matrix([1,1,1]); b3=Matrix([1,0,3])
R0=Matrix.hstack(e1,e2,b3)
R1=Matrix.hstack(e1,b2,b3)
B=Matrix.hstack(e1,e2,e2+e3)
assert hnf(integer(B.inv()*R0))==diag(1,1,3)
assert hnf(integer(B.inv()*R1))==diag(1,3,1)
top=Matrix([[1,1],[0,3]])
for R in (R0,R1):
    M=kronecker_product(R,top)
    assert smith(M)==(1,1,3,3,3,9)
    assert tuple(sum(min(h,exponent(s,3)) for s in smith(M)) for h in (1,2))==(4,5)

# Literal finite left graph with one upper-a cell and fixed central v.
n=8; I=eye(n); rr={j:I[:,j]+I[:,7-j] for j in range(5,8)}
L=I.copy(); L[:,5]=rr[5]; L[:,6]=rr[6]; Li=L.inv()
def from_source(a):
    groups=[
        ([I[:,j] for j in range(a)],(1,0)),
        ([I[:,j] for j in range(a,n)],(0,1)),
        ([rr[j] for j in range(5,n)],(1,1)),
        ([I[:,j] for j in range(5)],(1,3))]
    return Matrix.hstack(*(Matrix.vstack(x*z,y*z)
                           for band,(x,y) in groups for z in band))
def left_chart(col):
    x,y=col[:n,0],col[n:,0]
    spill=x[7]*I[:,0]
    x,y=Li*(x-spill),Li*(y-spill)
    z=-y[1]  # E_Q=e6= r6-e1, old paid-axis injection is -e1
    t=z-(y[6]-x[6])
    return Matrix(list(x)+[z,t,y[0],y[2],y[3],y[4],y[5],y[7]])

C=Matrix.hstack(*(left_chart(eye(2*n)[:,i]) for i in range(2*n)))
assert abs(C.det())==1
H0=hnf(integer(C*from_source(6)))
H1=hnf(integer(C*from_source(7)))
for H,i in ((H0,9),(H1,8)):
    assert H==diag(*(3 if j in {i,10,11,12,13} else 1 for j in range(2*n)))
# Relative spectrum on the swept right atom x paired upper coordinates.
S0=kronecker_product(R0,diag(1,3))
S1=kronecker_product(R1,diag(3,1))
sd=tuple(exponent(a,3)-2 for a in smith(9*S0.inv()*S1))
assert sd==(-2,-1,0,0,1,2)
print("literal right × fixed top: Smith (1,1,3,3,3,9), caps (4,5)")
print("literal moving upper HNFs verified; right × moving upper relative",sd)

DR,DA=F(1,4800),F(1,120)
r,l=DR/3,DA/2
law={j:F(0) for j in range(-2,3)}
for i,a in [(-1,r),(0,1-2*r),(1,r)]:
    for j,c in [(-1,l),(0,1-2*l),(1,l)]:
        law[i+j]+=a*c
assert sum(law.values())==1 and sum(j*x for j,x in law.items())==0
assert law[-2]==law[2]==DR*DA/6 and sum(j*j*x for j,x in law.items())==2*r+2*l
assert (2*(F(5,6)-F(2,3))+3*F(2,3))/6==F(7,18)
print("actual normalized slot mean 7/18; relative masses",law)
