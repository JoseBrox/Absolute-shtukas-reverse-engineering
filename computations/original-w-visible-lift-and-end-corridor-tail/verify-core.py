#!/usr/bin/env python3
"""Exact finite controls for AP28O; no inferred native real metric."""
import hashlib
import itertools
import json
import random
import sys
from fractions import Fraction as F

PINS = {
    "w": (23524, "23500ac643ad78f3c61a31a877abf1d0883812a22057a87634ac421b3f22a8b1"),
    "b": (13691, "616802c68ad15c2f4091ea829930055231bd1447c78c94a2ee015f3c8e4bbd49"),
    "e": (16293, "e3ad3278e6dfb9a78d746ab3e24b53144e1d761e61faafb040c2dce1e4c0c4b2"),
    "h": (16632, "2e842d2565c04fe78bbd36e1189faf8e63e26b27bdc569e61d62fa02dd1a5d92"),
    "o": (15383, "1cd606bebc1a2b1da795d1c3ed8c468416e550e17a6e70f9a991ed9a7260314c"),
}
src = {k:v.encode() for k,v in json.load(sys.stdin).items()}
assert {k:(len(v),hashlib.sha256(v).hexdigest()) for k,v in src.items()} == PINS

def eye(n): return [[F(i==j) for j in range(n)] for i in range(n)]
def transpose(a): return list(map(list,zip(*a)))
def prod(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def add(a,b): return [[x+y for x,y in zip(u,v)] for u,v in zip(a,b)]
def sub(a,b): return [[x-y for x,y in zip(u,v)] for u,v in zip(a,b)]
def cut(a,i,j): return [[a[k][m] for m in j] for k in i]
def inverse(a):
    n=len(a)
    A=[[F(v) for v in row]+unit for row,unit in zip(a,eye(n))]
    d=F(1)
    for k in range(n):
        pos=next(i for i in range(k,n) if A[i][k])
        if pos!=k:
            A[pos],A[k]=A[k],A[pos]; d=-d
        p=A[k][k]; d*=p
        A[k]=[x/p for x in A[k]]
        for i in range(n):
            if i!=k:
                p=A[i][k]
                A[i]=[x-p*y for x,y in zip(A[i],A[k])]
    return d,[b[n:] for b in A]
def det(a): return inverse(a)[0]
def gram(a): return prod(transpose(a),a)
def sc(a,z,y):
    if not z: return cut(a,y,y)
    return sub(cut(a,y,y),prod(prod(cut(a,y,z),inverse(cut(a,z,z))[1]),cut(a,z,y)))

margin=0
for H,eps in itertools.product((F(1,64),F(1,32),F(1,16)),(F(0),F(1,20000),F(1,16384))):
    for s,theta,K in itertools.product((0,H/2,H),(-eps,0,eps),(-1,1)):
        a,b=K*F(5,2)+s+1-theta,K*F(5,2)+s-1+theta
        e,f=1-theta-K*s/16,-1+theta-K*s/16
        assert -F(3,2)-eps<=a and b<=F(3,2)+H+eps
        assert f < -F(13,16) < -F(11,16) < e
        assert -F(3,2)+H+eps < -F(1,8) < F(1,8) < F(3,2)-eps
        margin+=1

def yrow(A,B,C,D,E,Fslot):
    return A+B+C+E,2*A+C+D,C+3*E+Fslot
rows=reductions=0
for u,x,v,p,z,w in itertools.product((-2,0,3),repeat=6):
    h3=z+w
    z1=u+x+v
    y=(-x,p,h3)
    lift=(-3*u,v,6*u,p,-z1-2*u,h3+3*z1)
    assert yrow(*lift)==y
    corr=((-3*u,0,0),(0,0,v),(6*u,0,0),(0,0,0),(-3*u,-x,-v),(3*u,3*x,3*v))
    assert sum(a*a for grade in corr for a in grade)==63*u*u+10*x*x+11*v*v
    rows+=1
    for m in (2,3,7,9,14,25,49):
        if x % m == 0:
            assert tuple(a%m for a in yrow(0,0,0,p,0,h3))==tuple(a%m for a in y)
            reductions+=1

rng=random.Random(28)
cases=heights=0
c=F(56,13)
for ni in range(5):
    nz=4; nw=3
    Z0=list(range(ni)); Z1=list(range(ni,nz))
    Z=Z0+Z1; W=list(range(nz,nz+nw))
    for rep in range(17):
        C=[[F(rng.randrange(-4,5),rng.randrange(1,7)) for _ in W] for _ in Z]
        Wg=add(eye(nw),gram(C))
        Gam=[[F((i+1),8) if i==j and i in Z1 else F(0) for j in Z] for i in Z]
        Kg=sub(eye(nz),prod(prod(C,inverse(Wg)[1]),transpose(C)))
        Kc=add(Kg,[[c*x for x in p] for p in Gam])
        top=add(eye(nz),[[c*x for x in p] for p in Gam])
        Bg=[a+b for a,b in zip(top,C)]+[a+b for a,b in zip(transpose(C),Wg)]
        H1=sc(Kc,Z0,Z1)
        assert det(Bg)==det(Wg)*det(Kc)
        assert cut(inverse(Bg)[1],Z1,Z1)==inverse(H1)[1]
        assert sub(H1,[[c*x for x in p] for p in cut(Gam,Z1,Z1)])==sc(Kg,Z0,Z1)
        for t in (F(1,3),F(1),F(63)):
            A=[row[:] for row in Bg]; L=[row[:] for row in H1]
            for i in Z1: A[i][i]+=t
            for i in range(len(Z1)): L[i][i]+=t
            assert det(A)/det(Bg)==det(L)/det(H1)
        cases+=1

    for rep in range(10):
        a,b,g=rng.randrange(1,5),rng.randrange(-4,5),rng.randrange(1,6)
        k0=[F(0),F(0),F(1),F(0),F(0),F(0),F(rng.randrange(-3,4)),F(0)]
        k1=[F(0),F(0),F(0),F(1),F(0),F(0),F(0),F(rng.randrange(-3,4))]
        z0=[F(a),F(0),F(rng.randrange(-3,4)),F(rng.randrange(-3,4)),F(1),F(0),F(0),F(0)]
        z1=[F(b),F(g),F(rng.randrange(-3,4)),F(rng.randrange(-3,4)),F(0),F(1),F(0),F(0)]
        V=transpose([k0,k1,z0,z1])
        G=gram(V)
        Gq=sc(G,[0,1],[2,3])
        E=gram([[a,b],[0,g]])
        assert det(Gq)*det(cut(G,[0,1],[0,1]))==det(G)
        # determinant of the visible Gram in the true quotient is det(E)/det(Gq).
        assert det(prod(inverse(Gq)[1],E))==det(E)*det(cut(G,[0,1],[0,1]))/det(G)
        heights+=1
print("W and accepted AP28B/E/H (including earlier observation): exact pins")
print(f"{margin} original common corridor and terminal margin controls")
print(f"{rows} signed complete target and correction norm controls")
print(f"{reductions} invisible carried/fresh scalar row controls")
print(f"{cases} exact quotient Gram and invisible determinant cancellation controls")
print(f"{heights} exact visible ordinary quotient volume controls")
print("finite controls only; no native visible singular floor inferred")
