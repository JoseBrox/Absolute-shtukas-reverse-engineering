#!/usr/bin/env python3
"""Exact CY arithmetic controls, not a simultaneous real/ordinary W realization."""
from fractions import Fraction as Q
from itertools import product
from math import comb

Delta=Q(1,48000)
delta=Delta/100001
assert (Q(1,2**31)+8*delta)*360<Delta
assert Q(22,100)*42>9
assert Q(215,1000)+41*Q(1,10)<18*Q(1,4)
for n in range(1,8):
    for k in range(n+1):
        m=sum(4**x.count(1) for x in product((0,1,2),repeat=n) if n-x.count(0)<=k)
        l=sum(1 for x in product((0,1,2),repeat=n) if n-x.count(0)<=k)
        assert m==sum(comb(n,j)*5**j for j in range(k+1))
        assert l==sum(comb(n,j)*2**j for j in range(k+1))

def T(M): return list(map(list,zip(*M)))
def mul(A,B): return [[sum(x*y for x,y in zip(i,j)) for j in T(B)] for i in A]
def sub(A,B): return [[x-y for x,y in zip(a,b)] for a,b in zip(A,B)]
def inv2(A):
    a,b=A[0]; c,d=A[1]
    det=a*d-b*c
    return [[Q(d,det),Q(-b,det)],[Q(-c,det),Q(a,det)]]
def outer(u,v): return [[x*y for y in v] for x in u]
count=0
for k,l,m in product(range(1,5),range(-2,3),range(-2,3)):
    # Exact fixed positive Gram, nested kernels span v,w and span v.
    Z=[[1,k,l,m],[0,1,l,0],[0,0,1,m],[0,0,0,1]]
    H=mul(T(Z),Z)
    K=[[1,0],[0,1],[1,1],[0,0]]
    U=[[0,0],[0,0],[1,0],[0,1]]
    HH=mul(T(U),mul(H,U))
    HK=mul(T(U),mul(H,K))
    KK=mul(T(K),mul(H,K))
    QP=sub(HH,mul(mul(HK,inv2(KK)),T(HK)))
    a=[row[0] for row in HK]
    QF=sub(HH,[[Q(t,KK[0][0]) for t in row] for row in outer(a,a)])
    R=sub(QF,QP)
    assert R[0][0]>=0 and R[1][1]>=0 and R[0][0]*R[1][1]==R[0][1]**2
    assert QP[0][0]>0 and QP[0][0]*QP[1][1]>QP[0][1]**2
    count+=1
# Exact coefficient synthesis of the full late inverse from arbitrary triple amplitudes.
C=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
invcount=0
for x,y,z in product((-6,-3,0,3,6),repeat=3):
    for pa,pu in ((0,0),(0,1),(1,1)):
        a=pa*(-3*x+2*y); c=pu*y-2*a; d=y-pu*y
        e=Q(-c,3); b=x-a-Q(2*c,3)
        v=(a,b,c,d,e,z)
        assert all(Q(w).denominator==1 for w in v)
        assert tuple(sum(w*ci[j] for w,ci in zip(v,C)) for j in range(3))==(x,y,z)
        assert pa*b==0
        invcount+=1
print(f"Actual rational support margins and {invcount} full-row coefficient controls PASS; weighted roster sums exact.")
print(f"{count} exact nested Hilbert kernel tests: least-form difference positive and rank at most one.")
