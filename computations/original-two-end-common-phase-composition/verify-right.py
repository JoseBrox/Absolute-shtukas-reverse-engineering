#!/usr/bin/env python3
"""Exact AK right-only controls with original right signs and genuine earlier spill."""
from fractions import Fraction as F
from itertools import product, permutations
from math import floor, gcd

def det(cols):
    n=len(cols)
    if n==0:return 1
    return sum((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
               *mul(cols[j][p[j]] for j in range(n)) for p in permutations(range(n)))
def mul(xs):
    a=1
    for x in xs:a*=x
    return a
def tensor(a,b):return tuple(x*y for x in a for y in b)
def ind3(cols,H):
    mod=3**H
    C=[[n%mod for n in r] for r in zip(*cols)]
    ell=0; depth=0
    while C and depth<H:
        h=next(((i,j) for i,r in enumerate(C) for j,v in enumerate(r) if v%3),None)
        if h is None:
            g=gcd(*(n for r in C for n in r))
            if not g:return ell+H*len(C)
            div=1
            while g%3==0:
                g//=3;div*=3;depth+=1
            if depth>=H:return ell+H*len(C)
            C=[[x//div for x in r] for r in C];mod//=div
            continue
        i,j=h;C[i],C[0]=C[0],C[i]
        if j:
            for r in C:r[0],r[j]=r[j],r[0]
        z=pow(C[0][0],-1,mod)
        C=[[(u-r[0]*z*v)%mod for u,v in zip(r[1:],C[0][1:])] for r in C[1:]]
        ell+=depth
    return ell+H*len(C)

E=tuple(tuple(int(i==j) for i in range(8)) for j in range(8))
def add(*vs):return tuple(sum(a) for a in zip(*vs))
R=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
qs=(2,3,7,2,3,7)
t=(F(1,2),F(1),F(3,2))
# Original same-pair uncentered old left scores, the second columns literal.
A=(F(95,100),F(92,100),F(9,10)); V=(F(50,100),F(49,100),F(51,100))
c=tuple(j-A[2] for j in A)
checks=0
phase_gain={'Q':F(0),'P':F(0)}
validated=set()
for k,T,x,y,mode in product((1,3),(24,40),(F(1,96),F(1,48)),(F(1,96),F(1,32)),('Q','P')):
    z0=F(1,100) # reverse terminal plus piece is near its original t3 cut
    rs=[E[7-j] if j<4 else add(E[j],E[7-j]) for j in range(8)]
    rs[5]=add(rs[5],tuple(k*n for n in E[4]))
    rs[6]=add(rs[6],E[4])
    if k not in validated:
        for j in range(9):
            assert abs(det(E[:j]+tuple(rs[j:])))==1
            assert abs(det(E[j:]+tuple(rs[8-j:])))==1
        validated.add(k)
    positive=(F(2),t[2]+z0,t[2]-y,t[0]+x)
    vals=positive+tuple(-v for v in reversed(positive))
    assert tuple(sorted(vals,reverse=True))==vals
    cols=[]; sc=[]; expected_terms=[]
    for i,rc in enumerate(R):
        j=i//2
        if i%2==0:
            rr=E; ys=tuple(v+t[j] for v in vals)
        else:
            rr=E[::-1] if j==2 else tuple(reversed(rs))
            ys=tuple(v-t[j] for v in vals)
        if mode=='Q':
            # Common literal label-2 column on the physical Q_{A1} tail.
            left=((2,(1,),F(2)-A[2]),)
        else:
            # One original central paid cell. First/second literal left pivots.
            left=((1,(1,0),A[j]+c[j]),(4,(1,qs[i]),V[j]+c[j]))
        for ell,lc,h0 in left:
            for rv,v in zip(rr,ys):
                cols.append((v>=0,tensor(rc,tensor(lc,rv)),T*(v+h0)))
            if i in (1,4):
                gap=x if i==1 else y
                d=1+int(ell==4)
                expected_terms.append((d,T*(gap+h0),T*(-gap+h0)))
    bd=sorted({F(0),F(1),*((-h)%1 for _,_,h in cols)})
    for a,b in zip(bd,bd[1:]):
        p=(a+b)/2
        hs=[floor(h+p) for _,_,h in cols]; hm=max(hs)
        all_cols=[tuple(3**(hm-h)*v for v in col) for (_,col,_),h in zip(cols,hs)]
        old_cols=[v for ((keep,_,_),v) in zip(cols,all_cols) if keep]
        assert len(old_cols)==len(old_cols[0])
        base=hm-min(hs)+12
        loss=ind3(old_cols,base)-ind3(all_cols,base)
        predicted=sum(max(0,d+floor(lo+p)-floor(hi+p)) for d,hi,lo in expected_terms)
        assert loss==predicted,(k,T,x,y,mode,p,loss,predicted)
        checks+=1
        phase_gain[mode]+=(b-a)*loss
print(checks,'exact ordinary native right-only phase checks; nonzero true terminal spill in both directions')
print('held common label-2 and central paid two-pivot controls; unnormalized summed phase gains',phase_gain)


def det_bareiss(cols):
    A=[list(r) for r in zip(*cols)]
    sign,prev=1,1
    for j in range(len(A)-1):
        q=next((k for k in range(j,len(A)) if A[k][j]),None)
        if q is None:return 0
        if q!=j:A[j],A[q]=A[q],A[j];sign=-sign
        for i in range(j+1,len(A)):
            for k in range(j+1,len(A)):
                v=A[i][k]*A[j][j]-A[i][j]*A[j][k]
                assert v%prev==0
                A[i][k]=v//prev
            A[i][j]=0
        prev=A[j][j]
    return sign*A[-1][-1] if A else 1

E2=tuple(tuple(int(i==j) for i in range(12)) for j in range(12))
t2checks=0
for k in (1,3):
    R2=[E2[11-j] if j<6 else add(E2[j],E2[11-j]) for j in range(12)]
    R2[9]=add(R2[9],tuple(k*z for z in E2[6]),E2[8])
    R2[10]=add(R2[10],E2[6],E2[9])
    for j in range(13):
        assert abs(det_bareiss(E2[:j]+tuple(R2[j:])))==1
        assert abs(det_bareiss(E2[j:]+tuple(R2[12-j:])))==1
    for ratio,x,y,mode in product((1,3),(F(1,600),F(1,360)),(F(1,720),F(1,300)),('Q','P')):
        TR=180; TL=F(TR,ratio); delta=F(1,480)
        pos=(F(2),t[2]+delta,t[2]-y,t[1]+delta,t[1]-delta,t[0]+x)
        vals=pos+tuple(-v for v in reversed(pos))
        cols=[]; expected_terms=[]
        for i,rc in enumerate(R):
            j=i//2
            if i%2==0:
                rr=E2; yr=tuple(v+t[j] for v in vals)
            else:
                rr=E2[::-1] if j==2 else tuple(reversed(R2))
                yr=tuple(v-t[j] for v in vals)
            assert j!=1 or yr.count(-delta)==1 # both genuine off-source t2 collars exist
            if mode=='Q':
                left=((2,(1,),F(2)-A[2]),)
            else:
                left=((1,(1,0),A[j]+c[j]),(4,(1,qs[i]),F(1,2)+c[j]))
            for ell,lc,h0 in left:
                for rv,v in zip(rr,yr):
                    cols.append((v>=0,tensor(rc,tensor(lc,rv)),TR*v+TL*h0))
                if i in (1,4):
                    gap=x if i==1 else y
                    d=1+int(ell==4)
                    expected_terms.append((d,TR*gap+TL*h0,-TR*gap+TL*h0))
        bd=sorted({F(0),F(1),*((-h)%1 for _,_,h in cols)})
        for a,b in zip(bd,bd[1:]):
            p=(a+b)/2
            hs=[floor(h+p) for _,_,h in cols]; hm=max(hs)
            all_cols=[tuple(3**(hm-h)*v for v in col) for (_,col,_),h in zip(cols,hs)]
            old_cols=[v for ((keep,_,_),v) in zip(cols,all_cols) if keep]
            assert len(old_cols)==len(old_cols[0])
            base=hm-min(hs)+12
            loss=ind3(old_cols,base)-ind3(all_cols,base)
            predicted=sum(max(0,d+floor(lo+p)-floor(hi+p)) for d,hi,lo in expected_terms)
            assert loss==predicted,(k,ratio,x,y,mode,p,loss,predicted)
            t2checks+=1
print(t2checks,'additional exact phases including both true t2 collars, near-t3 spill, ratios 1 and 3')
