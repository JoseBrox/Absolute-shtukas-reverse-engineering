#!/usr/bin/env python3
"""Finite rational controls for CY; not an original W model or Gaussian rank replay."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb
from random import Random

def transpose(A):return list(map(list,zip(*A)))
def mul(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in transpose(B)] for row in A]
def eye(n):return [[Q(i==j) for j in range(n)] for i in range(n)]
def sub(A,B):return [[x-y for x,y in zip(a,b)] for a,b in zip(A,B)]
def det(A):
    if not A:return Q(1)
    return sum((-1)**i*x*det([row[:i]+row[i+1:] for row in A[1:]]) for i,x in enumerate(A[0]))
def inverse(A):
    n=len(A); D=det(A)
    return [[(-1)**(i+j)*det([[A[r][c] for c in range(n) if c!=i] for r in range(n) if r!=j])/D for j in range(n)] for i in range(n)]
def PSD(A):
    n=len(A)
    return all(det([[A[i][j] for j in ix] for i in ix])>=0
               for k in range(1,n+1) for ix in combinations(range(n),k))
def rank(A):
    n=len(A)
    for k in range(n,0,-1):
        for R in combinations(range(n),k):
            for C in combinations(range(n),k):
                if det([[A[i][j] for j in C] for i in R]):return k
    return 0
rng=Random(17041)
nchecks=strict=0
for n,k,m in product(range(1,4),range(1,5),range(1,4)):
    for itr in range(3):
        W=[[Q(rng.randrange(-3,4)) for i in range(k+m)] for j in range(n)]
        P=[x+y for x,y in zip(eye(n),W)]
        F=[row[:-m] for row in P]
        Qp=inverse(mul(P,transpose(P)))
        Qf=inverse(mul(F,transpose(F)))
        assert PSD(sub(Qf,Qp)) and PSD(sub(eye(n),Qf))
        r=rank(sub(Qf,Qp))
        assert r<=min(n,m)
        K=sum(s*s for row in P for s in row)
        assert det(Qf)/det(Qp)<=K**r
        nchecks+=1
        strict+=int(r>0)
# Literal projection coefficient weights before any physical operator factors.
right=[2,1,1]
left=[1,1,1]
for N in range(1,7):
    nrow=sum(a*a for a in right)*sum(b*b for b in left)
    assert sum(c*c for c in left)*nrow**(N-1)==3*18**(N-1)
# Genuine AZ scaled-slot algebra in one same-frame nested orthogonal control.
for y1,y2,y3 in product(range(-4,5),repeat=3):
    y1*=3;y2*=3;y3*=3
    # Anchor unshifted projections either all see or all miss this one grade.
    for a,u in ((0,0),(0,1),(1,1)):
        A=a*(-3*y1+2*y2)
        C=u*y2-2*A; D=(1-u)*y2
        assert C%3==0
        E=-C//3; B=y1-A-C-E
        assert a*B==0 and (A+B+C+E,2*A+C+D,C+3*E+y3)==(y1,y2,y3)
print(f"{nchecks} exact finite Gram difference/determinant-rank controls ({strict} strict differences).")
print("Literal complete-word collapse weights and ordinary scaled strict inverse synthesis PASS.")
