#!/usr/bin/env python3
"""EV: exact original EM interval guards and separate finite module controls."""
from fractions import Fraction as F
from itertools import product
from math import lcm

def grid(m): return [F(i,m-1) for i in range(m)]
def bands(s, theta, delta=F(1,200)):
    return delta*s/4-theta, delta+(1-delta)*s+theta
def ceil(x): return -(-x.numerator//x.denominator)
geometry = grouped = 0
for m, L, theta in product(range(2,26),range(2,17),[F(-1,51200),F(0),F(1,51200)]):
    F_ = grid(L)
    envelopes = {}
    for s in F_:
        k=ceil(s*(m-1)); z=F(k,m-1)
        A,B=bands(s,theta),bands(z,theta)
        assert s<=z and (z-s)*max(1,m-1)<1 and A[0]<=B[0]<A[1]<=B[1]
        if s in (0,1) or z==s:
            assert A==B
            continue
        E=(A[0],B[0])
        assert -theta<=E[0]<E[1]<=F(1,800)-theta
        previous=envelopes.get(k)
        if previous is None: envelopes[k]=E
        else:
            assert previous[1]==E[1]
            envelopes[k]=(min(previous[0],E[0]),E[1])
            grouped+=1
    strips=[envelopes[k] for k in sorted(envelopes)]
    assert all(x[1]<=y[0] for x,y in zip(strips,strips[1:]))
    assert sum((b-a for a,b in strips),F(0))<=F(1,800)*min(F(1),F(L-2,m-1))
    u=lcm(m-1,L-1)
    assert all((s*u).denominator==1 for s in grid(m)+F_)
    geometry+=1

# Small integral module controls, NOT realizations of the W word lattice.
def use(x,I): return tuple(x[i] for i in I)
def plus(x,y,N): return tuple((a+b)%N for a,b in zip(x,y))
def reduced(V,N): return {tuple(a%N for a in v) for v in V}
def module(p,e,sigs):
    N=p**e; d=len(sigs[0])
    C={(0,)*d}
    for v in sigs:
        C={plus(a,tuple(t*b for b in v),N) for a in C for t in range(N)}
    # Ordinary source also has N times each coordinate as a literal free column.
    return C
def compat(C,allheads,d,N):
    images=[{use(x,I) for x in C} for I in allheads]
    return {x for x in product(range(N),repeat=d)
            if all(use(x,I) in V for I,V in zip(allheads,images))}
def powerlen(n,p):
    k=0
    while n>1 and n%p==0: k+=1; n//=p
    assert n==1
    return k
def ell(V,p): return powerlen(len(V),p)
def delta_floors(C,heads,N,j,p):
    overlaps=[tuple(x for x in A if x in B) for A,B in zip(heads,heads[1:])]
    size=sum(map(len,overlaps))
    O=[{use(x,I) for x in C} for I in overlaps]
    prodO={sum(v,()) for v in product(*O)}
    deltaP={(0,)*size}; observed={(0,)*size}
    for i,A in enumerate(heads):
        here={use(x,A) for x in C}
        maps={}
        for x in here:
            ext=dict(zip(A,x))
            maps[x]=tuple(ext.get(k,0)*(int(i==b)-int(i==b+1))%N
                          for b,I in enumerate(overlaps) for k in I)
        deltaP={plus(x,y,N) for x in deltaP for a,y in maps.items()
                                if all(t%(p**j)==0 for t in a)}
        observed={plus(x,y,N) for x in observed for y in set(maps.values())}
    assert observed==prodO
    return O,prodO,deltaP

def from_scores(m, cuts):
    return [tuple(i for i,x in enumerate(cuts) if s<x<=2+2*s) for s in grid(m)]
matrices=[
    (2,3,((1,2,1,0),(0,0,0,1))),
    (2,3,((1,4,0,1),(0,-2,1,0))),
    (2,3,((1,4,1,0),(0,0,0,1))),
    (3,2,((1,3,1,0),(0,0,0,1))),
    (3,2,((1,-3,0,1),(0,3,1,0))),
    (3,2,((1,3,1,1),(0,0,0,1))),
]
checks=cases=positive=0
for p,e,sigs in matrices:
    N=p**e; d=len(sigs[0]); C=module(p,e,sigs)
    for heads in [[(0,1),(1,2,3)],[(0,1,2),(1,2),(1,2,3)],[(0,1),(1,2),(1,2,3)]]:
        Qfull=compat(C,heads,d,N)
        for j in range(1,e+1):
            ordj=reduced(Qfull,p**j)
            O,CO,deltaP=delta_floors(C,heads,N,j,p)
            for J in range(j,e+1):
                hi=reduced(compat(reduced(C,p**J),heads,d,p**J),p**j)
                assert ordj<=hi
                COJ={x for x in CO if all(a%(p**J)==0 for a in x)}
                carry=ell(COJ,p)-ell(COJ&deltaP,p)
                assert carry==ell(hi,p)-ell(ordj,p)
                k=J-j
                tail=sum(j*len(next(iter(V)))-ell(reduced(V,p**J),p)+ell(reduced(V,p**k),p) for V in O)
                assert carry<=tail
                checks+=1
                positive+=carry>0

    cuts=(F(1,3),F(4,5),F(3,2),F(16,5))
    for m,L in [(2,4),(3,5),(4,6),(5,3),(6,2)]:
        G,Fs=from_scores(m,cuts),from_scores(L,cuts)
        U=G+Fs
        QG,QF,QU=[compat(C,A,d,N) for A in [G,Fs,U]]
        by={}
        for s,A in zip(grid(L),Fs):
            b=ceil(s*(m-1));B=G[b]
            by.setdefault(b,[]).append(A)
        for J in range(1,e+1):
            CJ=reduced(C,p**J); mod=p**J
            charged=0
            for b,As in by.items():
                B=G[b]; E=tuple(sorted(set.union(set(),*(set(A) for A in As))-set(B)))
                Z=compat(CJ,[B],d,mod)
                K=compat(CJ,[B]+As,d,mod)
                base=len({tuple(x[i] for i in range(d) if i not in E) for x in K})
                assert base==len({tuple(x[i] for i in range(d) if i not in E) for x in Z})
                assert ell(Z,p)-ell(K,p)<=J*len(E)
                charged+=len(E)
            VG,VF,VU=[compat(CJ,A,d,mod) for A in [G,Fs,U]]
            assert ell(VG,p)-ell(VU,p)<=J*charged
            for j in range(1,J+1):
                Hj=p**j
                qG,qF,qU=[reduced(Q,Hj) for Q in [QG,QF,QU]]
                hG,hF,hU=[reduced(V,Hj) for V in [VG,VF,VU]]
                assert qU<=qG<=hG and qU<=qF<=hF and hU<=hF and hU<=hG
                assert ell(hG,p)-ell(qG,p)<=ell(hF,p)-ell(qF,p)+ell(qF,p)-ell(qU,p)+J*charged
                cases+=1

assert positive>0 and grouped>0
print(f"EV {geometry} exact EM interval/reference comparisons, {grouped} grouped-cell insertions.")
print(f"EV {checks} exact finite floor/carry cases ({positive} positive) and {cases} two-stage comparisons.")
print("EV actual right-successor slivers inside one missed endpoint; controls are not finite W models.")
