#!/usr/bin/env python3
"""Exact two-terminal phase, nonlinear gluing, and complete K5 controls."""
from itertools import combinations, permutations, product
from math import gcd, prod
from random import Random
from fractions import Fraction as Q
from pathlib import Path
from runpy import run_path


def rank(space):
    return len(space).bit_length()-1


def span(V,x):
    return V|{v^x for v in V}


def unresolved(weights,center,N,K):
    m=len(weights)
    fixed={i for i in range(m) if center is not None and center+weights[i]<N}
    edges={(i,j) for i,j in combinations(range(m),2) if weights[i]+weights[j]<K}
    C={i for e in edges for i in e}
    V={0}
    for i in fixed:
        V=span(V,1<<i)
    d=rank(V)
    for i,j in edges:
        V=span(V,(1<<i)^(1<<j))
    expected=0 if not C else len(C-fixed)-int(not (C&fixed))
    assert rank(V)-d==expected
    if C:
        root=min(C,key=lambda i:weights[i])
        assert all(tuple(sorted((i,root))) in edges for i in C-{root})
    if center is not None and weights:
        # This extra triangle depth is sufficient for all active vertices.
        extra=max(0,center-min(weights))
        assert all(center+weights[i]<K+extra for i in C)
    return expected


def det(M,S=None):
    if S is None:S=tuple(range(len(M)))
    return sum((-1)**sum(order[i]>order[j] for i,j in combinations(range(len(order)),2))*
               prod(M[i][j] for i,j in zip(S,order)) for order in permutations(S))


def fan(a,b,w,L):
    n=len(L)
    M=[[0]*(n+2) for _ in range(n+2)]
    M[0][0],M[1][1],M[0][1],M[1][0]=a,b,w,w
    for i,(d,x,y,s) in enumerate(L,2):
        M[i][i]=d;M[i][0]=M[0][i]=x;M[i][1]=M[1][i]=y*s
    return M


def schur(a,b,w,L):
    d=prod(l[0] for l in L)
    al=a-sum(Q(x*x,e) for e,x,y,s in L)
    be=b-sum(Q(y*y,e) for e,x,y,s in L)
    gam=w-sum(Q(s*x*y,e) for e,x,y,s in L)
    return d*(al*be-gam*gam)


def crt(target,moduli):
    a,M=0,1
    for b,N in zip(target,moduli):
        assert gcd(M,N)==1
        a+=M*((b-a)*pow(M,-1,N)%N)
        M*=N
    return a,M


def vp(n,p):
    if not n:return 10**6
    r=0
    while n%p==0:
        n//=p;r+=1
    return r


def nonlinear_gluing():
    chars=tuple((1,x,y) for x,y in product((1,-1),repeat=2))
    modules=(16,3,5,7)
    cs=[crt(tuple(ch[i] for ch in chars),modules)[0] for i in range(3)]
    P=prod(modules)
    a,b=4,sum(c*c for c in cs)+1+2*P
    coeffs=[fan(a,b,0,[(1,1,c,s) for c,s in zip(cs,ch)]) for ch in chars]
    Ds=[det(M) for M in coeffs]
    assert all(Ds)
    for S in (S for r in range(1,4) for S in combinations(range(5),r)):
        assert len({det(M,S) for M in coeffs})==1
    allowed=[]
    for i,(p,e,k) in enumerate(((2,2,7),(3,1,1),(5,1,1),(7,1,1))):
        choices={j for j,D in enumerate(Ds) if e*vp(D,p)>=k}
        assert choices==set(range(4))-{i}
        allowed.append(choices)
    assert not set.intersection(*allowed)
    assert all(len(set.intersection(*(allowed[j] for j in range(4) if j!=i)))==1
               for i in range(4))
    # Complete K5 by true nonzero integral edges at depth beyond all tests.
    # The full K5 cycle space surjects onto the four fan classes by restriction.
    H=prod(modules)
    extra=((0,1),(2,3),(2,4),(3,4))
    for j,M in enumerate(coeffs):
        for ss in product((1,-1),repeat=4):
            B=[r.copy() for r in M]
            for (u,v),s in zip(extra,ss): B[u][v]=B[v][u]=s*H
            D=det(B)
            for p,e,k in ((2,2,7),(3,1,1),(5,1,1),(7,1,1)):
                assert min(k,e*vp(D,p))==min(k,e*vp(Ds[j],p))
    return cs,Ds


