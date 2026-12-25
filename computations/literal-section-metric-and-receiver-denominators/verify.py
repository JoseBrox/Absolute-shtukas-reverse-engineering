#!/usr/bin/env python3
"""Exact finite controls for CP; these do not construct W's native simultaneous models."""
from fractions import Fraction as Q
from itertools import product, combinations
import hashlib

def det(a):
    if not a: return 1
    return sum((-1)**j*t*det([row[:j]+row[j+1:] for row in a[1:]]) for j,t in enumerate(a[0]))
def tr(a): return list(map(list,zip(*a)))
def dot(a,b): return sum(t*s for t,s in zip(a,b))
def matvec(a,v): return tuple(dot(row,v) for row in a)
def mm(a,b): return [[dot(i,j) for j in tr(b)] for i in a]
def plusI(a,c):
    return [[(i==j)+c*a[i][j] for j in range(len(a))] for i in range(len(a))]
def mins(a,k): 
    return [det([[a[i][j] for j in J] for i in I]) for I in combinations(range(len(a)),k) for J in combinations(range(len(a[0])),k)]
def one(L):
    r,t=len(L),len(L[0]); Lt=tr(L); a=Q(2,9)
    q=max(k for k in range(min(r,t)+1) if any(x%3 for x in mins(L,k)))
    u=list(product(range(3),repeat=r)); v=list(product(range(3),repeat=t))
    kr=[k for k in u if all(s%3==0 for s in matvec(Lt,k))]
    kt=[x for x in v if all(s%3==0 for s in matvec(L,x))]
    assert len(kr)*3**q==3**r and len(kt)*3**q==3**t
    assert (len(kr)*len(kt))*3**(2*q)==len(u)*len(v)
    # Verify both radicals by their actual bilinear pairings.
    assert kr==[k for k in u if all(dot(k,matvec(L,x))%3==0 for x in v)]
    assert kt==[x for x in v if all(dot(k,matvec(L,x))%3==0 for k in u)]
    g=det(plusI(mm(L,Lt),a))
    assert g==det(plusI(mm(Lt,L),a))==sum(a**k*sum(x*x for x in mins(L,k)) for k in range(min(r,t)+1))
    assert g>=(1+a)**q
    # Adjoint test in raw coordinates AND full actual literal-source witness norm.
    k=tuple(range(1,r+1)); z=tuple(range(2,r+2))
    x=tuple(range(1,t+1)); y=tuple(range(3,t+3))
    Lx=matvec(L,x); LTz=matvec(Lt,z)
    lhs=2*dot(tuple(ki+Q(li,3) for ki,li in zip(k,Lx)),z)
    rhs=2*dot(k,z)+dot(x,tuple(Q(2*li,3) for li in LTz))
    s=list(k)+[-i for i in k]+list(x)
    assert lhs==rhs and dot(s,s)==a*sum((3*i)**2 for i in k)+dot(x,x)
    return (q,g)
n=0
for r,t in ((1,1),(1,2),(2,1),(2,2)):
    for a in product(range(-1,2),repeat=r*t):
        L=[list(a[i*t:(i+1)*t]) for i in range(r)]; one(L); n+=1
# hostile unequal singular values: rank 2 mod 3 and determinant 1, but tiny least singular value
for m in (8,19,100):
    q,g=one([[1,m],[0,1]])
    assert q==2 and det([[1,m],[0,1]])==1 and g>(Q(11,9))**2
assert one([[1,0],[0,1]])==(2,Q(11,9)**2)
assert one([[3]])==(0,3)
# Loss of metric comparability defeats the raw-rank numerical factor.
eps=Q(1,1000); assert 1+Q(2,9)*eps<Q(11,9)
# Correct source/quotient scaling via per-unit-cost minimizing on the paid 3k coordinate.
N=20; B=1+4*(N-1)+16*(N-1)*(N-2)//2; gamma=1+Q(1,B)
assert Q(1)<gamma<2 and 1+gamma/9<Q(11,9)
print(f"counting-pullback: {n} integral matrices, 3 paired shear controls; exact primal/adjoint radicals and Jacobians PASS")
print("sharp partial identity, mod-3-zero real leakage, weighted failure, global quotient scaling PASS")
