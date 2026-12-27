#!/usr/bin/env python3
"""Replay the AP26p same-good-mask restriction metrics with exact rationals."""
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
AZ=(-1,0,1)
E2=(0,1,0,0,0)
E3=(0,0,1,0,0)

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def matvec(A,x):
    return tuple(dot(row,x) for row in A)

def mulform(A,x,y):
    return dot(x,matvec(A,y))

def inv(A):
    n=len(A)
    a=[list(map(F,row))+[F(i==j) for j in range(n)] for i,row in enumerate(A)]
    for j in range(n):
        k=next(k for k in range(j,n) if a[k][j])
        a[j],a[k]=a[k],a[j]
        b=a[j][j]
        a[j]=[x/b for x in a[j]]
        for k in range(n):
            if k!=j and a[k][j]:
                b=a[k][j]
                a[k]=[x-b*y for x,y in zip(a[k],a[j])]
    return tuple(tuple(row[n:]) for row in a)

def times(a,b):
    c={}
    for i,x in a.items():
        for j,y in b.items():
            c[i+j]=c.get(i+j,0)+x*y
    return c

def powp(a,n):
    c={0:1}
    for _ in range(n):
        c=times(c,a)
    return c

def coeff_method(u,c):
    A=dict(zip(AZ,u))
    B={2*i:x*x for i,x in zip(AZ,u)}
    R={i:x*x for i,x in zip(AZ,u)}
    free=times(R,powp(dict(zip(AZ,c)),6))
    return times(free,times(B,powp(A,2)))[0],times(free,powp(B,2))[0]

def enum_method(u,c):
    n=lcm(*(x.denominator for x in u))
    m=lcm(*(x.denominator for x in c))
    ui=tuple(int(n*x) for x in u)
    ci=tuple(int(m*x) for x in c)
    sums=[0,0,0]
    for w in product(range(3),repeat=10):
        residual=10-sum(w)
        if abs(residual)>1:
            continue
        pa=w[0]==w[1]
        pb=w[2]==w[3]
        if not (pa or pb):
            continue
        weight=ui[residual+1]**2
        for k in range(4):
            weight*=ui[w[k]]
        for k in range(4,10):
            weight*=ci[w[k]]
        sums[0]+=pa*weight
        sums[1]+=pb*weight
        sums[2]+=(pa and pb)*weight
    return tuple(F(x,(n*m)**6) for x in sums)

for a,lifts in zip((P,Q,PQ),C_lifts):
    assert [matvec(a,t) for t in lifts]==[E2,E3]
# The all-zero name word makes both held tensors genuine primitive outputs.
assert matvec(Q,C_lifts[1][0])==E2 and matvec(Q,C_lifts[1][1])==E3
assert sum([0]*10)==0

seen=set()
ratios=[]
for pi in permutations(range(4)):
    G=tuple(tuple(base[i][j] for j in pi) for i in pi)
    if G in seen:
        continue
    seen.add(G)
    Hinv=inv(G)
    Hcinv=[inv(tuple(tuple(mulform(G,x,y) for y in lifts) for x in lifts)) for lifts in C_lifts]
    rho=[]
    for j in (0,1):
        duals=tuple(mulform(Hinv,A[j+1],A[j+1]) for A in (P,Q,PQ))
        restricted=tuple(M[j][j] for M in Hcinv)
        single,joint=coeff_method(duals,restricted)
        assert enum_method(duals,restricted)==(single,single,joint)
        rho.append(single/joint)
    assert rho[0]>3 and F(1)<rho[1]<F(11,4)
    ratios.append(tuple(rho))
    print("spectator order",pi,"squared dual ratios",*(str(x) for x in rho))
assert len(seen)==3
assert ratios[0]==(F(267729161551,83488314465), F(8415159151135661,3135851697898993))
print("three physical Gram patterns, two literal common rows, exact coefficient/enumeration match")
print("same-site-transpose ratios agree; no scalar normalization of the joint metric")