def wild_controls():
    base=run_path(str(Path(__file__).with_name("check-witt-ramified-triangle-phase.py")))
    add,mul,scale,integ,val=(base[x] for x in ("wa","wm","ws","wi","wv"))
    pi=((1,1),(0,0));om=((0,0),(1,0))
    pi4=mul(mul(pi,pi),mul(pi,pi));pi5=mul(pi4,pi)
    # Choose the phase-independent central Schur product to be 17.
    # The three non-consensus classes pass, swap to the single consensus
    # class after a depth-4 rational-residue shift, or all fail over F4.
    for perturb,wanted in ((integ(0),{1,2,3}),(pi4,{0}),(mul(pi4,om),set()),(mul(pi5,om),{1,2,3})):
        good=set()
        for i,(a,b) in enumerate(product((1,-1),repeat=2)):
            signed_sum=add(integ(1+a+b),perturb)
            D=add(integ(17),scale(mul(signed_sum,signed_sum),-1))
            if val(D,2)>=7:good.add(i)
        assert good==wanted


def pentagon_fixture():
    D=run_path(str(Path(__file__).with_name("check-witt-ramified-triangle-phase.py")))
    mul,add,scale,vp_=D["gmul"],D["gadd"],D["gscale"],D["vp"]
    E=list(combinations(range(5),2))
    weights=(3,0,5,9,7,8,6,0,14,1)
    pi=[(1,0)]
    for k in range(14):pi.append(mul(pi[-1],(1,1)))
    magnitudes=[pi[w] for w in weights]
    d=[(1,0),(1,0),(102,202),(1,0),(1,0)]
    def detv(B,S):
        M=[[d[i] if i==j else B[E.index(tuple(sorted((i,j))))] for j in range(5)] for i in range(5)]
        r=(0,0)
        for P in permutations(S):
            t=((-1)**sum(P[i]>P[j] for i,j in combinations(range(len(S)),2)),0)
            for x,y in zip(S,P):t=mul(t,M[x][y])
            r=add(r,t)
        return r
    negative=magnitudes.copy()
    assert E[6]==(1,4)
    negative[6]=scale(negative[6],-1)
    for size in range(1,5):
        for S in combinations(range(5),size):
            diff=add(detv(magnitudes,S),scale(detv(negative,S),-1))
            assert all(v%256==0 for v in diff) # pi^16=256.
    DD=[detv(b,tuple(range(5))) for b in (magnitudes,negative)]
    assert DD==[(-23432448,26142976),(-30946048,11310208)]
    assert [vp_(x*x+y*y,2) for x,y in DD]==[17,14]
    # There are exactly 2 active triangles, 2 independently new squares,
    # and 1 independently new pentagon at weight threshold 12.
    V={0}
    dims=[]
    for l in (3,4,5):
        for S in combinations(range(5),l):
            for tail in permutations(S[1:]):
                if tail[0]>tail[-1]:continue
                C=(S[0],)+tail
                ix=[E.index(tuple(sorted((a,b)))) for a,b in zip(C,C[1:]+C[:1])]
                if sum(weights[i] for i in ix)<12:
                    V=span(V,sum(1<<j for j in ix))
        dims.append(rank(V))
    assert dims==[2,4,5]


if __name__=="__main__":
    n=0
    for m in range(2,6):
        for weights in product(range(4),repeat=m):
            for center in (None,0,1,3,6):
                for k in range(1,8):
                    for N in (k,k+1):
                        unresolved(weights,center,N,k)
                        n+=1
    rng=Random(13003)
    for _ in range(56):
        m=rng.randrange(1,5)
        a,b,w=(rng.randrange(-3,5) for j in range(3))
        L=[(rng.choice((-3,-2,-1,1,2,3,4)),rng.randrange(1,5),rng.randrange(1,5),rng.choice((1,-1)))
           for i in range(m)]
        for r in range(m+1):
            for S in combinations(L,r):
                assert det(fan(a,b,w,S))==schur(a,b,w,S)
    cs,Ds=nonlinear_gluing()
    wild_controls()
    pentagon_fixture()
    print(f"PASS: {n} phase ranks, 56 Schur families with every restriction, "
          f"genuine K5 pentagon and four-prime nonlinear conflict c={cs}, dets={Ds}, "
          "and four exact native Witt cutoff controls")
