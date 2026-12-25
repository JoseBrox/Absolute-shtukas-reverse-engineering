#!/usr/bin/env python3
"""Exact finite controls for AP27CM; no physical W rank is inferred here."""
from fractions import Fraction as F
from itertools import combinations
from math import comb
from random import Random
from sympy import Matrix, Rational as Q, eye, zeros

# Original synthesis and lower-reader weights, tested without any new columns.
b1=Matrix([1,2,0]); e1=Matrix([1,0,0]); b2=Matrix([1,1,1])
e2=Matrix([0,1,0]); b3=Matrix([1,0,3]); e3=Matrix([0,0,1])
assert b3-e1==3*e3 and [v[1] for v in (b1,e1,b2,e2,b3,e3)]==[2,0,1,1,0,0]
cases=0
for N in (3,4,8,20,60):
    w=[2**m for m in (0,1,2) for _ in combinations(range(N-1),m)]
    B=1+4*(N-1)+16*comb(N-1,2)
    assert sum(x*x for x in w)==B
    coeff=[F(x,B) for x in w]
    assert sum(x*y for x,y in zip(w,coeff))==1
    assert sum(x*x for x in coeff)+1==1+F(1,B)
    cases+=1

# Test mixed minimum with arbitrary additional paid-nuisance variables
# constrained in the full output. Late section is forced before optimizing.
# The matrix is a control for the Hilbert argument, not a native W score model.
rng=Random(2703)
def diag(*xs):
    sizes=[x.rows for x in xs]; out=zeros(sum(sizes)); i=0
    for X in xs: out[i:i+X.rows,i:i+X.cols]=X; i+=X.rows
    return out
def spd(n):
    a=Matrix(n,n,[rng.randrange(-3,4) for _ in range(n*n)])
    return eye(n)+a.T*a
def gram(M,H,T): return T.T*(M*H.inv()*M.T).inv()*T
mixed=0
for j in range(24):
    B=1+4*3+16*3; w=[1,2,2,2,4,4,4]; m=len(w)
    # Paid tensor factors of dimension two.
    H=spd(2); L=spd(2)
    # Forced paid - summand, weighted 3+ summands, two nuisance coordinates.
    Hp=diag(H,*([H]*m),spd(2)); Mp=zeros(5,2+2*m+2)
    Mp[:2,:2]=eye(2)
    for i,wi in enumerate(w): Mp[2:4,2+2*i:4+2*i]=wi*eye(2)
    for i in range(1,m):
        Mp[4,2+2*i]=rng.randrange(-4,5)
        Mp[4,3+2*i]=rng.randrange(-4,5)
    Mp[4,-1]=1  # and full rank even on tests where all other nuisances vanish.
    Tp=Matrix.vstack(-eye(2),eye(2),zeros(1,2))
    Hp_m=gram(Mp,Hp,Tp)
    assert (Hp_m-(1+Q(1,B))*H).is_positive_semidefinite
    assert (2*H-Hp_m).is_positive_semidefinite
    M=Matrix.vstack(Matrix.hstack(Mp,zeros(5,2)),
                    Matrix.hstack(zeros(2,Mp.cols),eye(2)))
    T=Matrix.vstack(Matrix.hstack(Tp,zeros(5,2)),
                    Matrix.hstack(zeros(2,2),eye(2)))
    # An arbitrary mixed target coordinate presentation, fixed for both.
    R=eye(7)
    for i in range(7):
        for k in range(i): R[i,k]=rng.randrange(-5,6)
    assert gram(R*M,diag(Hp,L),R*T)==diag(Hp_m,L)
    mixed+=1

# A genuine one-way projector relation is not simultaneous orthogonality.
P=Matrix([[1,1],[0,0]]); T=Matrix([[0,0],[0,1]])
assert P*P==P and T*T==T and T*P==zeros(2) and P*T!=zeros(2)
for _ in range(40):
    H=spd(2)
    assert H*P!=P.T*H or H*T!=T.T*H
print("Exact paid coefficient and weighted Cauchy cases:",cases)
print("Full constrained Gram block tests with mixed target coordinates:",mixed)
print("One-way projector hostile positive-form checks:",40)
