#!/usr/bin/env python3
"""EC exact endpoint guards and finite algebra; not a native W transition."""
from fractions import Fraction as Q
from itertools import product
from math import gcd
from random import Random

B=Q(1,48000);D=B;r=D/4000
assert Q(5,6)*r<2*r*Q(17,30)
assert Q(2,5)*Q(5,2)*r<B and Q(2,5)*2*r<B and Q(2,5)*D/2<B
guards=0
for ratio,ph in product((130,256,512,1024),(0,1,-1,2,-2)):
    delta=r/ratio; theta=ph*delta/256; tau=-r+theta
    aa=(-5*r/2,r/2,-3*r/2-delta,r/2+delta)
    def H(e):
        v=[aa[i] for i in e]
        return min(v)-tau,max(v)+tau
    L,O,A=H((0,1)),H((1,2)),H((2,3))
    assert O==(max(L[0],A[0]),min(L[1],A[1]))
    assert L[0]<A[0]<L[1]<A[1]
    assert H(range(4))==(L[0],A[1])
    assert L[0]<-9*r/8<-7*r/8<A[0]
    assert A[0]<-r/2-delta/2<-r/2+delta/2<A[1]
    assert -r/2-2*delta<A[0]<A[1]<-r/2+2*delta
    assert -r+theta<-r/8<r/8<r-theta
    guards+=1
print(f"{guards} exact compensated and actual same-T/end-anchor endpoint guards.")

rng=Random(270829)
def addv(v,w,m):
    return tuple((a+b)%m for a,b in zip(v,w))
def add(S,T,m):
    return {addv(v,w,m) for v in S for w in T}
def proj(S,D):
    return {tuple(x if i in D else 0 for i,x in enumerate(v)) for v in S}
def span(gens,m,d):
    S={(0,)*d}
    for v in gens:
        S=add(S,{tuple(k*x%m for x in v) for k in range(m)},m)
    return S
def paid(v,m):
    return tuple(3*x%m for x in v)

anchor_controls=0
for m in (2,3,4,5,9):
    for _ in range(32):
        A=rng.choice(({0},{0,1},{1,2},set()))
        B=set(range(3))-A
        draw=lambda:paid(tuple(rng.randrange(m) for i in range(3)),m)
        M=span((draw(),draw()),m,3)
        E=add(M,span((draw(),),m,3),m)
        P=set(product(range(0,m,gcd(3,m)),repeat=3))
        PA,PB=proj(P,A),proj(P,B)
        Q0={q for q in P if next(iter(proj({q},A))) in proj(E,A)}
        candidates=list(Q0)
        S=add(M,span((rng.choice(candidates),rng.choice(candidates)),m,3),m)
        MA=proj(M,A); SA=proj(S,A); EA=proj(E,A)
        assert S<=Q0 and M<=S
        assert len(S)*len(M&PB)*len(MA)==len(M)*len(S&PB)*len(SA)
        old=Q(len(E)*len(PB),len(M))
        new=Q(len(EA)*len(PB),len(M))
        assert Q(len(S),len(M))<=new<=old
        assert old/new==len(E&PB)
        for q in S:
            if proj({q},A)<=MA:
                qA=next(iter(proj({q},A)))
                residuals={tuple((a-b)%m for a,b in zip(q,w))
                            for w in M if proj({w},A)=={qA}}
                assert residuals<=S&PB and len(residuals)==len(M&PB)
        anchor_controls+=1
print(f"{anchor_controls} exact anchor quotient, carried ambiguity and strict-credit formula controls.")

two=0
for m in (2,3,4,5,9):
    for _ in range(24):
        coeff=[[rng.randrange(m) for k in range(2)] for i in range(3)]
        T=list(product(range(m),repeat=2))
        H={z:paid(tuple(sum(a*b for a,b in zip(row,z)) for row in coeff),m) for z in T}
        A={1,2}; L={0,1}; O=A&L
        MA=proj(set(H.values()),A); ML=proj(set(H.values()),L)
        X={v for v in product(range(m),repeat=3)
             if proj({v},A)<=MA and proj({v},L)<=ML}
        K=lambda D:{z for z in T if all(H[z][i]==0 for i in D)}
        KO,KA,KL=map(K,(O,A,L))
        residual=proj({H[z] for z in KO},L)
        assert X==add(set(H.values()),residual,m)
        assert len(X)*len(add(KA,KL,m))==len(set(H.values()))*len(KO)
        two+=1
print(f"{two} exact finite same-source two-patch algebra controls.")
print("No finite control estimates a physical W kernel sum or a native AV image.")
