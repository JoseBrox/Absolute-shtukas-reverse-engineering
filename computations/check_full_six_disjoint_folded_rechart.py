#!/usr/bin/env python3
"""Exact folded aliases, matching-equivariant row ledger, and folded split bound."""
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import prod
import sympy as S

sites=tuple(range(4)); pairs=((0,1),(2,3))
group={j:A for A in pairs for j in A}
mate={j:next(k for k in group[j] if k!=j) for j in sites}
words=tuple(product((-1,1),repeat=4))
n=60000;s,t=Q(192,10000),Q(42,10000);mu=s+t
inc=tuple((i,j) for i in sites for j in sites if i!=j)
Z=(0,)*12
ledger={w:{} for w in words}
def add(w,key,count,D=Z):
    assert key not in ledger[w] and count==int(count) and count>=0
    if count:ledger[w][key]=(int(count),D)
def swapw(w,A):
    x=list(w);x[A[0]],x[A[1]]=x[A[1]],x[A[0]]
    return tuple(x)
for i in sites:
    C=group[i]; others=tuple(j for j in sites if j not in C)
    for rho in (-1,1):
        frac=Q(2 if rho==-1 else 1,3)
        w0=tuple(-1 if j==i else 1 if j==mate[i] else rho for j in sites)
        w1=tuple(1 if j in C else rho for j in sites)
        for order,m in product(permutations(others),range(3)):
            role=(mate[i],*order)
            ds=tuple(2*(-1 if j==role[m] else 1) if k==i else 0 for k,j in inc)
            for selector,rate in ((None,t/6), *((z,s/48) for z in product((-1,1),repeat=3))):
                tag=(rho,order,m,selector)
                count=n*frac*rate
                add(w0,("src",C,*tag),count)
                add(w1,("tgt",i,*tag,1),count,ds)
                add(w1,("tgt",i,*tag,-1),count,tuple(-v for v in ds))
def mid(w,A):return w[A[0]]!=w[A[1]]
def bothmid(w):return all(mid(w,A) for A in pairs)
def singly(w):return any(mid(w,A) and all(w[i]==1 for i in B) for A,B in (pairs,pairs[::-1]))
assert sum(bothmid(w) for w in words)==sum(singly(w) for w in words)==4
for w in words:
    if bothmid(w):
        for i,sig in product(sites,(-1,1)):
            add(w,("co",i,sig),n*8*mu/24,tuple(sig*int(i==h) for h,k in inc))
    if singly(w):
        for (i,j),sig in product(inc,(-1,1)):
            add(w,("ax",i,j,sig),n*(Q(1,4)-Q(32,3)*mu)/8,
                tuple(sig*int((i,j)==h) for h in inc))
