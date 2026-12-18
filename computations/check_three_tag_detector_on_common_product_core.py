#!/usr/bin/env python3
"""Exact signed ray tags, original carried read, opposite profiles and bounds."""
from itertools import product
from fractions import Fraction

from sympy import Matrix, ZZ, diag, eye, kronecker_product as kp, symbols, zeros
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form

T0=Matrix([[-1,1],[0,1]])
T1=Matrix([[1,0],[1,-1]])
C=T0*T1
H=T0*T1*T0
I=eye(2)
p0,p1=diag(1,0),diag(0,1)
assert C==Matrix([[0,-1],[1,-1]]) and H==Matrix([[0,-1],[-1,0]])
assert Matrix.hstack(*(Matrix(4,1,list(A)) for A in (I,T0,C,T0*C))).det() in (-3,3)

P,Z=zeros(3),zeros(3)
K=zeros(6)
for r in range(3):
    P[(r+1)%3,r]=1
    Z[-r%3,r]=1
    for de,M in ((1,p0),(-1,p1)):
        j=(r+de)%3
        K[2*r:2*r+2,2*j:2*j+2]=C**r*M*C**(-r)
assert K**2==eye(6)
assert K*kp(P,C)==kp(P,C)*K and K*kp(Z,H)==kp(Z,H)*K
allG=[eye(6)]
for A in allG:
    for G in (kp(P,C),kp(Z,H)):
        Y=A*G
        if Y not in allG: allG.append(Y)
assert len(allG)==6 and all(K*A==A*K for A in allG)
# Whole 36 reflected/cyclic chart choices on two physical pairs.
B=[I]
for A in B:
    for T in (T0,T1):
        if A*T not in B: B.append(A*T)
assert len(B)==6
assert all(kp(K,I)*kp(A,Y)==kp(A,Y)*kp(K,I) for A,Y in product(allG,B))

logical_off=Matrix.hstack(zeros(2),I)
logical_on=Matrix.hstack(p1,p0)
tags_off=Matrix.hstack(I,zeros(2,4))
tags_on=tags_off*K
assert tags_on==Matrix.hstack(zeros(2),p0,p1)
embedding=Matrix.vstack(logical_off,logical_off,Matrix.hstack(I,zeros(2)))
assert tags_off*embedding==logical_off and tags_on*embedding==logical_on
assert smith_normal_form(embedding,domain=ZZ)[:4,:4]==eye(4)
assert Matrix.vstack(logical_off,logical_on).rank()==3
assert Matrix.vstack(tags_off,tags_on).rank()==4
q=Matrix([1,1])
assert (Matrix.vstack(logical_off,logical_on)*kp(eye(2),q)).rank()==2
assert (Matrix.vstack(tags_off,tags_on)*kp(eye(3),q)).rank()==3

# Fixed scalar augmentation is not the typed tag coordinate.
S=kp(Matrix([[1,1,1]]),I)
a=Matrix([1,-1])
assert S*K*kp(eye(3),a)==Matrix([[0,3,0],[0,0,-3]])
assert sum([1,1,1])==3                 # invariant diagonal followed by augmentation

def smith(A):
    D=smith_normal_form(A,domain=ZZ)
    return [abs(int(D[i,i])) for i in range(min(D.shape)) if D[i,i]]

def mon(j,D,m):
    A=zeros(D)
    for t in range(D):
        A[(t+j)%D,t]=m**((t+j)//D)
    return A

def valuation(a,p):
    k=0
    while a%p==0:
        k+=1
        a//=p
    return k

def length(A,p,h):
    return sum(max(h-valuation(e,p),0) for e in smith(A))

D=7;m=6
Zr=zeros(D)
U=lambda a:mon(a,D,m)
V=Matrix.vstack(U(0),-U(0))
M0=Matrix.vstack(U(5),-U(5))
M1=Matrix.vstack(Zr,U(7))
J=Matrix.hstack(M0,M1)
Jfirst=diag(U(4),U(5))
Jreverse=diag(U(5),U(4))
Jtop=Matrix.vstack(U(8),U(8))
check_count=0
for L in (J,Jfirst,Jreverse,Jtop,eye(2*D)):
    ref0=kp(logical_off,eye(D))*diag(L,L)
    ref1=kp(logical_on,eye(D))*diag(L,L)
    new0=kp(tags_off,eye(D))*diag(L,L,L)
    new1=kp(tags_on,eye(D))*diag(L,L,L)
    assert hermite_normal_form(ref0)==hermite_normal_form(new0)
    assert hermite_normal_form(ref1)==hermite_normal_form(new1)
    if L in (Jfirst,Jreverse,eye(2*D)):
        assert hermite_normal_form(new0)==hermite_normal_form(new1)
    if L==J:
        for p,h in product((2,3),range(1,5)):
            assert Fraction(length(new1,p,h)-length(new0,p,h),8*D)==Fraction(1,28)
    check_count+=1
# Exact actual weighted path gives both opposite projected profiles before its folded section.
W=Matrix.vstack(Matrix.hstack(Zr,Zr,-U(5)), Matrix.hstack(U(4),Zr,Zr),
                Matrix.hstack(-U(4),U(7),Zr), Matrix.hstack(Zr,U(7),U(5)))
assert hermite_normal_form(W[:D,:].col_join(W[2*D:3*D,:]))==hermite_normal_form(Jreverse)
assert hermite_normal_form(W[D:2*D,:].col_join(W[3*D:,:]))==hermite_normal_form(Jfirst)

# Rank-two active W plus arbitrary typed private receiver: diagonal transfer=>scalar.
alpha,beta,gamma,u,v=symbols('a b c u v')
A=Matrix([[gamma,beta,beta,-2*beta],[-beta,alpha,-alpha+3*beta+gamma,-beta],
          [-beta,-alpha+3*beta+gamma,alpha,-beta],[-2*beta,beta,beta,gamma]])
C0=kp(I,Matrix([[u,v]]))*A*kp(I,Matrix([1,0]))
C1=kp(I,Matrix([[u,v]]))*A*kp(I,Matrix([0,1]))
assert (C0[0,0]-C0[1,1]-C1[1,0]-C0[1,0]-C1[0,1]).expand()==0
assert (C1[0,0]-C1[1,1]+C0[0,1]+C0[1,0]+C1[0,1]).expand()==0
# A local rank-two half-cure profile, (U^5,U^6), on the old graph section with exact opposite projections.
Hhalf=Matrix.hstack(J,Matrix.vstack(U(6),Zr))
for p,h in product((2,3),range(1,5)):
    assert Fraction(length(Hhalf,p,h)-length(J,p,h),8*D)==Fraction(1,56)
print(f"36 exact signed chart commutations; {check_count} actual global 2/3 Smith/HNF image profiles, rank-two transfer identities, both q projections and the joint-source distinction passed")
