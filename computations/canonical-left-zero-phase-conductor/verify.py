#!/usr/bin/env python3
"""AP27AI: independent ordinary-elimination check of the weighted canonical left projection formula."""
from fractions import Fraction as Q
from itertools import permutations, product
from math import floor, prod
def det(cols):
    n=len(cols)
    if n==0:return 1
    return sum((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
               *prod(cols[j][p[j]] for j in range(n)) for p in permutations(range(n)))
def tensor(a,b):return tuple(x*y for x in a for y in b)
def ind3(cols,H):
    mod=3**H
    C=[[n%mod for n in r] for r in zip(*cols)]
    ell=0
    for depth in range(H):
        while C:
            h=next(((i,j) for i,r in enumerate(C) for j,v in enumerate(r) if v%3),None)
            if h is None:break
            i,j=h;C[i],C[0]=C[0],C[i]
            if j:
                for r in C:r[0],r[j]=r[j],r[0]
            z=pow(C[0][0],-1,mod)
            C=[[(u-r[0]*z*v)%mod for u,v in zip(r[1:],C[0][1:])] for r in C[1:]]
            ell+=depth
        if not C:return ell
        C=[[x//3 for x in r] for r in C];mod//=3
    return ell+H*len(C)
def rank3(cols):
    A=[[x%3 for x in c] for c in cols]; r=0
    for j in range(4):
        k=next((k for k in range(r,len(A)) if A[k][j]),None)
        if k is None:continue
        A[k],A[r]=A[r],A[k]; v=pow(A[r][j],-1,3)
        for k in range(r+1,len(A)):
            u=A[k][j]*v%3
            if u:A[k]=[(x-u*y)%3 for x,y in zip(A[k],A[r])]
        r+=1
    return r
E=tuple(tuple(int(i==j) for i in range(4)) for j in range(4))
F1=E;F2=E[::-1]
A=Q(1);V=Q(1,2)
checks=0; nonzero=0; overlaps=0
for k,l,T,x,y in product((-1,0,1,3),(-1,1),(6,8,12,24),
                           (Q(1,100),Q(1,32),Q(1,16),Q(3,32)),
                           (Q(1,100),Q(1,64),Q(1,32))):
    F3=((1,0,k,1),(0,1,l,0),E[2],E[0])
    for F,G in ((F1,F2),(F1,F3),(F2,F3)):
        for r in range(5):assert abs(det(F[:r]+G[:4-r]))==1
    vals=(A+y,V-x,-V+x,-A-y)
    hs=tuple(T*(s+offset) for offset in (A,-A,-V,V) for s in vals)
    B=lambda p: tuple(tensor(col,v) for col,phys in (((1,0),F1),((0,1),F2),((1,1),F3),((1,p),F1)) for v in phys)
    B1,B3=B(1),B(3)
    P=lambda v:tuple(c for c,s in zip(F1,vals) if s>=-v)
    R=lambda v:tuple(c for c,s in zip(F3,vals) if s>=v)
    Qf=lambda v:tuple(c for c,s in zip(F2,vals) if s>=v)
    bd=sorted({Q(0),Q(1),*((-h)%1 for h in hs)})
    for lo,hi in zip(bd,bd[1:]):
        z=(lo+hi)/2
        h=tuple(floor(s+z) for s in hs); d=max(h)
        m1=[[3**(d-v)*s for s in col] for v,col in zip(h,B1)]
        m3=[[3**(d-v)*s for s in col] for v,col in zip(h,B3)]
        actual=ind3(m3,d-min(h)+12)-ind3(m1,d-min(h)+12)
        a=z/T;b=(1-z)/T
        C0=P(V+a);C1=P(V-b);PP=P(A+a);QQ=Qf(A-a);RR=R(V-a)
        EE=tuple(c for c in PP if c in QQ)
        loE=tuple(c for c in P(A) if c in QQ)
        hiE=tuple(c for c in PP if c in Qf(A))
        assert set(EE)==set(loE)|set(hiE) and not set(loE)&set(hiE)
        D=RR+C1
        gamma=rank3(EE+D)-rank3(D)
        overlaps+=rank3(loE+D)+rank3(hiE+D)-2*rank3(D)>gamma
        assert gamma>=0 and gamma<=min(len(EE),4-rank3(D))
        assert z<Q(1,2) or gamma==0
        baseline=len(P(V-min(a,b)))
        assert actual==baseline-gamma
        nonzero+=gamma>0
        checks+=1
print(checks,'weighted original left q=3 versus unit phase cases;',nonzero,'positive projection terms in controls')
print(overlaps,'overlap confirmations among upper halves in these finite controls (zero allowed).')