for w in words:
    count=sum(m for m,_ in ledger[w].values())
    assert count<=n//16
    add(w,("zero",),n//16-count)
    assert all(sum(m*d[i] for m,d in ledger[w].values())==0 for i in range(12))
for w in words:
    for A in pairs:
        if mid(w,A):
            assert ledger[w]==ledger[swapw(w,A)]
            assert all(k[0]!="tgt" for k in ledger[w])
assert all(sum(m*d[i]*d[j] for W in ledger.values() for m,d in W.values())==n//4*int(i==j)
           for i,j in product(range(12),repeat=2))

D8=tuple(pi for pi in permutations(sites) if {tuple(sorted(pi[i] for i in A)) for A in pairs}==set(pairs))
assert len(D8)==8
def wmap(w,pi):return tuple(w[pi.index(i)] for i in sites)
def kmap(k,pi):
    if k[0] in ("src","tgt"):
        tag,C,rho,order,m,z,*side=k
        C1=tuple(sorted(pi[i] for i in C)) if tag=="src" else pi[C]
        return tag,C1,rho,tuple(pi[i] for i in order),m,z,*side
    if k[0]=="co":return "co",pi[k[1]],k[2]
    if k[0]=="ax":return "ax",pi[k[1]],pi[k[2]],k[3]
    return k
def dmap(d,pi):return tuple(d[inc.index((pi.index(i),pi.index(j)))] for i,j in inc)
for pi in D8:
    for w in words:
        assert {kmap(k,pi):(m,dmap(d,pi)) for k,(m,d) in ledger[w].items()}==ledger[wmap(w,pi)]
    for A in pairs:
        B=tuple(sorted(pi[i] for i in A))
        for w in words:
            assert wmap(swapw(w,A),pi)==swapw(wmap(w,pi),B)
for p0,p1 in product(D8,repeat=2):
    p2=tuple(p1[p0[i]] for i in sites)
    for LL in ledger.values():
        assert all(kmap(kmap(k,p0),p1)==kmap(k,p2) for k in LL)
print("matching-equivariant 224 ledger, I_12/4, mirrored middle rows and actual D8 checked")

# Four physical words in order ++,+-,-+,-- and the unit folded matrix.
G=S.Matrix([[1,0,0,0],[0,1,1,0],[0,0,1,0],[0,0,0,1]])
assert G.det()==1
# Splits new first-bit upper, second-bit (parity) upper and same old joint.
e=[S.eye(4).col(j) for j in range(4)]
first=G[:,[0,1]];P=G[:,[0,2]]
assert first==S.Matrix.hstack(e[0],e[1])
assert P==S.Matrix.hstack(e[0],e[1]+e[2])
assert S.Matrix.hstack(G[:,[0,1,2]],*e[:3]).rank()==3
# Physical monomial CNOT sends on-even to ++ and --, not into nonbottom.
assert S.Matrix.hstack(e[0],e[3],*e[:3]).rank()==4

def equiv(a,b):
    return all((a[i]==a[j])==(b[i]==b[j]) for i,j in product(range(16),repeat=2))
def rawjoint(T):return [tuple(w[j] for j in T) for w in words]
def pj(A):return [prod(w[j] for j in A) for w in words]
def combine(*R):return list(zip(*R))
def newcoord(w,j):return w[j] if j in (0,2) else w[j-1]*w[j]
pure=0;quarters=0
for r in range(1,5):
    for I0 in combinations(sites,r):
        n0=[tuple(newcoord(w,j) for j in I0) for w in words]
        pieces=[]; Tset=[]
        for A in pairs:
            j,k=A
            if k in I0 and j not in I0:pieces.append(pj(A))
            else:Tset+=list(set(A)&set(I0))
        if Tset:pieces.append(rawjoint(Tset))
        assert equiv(n0,combine(*pieces))
        pure+=1
for e0,e1 in (pairs,pairs[::-1]):
    i,j=e0;k,l=e1
    for a,b in product((-1,1),repeat=2):
        new=[int((newcoord(w,i),newcoord(w,j))==(a,b)) for w in words]
        old=[int((w[i],w[j])==(a,a*b)) for w in words]
        assert new==old
        for r in range(3):
            for T in combinations(e1,r):
                nw=[(u,tuple(newcoord(w,h) for h in T)) for u,w in zip(new,words)]
                exp=old if not T else combine(old,pj(e1)) if T==(l,) else combine(old,rawjoint(T))
                assert equiv(nw,exp)
                quarters+=1
assert (pure,quarters)==(15,32)
print("exact literal fold aliases (15 pure joints, 32 carried-quarter marks) and physical CNOT failure checked")

def table(A,B):
    return tuple(tuple(sum(x==a0 and y==b0 for x,y in zip(A,B)) for b0 in sorted(set(B))) for a0 in sorted(set(A)))
def canon(T):
    def one(U):
        return min(tuple(sorted(tuple(row[j] for j in p) for row in U)) for p in permutations(range(len(U[0]))))
    return min(one(T),one(tuple(zip(*T))))
def split(T,W,v):return [(t0,w0 if t0==v else 0) for t0,w0 in zip(T,W)]
for g in pairs:
    i,j=g
    X=[w[i] for w in words];Y=[w[j] for w in words];P0=pj(g)
    key=canon(table(split(X,Y,1),split(X,Y,-1)))
    assert canon(table(split(P0,X,1),split(P0,X,-1)))==key
    assert canon(table(split(P0,Y,1),split(P0,Y,-1)))==key
    for sg in (-1,1):
        assert equiv(split(X,Y,sg),split(X,P0,sg))
# Exact entropy/parameter bounds, sufficient for positive private split gap.
def logbox(k,N=36):
    x=Q(k-1,k+1);v=2*sum(x**(2*r+1)/Q(2*r+1) for r in range(N))
    return v,v+2*x**(2*N+1)/((2*N+1)*(1-x*x))
L2,H2=logbox(2);L3,H3=logbox(3)
pL,pH=1-Q(3,8)*H3/L2,1-Q(3,8)*L3/H2
aL,aH=Q(".11070136"),Q(".11070336")
bL,bH=Q(".22344743"),Q(".22344943")
Glo=6*(s*aL*aL+t*bL*bL)-16*(s*aH+t*bH)**2
fhi2=2*pH-4*pL*pL-2*Glo
assert pL>Q(".40563") and fhi2<Q(".38483")**2
assert (pL-Q(".38483"))/2>Q(".0104")
Xlo=2*pL*(5*pL-2)+4*Glo
assert (Q(4,3)-Q(2,3))*Xlo>Q(".0219")
print("native second orientation deficit > .0104; fixed old singleton restriction contrast > .0219")

# Pure local GL2(F2) is an actual integral S3 action on the middle lines.
h=(S.Matrix([1,0]),S.Matrix([0,1]),S.Matrix([-1,-1]))
R={pi:S.Matrix.hstack(h[pi[0]],h[pi[1]]) for pi in permutations(range(3))}
for pi,M in R.items():
    assert abs(M.det())==1
    assert all(M*h[i]==h[pi[i]] for i in range(3))
for a0,b0 in product(R,repeat=2):
    assert R[b0]*R[a0]==R[tuple(b0[a0[i]] for i in range(3))]
def trans(z):return z[0],z[0]*z[1]
def defect(a0,b0):return int(sum(x!=y for x,y in zip(a0,b0))==1)
A0,B0=(1,1),(-1,-1)
assert defect(A0,B0)==0 and defect(trans(A0),trans(B0))==1
print("genuine six-element local pure action; CNOT cannot transport the actual quartet defect")
