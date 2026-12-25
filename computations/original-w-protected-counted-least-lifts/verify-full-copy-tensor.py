#!/usr/bin/env python3
"""Exact signed tensor relaxation controls; not a native metric construction."""
from fractions import Fraction as Q
from itertools import product
R=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
qs=(2,3,7,2,3,7)
L=lambda q: ((1,0),(0,1),(1,1),(1,q))
def v(r,l): return tuple(a*b for a,b in product(r,l))
rows=[v(r,l) for r,q in zip(R,qs) for l in L(q)]
G=tuple(tuple(sum(c[i]*c[j] for c in rows) for j in range(6)) for i in range(6))
def elim(a):
    n=len(a)
    A=[list(map(Q,v))+[Q(i==j) for j in range(n)] for i,v in enumerate(a)]
    d=Q(1)
    for k in range(n):
        j=next((i for i in range(k,n) if A[i][k]),None)
        if j is None: return Q(0),None
        if j!=k: A[j],A[k]=A[k],A[j];d=-d
        p=A[k][k];d*=p;A[k]=[x/p for x in A[k]]
        for i in range(n):
            if k!=i:
                p=A[i][k];A[i]=[x-p*y for x,y in zip(A[i],A[k])]
    return d,[row[n:] for row in A]
d,inv=elim(G); D=29217884
assert d==116871536
M=((12643243,-6051958,-3855006),(-6051958,5659591,1452939),(-3855006,1452939,2765979))
assert tuple(tuple(D*inv[i][j] for j in (0,2,4)) for i in (0,2,4))==M
H=tuple(tuple(Q(a,D) for a in row) for row in M)
quad=lambda A,w:sum(w[i]*a*w[j] for i,row in enumerate(A) for j,a in enumerate(row))
e=(1,0)
assert quad(inv,v(R[2],e))==Q(4160763,D)
assert quad(inv,v(R[5],e))==Q(2765979,D)
assert quad(H,(-1,0,1))==Q(23119234,D)
A=tuple(tuple(224*H[i+1][j+1]-(i==j)*(1,18)[i] for j in range(2)) for i in range(2))
assert A[0][0]==Q(309632625,7304471)>0 and elim(A)[0]==Q(86200614,7304471)>0
assert Q(17*D,23119234)<224 and Q(D,2765979)<224<Q(70*D,2765979)
P=tuple(tuple(a-Q(i==j,25) for j,a in enumerate(row)) for i,row in enumerate(H))
assert tuple(elim(tuple(row[:i] for row in P[:i]))[0] for i in (1,2,3))==(
 Q(286863191,730447100),Q(1275287511,73044710000),Q(46795389,1826117750000))
assert Q(D,4160763)<8<18
print("Exact original 6×24 coefficient Gram and held outer tensor factors.")
print("Protected block bounds, rank split, and full-late lower Gram certificate passed.")
