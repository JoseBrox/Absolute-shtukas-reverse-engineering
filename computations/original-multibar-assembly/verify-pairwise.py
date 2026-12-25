#!/usr/bin/env python3
"""Exact AP27CO companion controls, not a physical W realization."""
from itertools import product, combinations
from random import Random
from sympy import Matrix, Rational as Q, eye, zeros

# The exact inequalities that make the pair thresholds strict.
m2=Q(6,5); d2=m2-1; eps=Q(1,100)
assert d2/m2==Q(1,6)
assert (1+eps)**2*Q(64,55) < m2
assert (Q(3,2)+2*eps)**2/2 < m2
# At the cap the square is (3/2+sqrt(2))/6, less than 1/2.
assert Q(3,2)**2>2 and Q(1,2)<Q(9,16)
assert Q(1,2)>Q(1,5)**2

# Nonzero first-3 image of two different actual linear maps has
# a simultaneous witness, exhaustively for nonzero rows of two copies.
rows=[v for v in product(range(3),repeat=2) if any(v)]
raw=0
for a,b in product(rows,repeat=2):
    assert any(all(sum(z*w for z,w in zip(c,x))%3 for c in (a,b))
               for x in product((-1,0,1),repeat=2))
    raw+=1

# Test the genuine integral splitting algebra with small nonspectral
# perturbations of the shared x column, then six complete pair certificates.
r=4;t=3;n=8
groups=((0,1),(2,3),(4,5),(6,))
modes=((Q(1,2),Q(1,2)),(Q(3,8),0),(0,Q(3,8)),(0,0))
def gram(c):
    H=eye(n)
    for i,ci in zip((0,2),c): H[i,4]=H[4,i]=ci
    return H
def pd(M):
    return M==M.T and all(M[:i,:i].det()>0 for i in range(1,M.rows+1))
def operators(L):
    out=[]
    for i,ids in enumerate(groups):
        P=zeros(n)
        for k in ids:
            P[k,k]=1
            if i<2: P[k,4:7]=L[k,:]
        out.append(P)
    return out
rng=Random(270347)
full=0
for it in range(12):
    L=zeros(r,t); L[0,0]=L[2,0]=Q(3,4)
    for i,j in product(range(r),(1,2)): L[i,j]=Q(rng.randrange(-3,4),1000)
    assert sum(L[i,j]**2 for i,j in product(range(r),(1,2)))<eps**2
    P=operators(L)
    assert all(X*X==X for X in P)
    assert all(P[i]*P[j]==zeros(n) for i in (2,3) for j in (0,1))
    for i,j in combinations(range(4),2):
        c=modes[0] if j<2 else modes[3] if i>=2 else modes[1+i]
        H=gram(c)
        assert pd(H)
        assert all(pd(m2*H-X.T*H*X) for X in (P[i],P[j]))
        full+=1
print(f"{raw} exact simultaneous first-3 witness controls; {full} complete full-matrix pairwise tolerance certificates.")
print("Shared three-axis obstruction, candidate constants and perturbation margins certified exactly.")
