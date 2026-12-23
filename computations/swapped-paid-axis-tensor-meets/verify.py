#!/usr/bin/env python3
"""AP27Z exact literal 3-adic atom checks and weighted Boolean cap compression."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations
from math import comb

E=(1,0,0); G=(0,1,0); F=(0,0,1)
B1=(1,2,0); B2=(1,1,1); B3=(1,0,3)
Z=(0,0); O=(1,0); T=(0,1); B=(1,1)
b=Q(1,48000); v=Q(2,3); dA=Q(1,60)
Lm,Lp=(40*b/(31+36*t*b) for t in (-1,1))
Km,Kp=(16*b/(31+36*t*b) for t in (-1,1))
P0=(B1,B2,B3); P1=(E,B2,B3); P2=(E,G,B3); P3=(E,G,F)
bands=(('top',P0,P0,Q(2,3)),('upper',P1,P1,Q(1,12)-b),
       ('swept',P2,P1,2*b),('lower',P2,P2,Q(1,12)-b),
       ('bottom',P3,P3,Q(1,6)))
left=((B,B,v-Lm-dA),(T,B,Lm-Kp),(T,O,Kp+Km),(Z,O,Lp-Km),
      (Z,Z,2-v-Lp-dA),(O,O,dA),(T,T,dA))
assert sum(r for _,_,r in left)==2 and all(r>0 for _,_,r in left)

def vp(x):
    if not x: return 1000000
    x=Q(x); n,d=abs(x.numerator),x.denominator; v=0
    while n%3==0: n//=3; v+=1
    while d%3==0: d//=3; v-=1
    return v
def det(C):
    return sum((-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
               *C[0][p[0]]*C[1][p[1]]*C[2][p[2]] for p in permutations(range(3)))
def change(A,v):
    return tuple(Q(det(A[:i]+(v,)+A[i+1:]),det(A)) for i in range(3))
def pay(P,bits):
    i,j=bits; return tuple(tuple(3**(i if x==E else j if x==B3 else 0)*y for y in x) for x in P)
def check(A,C,s):
    assert vp(det(A))==0
    cols=tuple(change(A,c) for c in C)
    assert all(vp(cols[j][i])>=s[i] for i in range(3) for j in range(3))
    assert vp(det(C))==sum(s)
def lattice_eq(A,C):
    assert all(vp(t)>=0 for c in C for t in change(A,c))
    assert vp(det(A))==vp(det(C))
def atom(name,P,Q,o,n):
    if name in ('top','bottom'):
        e=lambda bits:tuple(bits[0] if c==E else bits[1] if c==B3 else 0 for c in P)
        return P,e(o),e(n)
    if name!='swept':
        if (o,n)==(T,O): return None
        A=(B3 if n==O else E,P[1],F)
        f={Z:(0,0,1),B:(1,0,2),O:(0,0,2),T:(0,0,2)}
        return A,f[o],f[n]
    if (o,n)==(T,O):
        return ((2,3,0),G,(0,1,-2)),(0,0,2),(0,2,0)
    if (o,n) in ((Z,Z),(B,B),(T,T),(T,B)):
        A=(E,G,B2)
    else:
        A=(B3,G,B2)
    T0={(Z,Z):((0,0,1),(0,1,0)),(B,B):((1,0,2),(1,2,0)),
        (T,T):((0,0,2),(0,2,0)),(T,B):((0,0,2),(1,2,0)),
        (Z,O):((0,0,1),(0,2,0)),(O,O):((0,0,2),(0,2,0))}
    return A,*T0[o,n]

w=Counter(); lam=Q(0); tw=0
for name,P,Pp,r in bands:
    for old,new,l in left:
        m=r*l/6
        res=atom(name,P,Pp,old,new)
        if res is None:
            t=P[1]; lattice_eq((E,t,(0,0,9)),pay(P,old))
            lattice_eq((B3,t,(0,0,9)),pay(Pp,new))
            assert vp(det((E,t,F)))==0 # literal common ambient basis
            w[0,0]+=m; lam+=2*m; tw+=1
        else:
            A,z,zp=res
            check(A,pay(P,old),z); check(A,pay(Pp,new),zp)
            for i,j in zip(z,zp): w[i,j]+=m
assert tw==2 and sum(w.values())+lam==1
assert lam==(Q(1,6)-2*b)*(Km+Kp)/3>0
filling=Counter(w); filling[1,1]+=lam
mu=Q(5,27)
assert sum(i*t for (i,j),t in filling.items())==sum(j*t for (i,j),t in filling.items())==mu
v0=sum((i-mu)**2*t for (i,j),t in filling.items())
v1=sum((j-mu)**2*t for (i,j),t in filling.items())
cov=sum((i-mu)*(j-mu)*t for (i,j),t in filling.items())
print('35 true original cells (2 twisted), λ =',lam)
print('scalar-law covariance with twisted slots filled by (1,1):',v0,v1,cov)
print('auxiliary difference variance plus twist:',v0+v1-2*cov+lam)

def valuation_matrix(C,H):
    """Ordinary matrix already built; unit elimination on reductions verifies its Smith caps."""
    M=3**H
    C=[[v%M for v in row] for row in C]
    values=[]
    n=len(C)
    for h in range(H):
        while n:
            hit=next(((i,j) for i in range(n) for j in range(n) if C[i][j]%3),None)
            if hit is None: break
            i,j=hit; C[0],C[i]=C[i],C[0]
            if j:
                for row in C: row[0],row[j]=row[j],row[0]
            u=pow(C[0][0],-1,M); new=[]
            for row in C[1:]:
                v=row[0]*u%M
                new.append([(s-v*t)%M for s,t in zip(row[1:],C[0][1:])])
            C=new; n-=1; values.append(h)
        if not n: break
        assert all(t%3==0 for row in C for t in row)
        C=[[t//3 for t in row] for row in C]; M//=3
    return values+[H]*n

def cap(E,h): return sum(min(h,e) for e in E)
def bitcount(i):return bin(i).count("1")
def shift(m,a,b,s):return max(a+s,b+m-s)
def raw(m,a,b):
    return [[3**(bitcount(i)+shift(m,a,b,bitcount(j))) if i&j==i else 0
             for j in range(2**m)] for i in range(2**m)]
def small(m,a,b,j):
    d=m-2*j
    return [[3**(j+k+shift(m,a,b,j+i))*comb(d-k,i-k) if k<=i else 0
             for i in range(d+1)] for k in range(d+1)]
def logs(x):
    r=0; s=1
    while s<x:s*=3;r+=1
    return r
checks=0; changes=0
for m in range(7):
    for a,b0 in ((0,0),(1,0),(0,3),(3,3),(1,4)):
        H=2*m+max(a,b0)+1
        E=valuation_matrix(raw(m,a,b0),H)
        E1=[]; E2=[]; ell=logs(m+1)
        for j in range(m//2+1):
            d=m-2*j
            mult=comb(m,j)-(comb(m,j-1) if j else 0)
            s=sorted(shift(m,a,b0,j+i) for i in range(d+1))
            pred=[j+k+x for k,x in enumerate(s)]
            block=valuation_matrix(small(m,a,b0,j),H)
            assert all(0<=sum(block[:r])-sum(pred[:r])<=r*ell for r in range(d+2))
            E1+=block*mult; E2+=pred*mult
        assert len(E)==len(E1)==len(E2)==2**m and max(E)<H
        assert sum(E)==sum(E1)==sum(E2) # equal uncapped means
        for h in range(H+1):
            assert abs(cap(E,h)-cap(E1,h))<=4*ell*2**m
            assert 0<=cap(E1,h)-cap(E2,h)<=ell*2**m
            changes+=cap(E,h)!=cap(E2,h)
            checks+=1
print('weighted Boolean exact capped comparisons:',checks,'; nontrivial approximate gaps:',changes)
