#!/usr/bin/env python3
"""Exact same-native-array checks for the AP27AC small box and price guard."""
from fractions import Fraction as F
from itertools import product

B=F(1,48000)
v0=F(2,3)
base=(F(2,3),F(3,4),F(5,6))
D0=(F(11,18),F(10,9),F(11,18))
def W(a):
    s,t,u=a
    return ((s,1-t,0),(1-s,0,u),(0,t,1-u))
def mv(A,x):
    return tuple(sum(a*b for a,b in zip(row,x)) for row in A)
def solve(A,y):
    a=[[*map(F,row),F(v)] for row,v in zip(A,y)]
    for j in range(len(a)):
        k=next(k for k in range(j,len(a)) if a[k][j])
        a[j],a[k]=a[k],a[j]
        p=a[j][j]
        a[j]=[x/p for x in a[j]]
        for k in range(len(a)):
            if k!=j:
                t=a[k][j]
                a[k]=[x-t*z for x,z in zip(a[k],a[j])]
    return tuple(row[-1] for row in a)
def rates(a,v):
    ans=list(mv(W(a),v))
    ans[1]+=2*(a[2]-a[0])
    return tuple(ans)
corners=set()
for x,u,z,d,e,f in product((-B,B),repeat=6):
    a=tuple(t+w for t,w in zip(base,(x,u,z)))
    mat=W(a)
    bias=(-F(2,3)*(x-u),F(8,3)*(x-z),-F(2,3)*(u-z))
    c=solve(mat,bias)
    delta=(d,e,f)
    v=tuple(v0+y+t for y,t in zip(c,delta))
    assert all(abs(w-v0)<=129*B for w in v)
    assert max(map(sum,mat))<F(6,5)
    drift=mv(mat,delta)
    assert rates(a,v)==tuple(w+t for w,t in zip(D0,drift))
    assert all(abs(x)<=F(6,5)*B for x in drift)
    corners.add(rates(a,v))
assert len(corners)>1
assert F(8,7)*258*B<F(1,120)
assert F(17,240)<F(9,10)*(F(1,12)-2*B)
print(f"64 exact W nonbalanced source-box corners, {len(corners)} different prime profiles")

def det(a):
    a=[list(map(int,r)) for r in a]; n=len(a)
    d,sgn=1,1
    for j in range(n-1):
        k=next((k for k in range(j,n) if a[k][j]),None)
        if k is None: return 0
        if k!=j:
            a[j],a[k]=a[k],a[j]
            sgn=-sgn
        pivot=a[j][j]
        for k in range(j+1,n):
            for l in range(j+1,n):
                num=pivot*a[k][l]-a[k][j]*a[j][l]
                assert num%d==0
                a[k][l]=num//d
            a[k][j]=0
        d=pivot
    return sgn*a[-1][-1]

d=10**6
eps=F(1,d)
rcols=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
qs=(2,3,7,2,3,7)
cols=[[a*b for a in r for b in ell] for r,q in zip(rcols,qs)
      for ell in ((1,0),(0,1),(1,1),(1,q))]
selected={0,3,8,11,16,19}
minor=[[cols[k][j] for k in sorted(selected)] for j in range(6)]
assert abs(det(minor))==42
G_scaled=[[sum((d if k in selected else 1)*c[i]*c[j] for k,c in enumerate(cols))
           for j in range(6)] for i in range(6)]
Gdet=F(det(G_scaled),d**6)
assert Gdet==F(1764377007083688519295358468483446047983,10**36)
assert F(1764)<Gdet<F(2000)
v=1-2*eps
P=(1-3*eps,1-2*eps,1-eps)
Q=(F(1,2)+eps,F(1,2)+2*eps,1-eps)
assert F(1,2)<P[0]<P[1]<P[2]<1
assert F(1,2)<Q[0]<Q[1]<Q[2]<1
Dp,Dq=rates(P,(v,)*3),rates(Q,(v,)*3)
D=(1-2*eps)*(1-eps)
D3=F(5,2)-9*eps+4*eps**2
assert Dp[0]==Dp[2]==D and Dq[1]==D3
om=21*eps-18*eps**2
assert om==6-sum(P)*(2-3*eps)
assert 6-sum(Q)*(2-3*eps)>om # baseline has maximum complete price pairing
loss=6*(1-D)+4*(F(5,2)-D3)+18*om
assert loss==F(13499989,31250000000)<F(1,1000)
assert F(2000,1764)<F(3,2)
print(f"exact native six-row price guard: det G1={Gdet}, log losses < {loss}")
