#!/usr/bin/env python3
"""Finite arithmetic controls for the local extraction, not a reconstruction of native W."""
from itertools import product
from random import Random

def mm(A,B,M):
    return tuple(tuple(sum(x*y for x,y in zip(row,col))%M for col in zip(*B)) for row in A)
def sub(A,B,M):
    return tuple(tuple((a-b)%M for a,b in zip(row,rb)) for row,rb in zip(A,B))
def add(A,B,M):
    return tuple(tuple((a+b)%M for a,b in zip(row,rb)) for row,rb in zip(A,B))
def mv(A,v,M):
    return tuple(sum(a*b for a,b in zip(row,v))%M for row in A)
def I(n):
    return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))
def zeros(n):
    return tuple((0,)*n for _ in range(n))
def diag(n,j):
    return tuple(tuple(int(i==k==j) for k in range(n)) for i in range(n))
def scale(A,c,M):
    return tuple(tuple(c*a%M for a in row) for row in A)

rng=Random(17041)
ranks=closures=0
for h,n,j in product(range(1,5),range(2,7),range(4)):
    M=3**h
    N=tuple(tuple(rng.randint(-6,6) if i<k else 0 for k in range(n)) for i in range(n))
    if N[0][1]%3==0:
        N=tuple(tuple(x+(1 if (i,k)==(0,1) else 0) for k,x in enumerate(row)) for i,row in enumerate(N))
    U=add(I(n),N,M)
    power=Ui=I(n)
    for k in range(1,n):
        power=mm(power,N,M); Ui=add(Ui,scale(power,(-1)**k,M),M)
    assert mm(U,Ui,M)==I(n)
    As=[diag(n,i) for i in range(n)]
    Bs=[mm(mm(U,A,M),Ui,M) for A in As]
    Ds=[sub(B,A,M) for A,B in zip(As,Bs)]
    assert all(x==0 for D in Ds for i,row in enumerate(D) for k,x in enumerate(row) if i>=k)
    E,F=As[0],Bs[1]
    assert mm(F,E,M)==zeros(n) and mm(E,F,M)!=zeros(n)
    t=tuple(row[1] for row in U);r=mv(E,t,M)
    assert r[0]%3 and t[1]==1 and mv(F,r,M)==(0,)*n and mv(F,t,M)==t
    assert mv(E,r,M)==r and mv(E,t,M)==r
    # Compare every residue in the selected paid/late two-column slice.
    seen=set()
    for a,b in product(range(M),repeat=2):
        v=tuple((a*x+b*y)%M for x,y in zip(r,t))
        seen.add(v)
        av=tuple((v_i-w)%M for v_i,w in zip(v,mv(F,v,M)))
        assert (av[0]%3==0)==(a%3==0)
    assert len(seen)==M*M
    ranks+=1
    # Insert arbitrary non-lowering projections between n strictly lowering maps.
    for count in range(20):
        w=I(n)
        for k in range(n):
            w=mm(w,As[rng.randrange(n)],M)
            w=mm(w,Ds[rng.randrange(n)],M)
        assert w==zeros(n)
        closures+=1
print(f"Finite controls only: {ranks} exact rank-two captures in native-form flags, all paid/late residues checked.")
print(f"{closures} alternating projection-word strict-filtration nilpotence controls PASS.")
