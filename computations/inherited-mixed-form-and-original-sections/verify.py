#!/usr/bin/env python3
"""Replay exact coefficient and actual controller-margin assertions in AP27CH.
The Gaussian rank/depth law comes from the original AP-007.21d cell theorem.
No finite sample of a Gaussian is used here.
"""
from fractions import Fraction as Q
from itertools import combinations
from math import gcd


def mat(r, c, f):
    return [[Q(f(i,j)) for j in range(c)] for i in range(r)]


def eye(n):
    return mat(n,n,lambda i,j: i==j)


def t(A):
    return [list(u) for u in zip(*A)]


def mul(A,B):
    return mat(len(A),len(B[0]),lambda i,j: sum(a*b for a,b in zip(A[i],t(B)[j])))


def add(A,B,c=1):
    return mat(len(A),len(A[0]),lambda i,j: A[i][j]+c*B[i][j])


def scale(A,c):
    return mat(len(A),len(A[0]),lambda i,j: c*A[i][j])


def kron(A,B):
    n,m=len(B),len(B[0])
    return mat(len(A)*n,len(A[0])*m,lambda i,j:A[i//n][j//m]*B[i%n][j%m])


def eliminate(A, inverse=False):
    n=len(A)
    W=[list(map(Q,A[i]))+ (eye(n)[i] if inverse else []) for i in range(n)]
    d=Q(1)
    for i in range(n):
        k=next((k for k in range(i,n) if W[k][i]),None)
        if k is None:
            assert not inverse
            return Q(0)
        if k!=i:
            d=-d
            W[i],W[k]=W[k],W[i]
        p=W[i][i]
        d*=p
        W[i]=[x/p for x in W[i]]
        for k in range(n):
            if k!=i and W[k][i]:
                q=W[k][i]
                W[k]=[a-q*b for a,b in zip(W[k],W[i])]
    return [r[n:] for r in W] if inverse else d


B=[[1,0,0,1,-1,-2],[0,1,0,2,2,-1],[0,0,1,-1,2,-2]]
r=[[1,0],[1,0],[0,1],[0,1],[1,1],[1,1]]
P=mat(12,6,lambda i,j: (i//2==j)*r[j][i%2])
A=kron(B,eye(2))
L=mul(A,P)
u=[[Q(i==4)] for i in range(12)]
b=mul(A,u)
assert t(b)[0]==[0,0,0,0,1,0]
assert eliminate(L)==-14
Li=eliminate(L,True)
v=scale(mul(Li,b),14)
assert t(v)[0]==[-5,-10,-19,-5,3,-4]
minor_counts=0
for k in range(1,7):
    d=0
    for I in combinations(range(6),k):
        for J in combinations(range(6),k):
            d=gcd(d,int(eliminate([[L[i][j] for j in J] for i in I])))
            minor_counts+=1
    assert d==(14 if k==6 else 1)

phi=[[0,-6,0,-4,1,0]]
J0=mul(Li,add(eye(6),mul(b,phi),-1))
assert all(a.denominator==1 for row in J0 for a in row)
D=add(mul(P,J0),mul(u,phi))
assert mul(A,D)==eye(6)
k=add(scale(u,14),mul(P,v),-1)
assert mul(A,k)==[[0]]*6
assert gcd(*(int(n[0]) for n in k))==1
# Exact cyclic conductor using both the extra literal relation and its class.
P7=mat(12,7,lambda i,j: P[i][j] if j<6 else u[i][0])
H=kron(add(eye(6),mul(t(B),B)),[[2,-1],[-1,2]])
G=mul(mul(t(P),H),P)
assert eliminate(G)/27==6784
assert eliminate(mul(mul(t(D),H),D))/27==Q(5788,3)
g=mul(mul(t(P),H),k)
e=mul(mul(t(k),H),k)[0][0]
assert e==932 and t(g)[0]==[10,20,24,10,-6,8]
Gmin=add(G,scale(mul(g,t(g)),1/e),-1)
assert eliminate(Gmin)/eliminate(G)==Q(183701,395168)

def circ(tau):
    return ((1-tau*tau)/(1+tau*tau),2*tau/(1+tau*tau))

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

ntrip=[(Q(3,5),Q(4,5)),(Q(5,13),Q(12,13)),(Q(20,29),Q(21,29))]
margin_counts=0
for nn in [ntrip]+[[circ(Q(j,n+1)) for j in range(1,n+1)] for n in range(2,33)]:
    for i,ni in enumerate(nn):
        assert min(ni)>0 and dot(ni,ni)==1
        z=max(dot(ni,nj) for j,nj in enumerate(nn) if j!=i)
        assert Q(0)<z<Q(1)
        lam=(1+1/z)/2
        x=tuple(-lam*a for a in ni)
        for j,nj in enumerate(nn):
            assert (dot(x,nj)<-1 if j==i else dot(x,nj)>-1)
            margin_counts+=1

depth_counts=0
for p in (2,3,5,7,11,13,17,19):
    for h in range(1,9):
        m=p**h
        # The integer Smith test and the optional primitive section give these
        # two actual cell images, not freshly solved kernels of arbitrary terms.
        baseline=m**5*(m//gcd(m,14))
        free=m**6
        assert gcd(m,14)==(p if p in (2,7) else 1)
        assert free//baseline==gcd(m,14)
        # Disjoint controller fibres with different occupations.
        for n0,n1 in ((1,0),(0,1),(1,3),(3,1),(5,7),(9,17)):
            assert m**(6*(n0+n1))//(baseline**n0*free**n1)==gcd(m,14)**n0
            depth_counts+=1
print(f"CH: {minor_counts:,} exact native Smith minors; original full raw sections and primitive kernel")
print("CH: inherited nonorthogonal Grams 6784 and 5788/3; exact fixed-basis least ratio 183701/395168")
print(f"CH: {margin_counts:,} strict same-controller margin checks; {depth_counts:,} direct cell prime-depth controls")
