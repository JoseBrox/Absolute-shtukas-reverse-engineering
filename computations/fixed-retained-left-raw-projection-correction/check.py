#!/usr/bin/env python3
"""Finite arithmetic controls for the fixed-left native projection proof.
No generated matrices are claimed to be a native EX realization."""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm

def vp(x, p):
    assert x>0
    s=0
    while x%p==0:
        x//=p; s+=1
    return s

def span(words, q):
    out={(0,0)}
    for u,v in words:
        out={( (x+j*u)%q, (y+j*v)%q ) for x,y in out for j in range(q)}
    return out

M=((1,-1,0,0,0),(1,0,-1,-1,0),(0,0,1,0,-1))
G=[[sum(a*b for a,b in zip(u,v)) for v in M] for u in M]
sgn=((0,1,2,1),(1,2,0,1),(2,0,1,1),(0,2,1,-1),(1,0,2,-1),(2,1,0,-1))
det3=lambda X:sum(s*X[0][i]*X[1][j]*X[2][k] for i,j,k,s in sgn)
assert det3(G)==8
assert abs(det3([[r[j] for j in (1,3,4)] for r in M]))==1

def cuts(x, theta):
    return (-x/16-theta,x/16+theta,1-theta,x+theta,x-theta)
anch=0
for k, theta in product(range(7),[F(-1,37), F(0), F(1,43)]):
    n=9*3**k; s=F(4,9); t=s+F(1,n)
    assert n*s==4*3**k and n*t==4*3**k+1 and t<=F(5,9)
    A=cuts(s,theta)
    B=A[:-1]+(cuts(t,theta)[-1],)
    assert tuple(B[j]-A[j] for j in range(5))==(0,0,0,0,F(1,n))
    anch+=1

control=0
for p, h in product((2,3,5),(1,2,3)):
    if p==5 and h==3:continue
    q=p**h
    cases=[]
    for d,c,b in product((1,2,3,4,6),(1,2,3,4),(0,1,2)):
        a0=gcd(gcd(d,b),c)
        cases.append((((d,0),(b,c)),(d,0),c,c*lcm(q//gcd(q,c),gcd(d,q)//gcd(b,gcd(d,q))), (d,c,a0),True))
    for d,c,b in product((1,2,3,4),(1,2,3,4),(1,2)):
        if gcd(b,c)==1:cases.append((((d*b,d*c),),None,d*c,d*c*q//gcd(q,d),(d,c,0),False))
    for words,j,m,projPrimitive,(d,c,a0),fullrank in cases:
        V=span(words,q)
        VJ=sum(v==0 for u,v in V)
        jcap=q//gcd(q,j[0]) if j else 1
        assert VJ%jcap==0
        k=vp(VJ//jcap,p)
        qpart=lcm(q,m)
        assert projPrimitive%qpart==0 and k==vp(projPrimitive//qpart,p)
        if fullrank:
            a,b,c0=vp(d,p), vp(c,p), vp(a0,p)
            tQ,tT,tS=(a,), (c0,a+b-c0), (b,)
            tE,tR=(),(b,)
        else:
            a,b=vp(d,p),vp(c,p)
            tQ,tT,tS=(),(a,),(a+b,)
            tE,tR=(b,),(a,)
        cap=lambda es:sum(min(h,e) for e in es)
        tail=lambda es,H:sum(max(0,e-H) for e in es)
        full=lambda es:sum(es)
        assert k==cap(tQ)-cap(tT)+cap(tS)
        assert full(tQ)-full(tT)+full(tS)==full(tE)
        assert k-full(tE)==-tail(tQ,h)+tail(tT,h)-tail(tS,h)
        assert 0<=k<=cap(tQ)+cap(tE)
        for H in range(h//2+1):
            assert tail(tS,2*H)<=tail(tR,H)+tail(tE,H)
            assert abs(k-full(tE))<=3*tail(tT,H)+tail(tE,H)
        control+=1
print("signed CQ matrix Gram determinant 8; negative unit-column determinant 1")
print("retained actual address and one-column direction controls",anch)
print("exact projected-kernel/rank-subtraction/intrinsic-tail controls",control)
print("scope: algebra and address checks only; no native normalized prime values or moving summed bound")
