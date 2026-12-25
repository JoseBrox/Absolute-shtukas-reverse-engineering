"""Exact FD companion guards and algebra controls; no native spill measured."""
from itertools import product
from random import Random
from fractions import Fraction as F

r=1/F(48000*4000);guards=0
for n,t,lam,om,sgn in product((9,25),(1,3),(r/129,r/1024),(r/9,r/32),(-1,0,1)):
    if not 1<=t<n/2:continue
    th=sgn*lam/128
    a=-F(3,2)*r+t*om/n-th;b=F(3,2)*r+(n-t)*om/n+th
    assert a<-r/8<r/8<b
    assert -F(9,4)*r<a
    f=-lam/2+th;e=lam/2-th
    assert -r/16<f<e<r/16
    assert F(2,5)*(e-f)<=F(13,32)*lam
    guards+=1
# Exact transformed-center width test. This checks only geometry, not seed rank.
source=F(1,8000);rec=2*source;zeta=source/16
for alpha in (F(1,20),F(1,10),F(1,5),F(1,4)):
    assert zeta+source/(2*alpha)<rec/(2*alpha)

rng=Random(270604)
def rank3(cols):
    A=[list(v) for v in cols]; R=0
    for j in range(len(A[0]) if A else 0):
        k=next((k for k in range(R,len(A)) if A[k][j]%3),None)
        if k is None:continue
        A[R],A[k]=A[k],A[R]
        d=pow(A[R][j]%3,-1,3)
        for k in range(R+1,len(A)):
            c=A[k][j]*d
            A[k]=[(x-c*y)%3 for x,y in zip(A[k],A[R])]
        R+=1
    return R
tot=0
for _ in range(12):
    grids=[[[rng.randrange(3) for __ in range(3)] for i in range(4)] for d in range(2)]
    local=[]
    for cols in grids:
        increments=[rank3(cols[:i+1])-rank3(cols[:i]) for i in range(4)]
        sub={}
        for mask in range(16):
            sel=[i for i in range(4) if mask>>i&1]
            sub[mask]=(sum(increments[i] for i in sel),rank3([cols[i] for i in sel]))
        local.append(sub)
    for x,y in product(range(16),repeat=2):
        sx,rx=local[0][x];sy,ry=local[1][y]
        assert sx+sy<=rx+ry<=x.bit_count()+y.bit_count()
        tot+=1

def dot(a,x,m):return sum(u*v for u,v in zip(a,x))%m
quots=0;plus=0
for m,k in product((3,9),(0,1,2)):
    for _ in range(30):
        jrow,c1,c2,bL,bR=[[rng.randrange(m) for i in range(3)] for z in range(5)]
        Kc=[x for x in product(range(m),repeat=3)
                  if not any(dot(c,x,m) for c in (c1,c2)[:k])]
        B=lambda x:(dot(bL,x,m),dot(bR,x,m))
        Kh=[x for x in Kc if B(x)==(0,0)]
        jC={dot(jrow,x,m) for x in Kc}
        jH={dot(jrow,x,m) for x in Kh}
        bC={B(x) for x in Kc};bJ={B(x) for x in Kc if dot(jrow,x,m)==0}
        assert len(jC)*len(bJ)==len(jH)*len(bC)
        assert len({3*x%(3*m) for x in jC})==len(jC)
        assert len({3*x%(3*m) for x in jH})==len(jH)
        plus+=int(len(jC)>len(jH));quots+=1

assert guards==48 and tot==3072 and quots==180 and plus>0
print(f"FD companion: {guards} exact original band/width controls; {tot} joint-prefix algebra tests.")
print(f"{quots} exact two-collar image and paid-injection controls ({plus} nonzero relative defects).")
print("No native active spill sign or ordinary/fresh equality computed.")
