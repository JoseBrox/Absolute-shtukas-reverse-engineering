#!/usr/bin/env python3
"""Exact AP26p least-lift order on one actual full six-word site orbit."""
from fractions import Fraction as F
from itertools import permutations, product
from math import lcm

P=((0,-1,0,1),(0,1,0,0),(-1,0,-1,0),(0,0,-1,-1),(0,0,0,0))
Q=((0,1,0,0),(1,0,0,1),(0,0,0,-1),(0,0,0,0),(0,0,-1,1))
PQ=tuple(tuple(a+b for a,b in zip(p,q)) for p,q in zip(P,Q))
C_lifts=(
    ((1,1,-1,1),(-1,0,0,0)),
    ((1,0,0,0),(1,0,-1,-1)),
    ((0,1,0,0),(-1,1,0,0)),
)
g=((2,-1),(-1,2))
base=tuple(tuple(F(g[i//2][j//2]*g[i%2][j%2],3) for j in range(4)) for i in range(4))
E2=(0,1,0,0,0)
E3=(0,0,1,0,0)

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def matvec(A,x):
    return tuple(dot(row,x) for row in A)

def mulform(A,x,y):
    return dot(x,matvec(A,y))

def transpose(A):
    return tuple(zip(*A))

def mm(A,B):
    return tuple(tuple(dot(a,b) for b in transpose(B)) for a in A)

def solve(A,y):
    # Independent use below: full 64-by-64 covariance, without orbit elimination.
    n=len(A)
    a=[list(map(F,row))+[F(x)] for row,x in zip(A,y)]
    for j in range(n):
        k=next(k for k in range(j,n) if a[k][j])
        a[j],a[k]=a[k],a[j]
        b=a[j][j]
        a[j][j:]=[x/b for x in a[j][j:]]
        for k in range(j+1,n):
            if a[k][j]:
                b=a[k][j]
                a[k][j:]=[x-b*y for x,y in zip(a[k][j:],a[j][j:])]
    answer=[F(0)]*n
    for j in range(n-1,-1,-1):
        answer[j]=a[j][-1]-dot(a[j][j+1:-1],answer[j+1:])
    return tuple(answer)

def inv2(A):
    (a,b),(c,d)=A
    q=a*d-b*c
    return ((d/q,-b/q),(-c/q,a/q))

def prod(xs):
    ans=1
    for x in xs:
        ans*=x
    return ans

for a,lifts in zip((P,Q,PQ),C_lifts):
    assert [matvec(a,t) for t in lifts]==[E2,E3]
rare_x=(1,0,-1,0)
supported_q=(1,0,0,0)
sibling_q=(0,0,-1,0)
assert matvec(P,rare_x)==(0,0,0,1,0)
assert matvec(Q,supported_q)==E2 and matvec(Q,sibling_q)==(0,0,0,0,1)
assert {i for i,x in enumerate(supported_q) if x} & {i for i,x in enumerate(sibling_q) if x}==set()

words=[]
for j in range(6):
    w=(0,)*4+tuple(int(i==j) for i in range(6))
    assert w[0]==w[1] and w[2]==w[3] and sum(w)==1
    words.append(w)
omitted=(0,)*4+(1,1,-1,0,0,0)
assert sum(omitted)==1 and omitted not in words
assert all(matvec({-1:P,0:Q,1:PQ}[i],C_lifts[i+1][0])==E2 for i in omitted[4:])
rows=list(product((0,1), repeat=6))
seen=set()
orders=[]
for pi in permutations(range(4)):
    G=tuple(tuple(base[i][j] for j in pi) for i in pi)
    if G in seen:
        continue
    seen.add(G)
    H0=tuple(tuple(mulform(G,x,y) for y in C_lifts[1]) for x in C_lifts[1])
    Hp=tuple(tuple(mulform(G,x,y) for y in C_lifts[2]) for x in C_lifts[2])
    K0,Kp=inv2(H0),inv2(Hp)
    (a,b),(c,d)=mm(Kp,H0)
    T=tuple(tuple(((6-i)*a+i*d if j==i else 0)
                   +((6-i)*b if j==i+1 else 0)
                   +(i*c if j==i-1 else 0) for j in range(7)) for i in range(7))
    w=solve(T,(1,0,0,0,0,0,0))

    # Full noncompressed source covariance on all 64 free output coordinates.
    factors=[]
    for j in range(6):
        F_j=tuple(tuple(prod((Kp if i==j else K0)[x[i]][y[i]]
                       for i in range(6)) for y in rows) for x in rows)
        factors.append(F_j)
    W=tuple(tuple(sum(U[i][j] for U in factors) for j in range(64)) for i in range(64))
    lam=solve(W,(1,)+(0,)*63)
    vects=[]
    for j in range(6):
        found=matvec(factors[j],lam)
        calc=tuple(((a,b) if z[j]==0 else (c,d))[0]*w[sum(z)-z[j]]
                 +((a,b) if z[j]==0 else (c,d))[1]*w[sum(z)-z[j]+1] for z in rows)
        assert found==calc
        vects.append(found)
    assert tuple(sum(x[i] for x in vects) for i in range(64))==(1,)+(0,)*63
    denom=lcm(*(x.denominator for v in vects for x in v))
    orders.append(denom)
    seq=[a*w[i]+b*w[i+1] for i in range(6)]+[c*w[i]+d*w[i+1] for i in range(6)]
    print("table order",pi,"exact marked order",denom)
    print("one plus-block coefficient numerators", *(int(denom*x) for x in seq))
assert orders==[7800450,7800450,33660672]
print("full 64-coordinate covariance agrees with the integral orbit compression in all three orders")
print("same two primitive marks, six true balanced words, disjoint supports, held omitted word")
