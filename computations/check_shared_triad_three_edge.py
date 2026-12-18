#!/usr/bin/env python3
"""Exact 3-edge shared-star covariance checker, including physical equal tables."""
from fractions import Fraction as Q
from itertools import product, combinations, permutations
import sympy as S
p,h,b=S.symbols("p h b", positive=True)
t=Q(9,400);zeta=Q(1,50);m=3
v=8*m*t;L=3-v
F=lambda x:S.Rational(x.numerator,x.denominator) if isinstance(x,Q) else S.sympify(x)
e2=F(t*(6-2*v))*h*h
k2=F(2*t*zeta*zeta/(1-v))
g=F(L)*h+F(zeta);M=4*p+F(2*zeta)
T=F(t)*g*g
b2=2*p-3*p*p-e2-k2
relation=T-e2-3*k2-p*(5*p-2)
def reduce(x):
    return S.cancel(S.rem(S.expand(S.expand(x).subs(b**2,b2)),relation,h))
def equal(x,y=0):
    v0=reduce(x-y)
    assert v0==0,(x,y,v0)
# Rigorous entropy enclosure by atanh expansion.
def logbox(a,n=30):
    x=Q(a-1,a+1)
    L0=2*sum(x**(2*j+1)/Q(2*j+1) for j in range(n))
    return (L0,L0+2*x**(2*n+1)/((2*n+1)*(1-x*x)))
lo2,hi2=logbox(2);lo3,hi3=logbox(3)
plo=1-Q(3,8)*hi3/lo2;phi=1-Q(3,8)*lo3/hi2
assert Q(4056,10000)<plo<phi<Q(4057,10000)
# g0=L*h: root of K*g0²+2*zeta*g0-D/t-H*zeta².
K=(L-2)/L
H=6/(1-v)-1
lo_g0,hi_g0=Q(77,50),Q(157,100)
assert K*lo_g0**2+2*zeta*lo_g0-plo*(5*plo-2)/t-H*zeta*zeta<0
assert K*hi_g0**2+2*zeta*hi_g0-phi*(5*phi-2)/t-H*zeta*zeta>0
assert hi_g0+zeta<4*plo+2*zeta
b2_lower=2*plo-3*phi**2-t*(6-2*v)*(hi_g0/L)**2-Q(2)*t*zeta*zeta/(1-v)
T_upper=t*(hi_g0+zeta)**2
assert 0<T_upper<b2_lower  # r=-T/(2b²)>-1/2, hence 3x3 equicorr PSD.

# 16 bit states, each of rank 25.  Equal ranks y=z=w align exactly
# the N_e,D_e of each shared triad.  Outside it allocate balanced sign pairs.
atoms=list(product((1,-1),repeat=4))
records=[];triads=[{} for _ in range(9)]
pairs=[[14,(1,1,1)],[50,(-1,1,1)],[50,(1,-1,1)],[50,(1,1,-1)]]
def rec(bits,d,tag=None):
    if tag:
        j,name=tag
        triads[j][name]=len(records)
    records.append((bits,tuple(map(Q,d)),tag))
for bits in atoms:
    begin=len(records)
    if bits==(1,1,1,1):
        for j in range(9):
            rec(bits,(-1,)*3,(j,"-"));rec(bits,(1,)*3,(j,"+"))
    if bits==(1,-1,-1,-1):
        for j in range(9):
            rec(bits,(0,)*3,(j,"s"))
    for item in pairs:
        rem,sig=item
        take=min(rem,(25-(len(records)-begin))//2)
        for _ in range(take):
            rec(bits,tuple(Q(a,2) for a in sig))
            rec(bits,tuple(-Q(a,2) for a in sig))
        item[0]-=take
    while len(records)-begin<25:
        rec(bits,(0,)*3)
    assert len(records)-begin==25
assert all(rem==0 for rem,_ in pairs)
n=len(records)
assert n==400
assert all(set(q)=={"-","+","s"} for q in triads)

axis=("x","y","z","w")
edges=("y","z","w")
scores={q:[F(r[0][i]) for r in records] for i,q in enumerate(axis)}
for j,e in enumerate(edges):
    scores["D"+e]=[F(r[1][j]) for r in records]
    scores["N"+e]=[x+y/2 for x,y in zip(scores["x"],scores[e])]
    scores["J"+e]=[x+y for x,y in zip(scores["x"],scores[e])]
    for sig in (-1,1):
        scores[f"C{e}{sig}"]=[a+sig*d for a,d in zip(scores["N"+e],scores["D"+e])]
for bits in atoms:
    for j in range(m):
        assert sum(r[1][j] for r in records if r[0]==bits)==0
for i,j in product(range(m),repeat=2):
    assert sum(r[1][i]*r[1][j] for r in records)/n==Q(int(i==j),4)

E=[];K1=[]
for bits,d,tag in records:
    coef=2 if tag and tag[1]=="s" else -1 if tag else 0
    E.append(F(coef+4*t*sum(bits[1:]))*h)
    raw=Q(0)
    if tag and tag[1] in ("-","+"):
        raw=(1 if tag[1]=="+" else -1)*zeta/(1-v)
    K1.append(F(raw-8*t*zeta/(1-v)*sum(d)))
scores["E"]=E;scores["K"]=K1
for label in ("E","K"):
    equal(sum(scores[label]))
    for q in axis+tuple("D"+e for e in edges):
        equal(sum(a*b0 for a,b0 in zip(scores[label],scores[q])))
equal(sum(a*b0 for a,b0 in zip(E,K1)))
equal(sum(a*a for a in E)/n,e2)
equal(sum(k*k for k in K1)/n,k2)

fill={mark:(None,0) for mark in scores}
for e in edges:
    for g0 in (-1,1):
        c=f"C{e}{g0}"
        for j in edges:
            if j!=e:
                l=f"L{e}{j}{g0}"
                scores[l]=[a+b0 for a,b0 in zip(scores[c],scores[j])]
                fill[l]=(None,0)
    for j in range(1,5):
        sig=1 if j<=2 else -1
        u=f"U{e}{j}"
        scores[u]=[p*x+2*sig*p*d+a+sig*k for x,d,a,k in zip(scores["J"+e],scores["D"+e],E,K1)]
        fill[u]=(e,sig),(1 if j%2 else -1)

I3=((1,0,0),(0,1,0),(0,0,1))
def det(A):
    if len(A)==1:
        return A[0][0]
    return sum((-1)**j*A[0][j]*det([r[:j]+r[j+1:] for r in A[1:]])
               for j in range(len(A)))
def minors(cols,k):
    return [det([[cols[j][i] for j in C] for i in R]) for R in combinations(range(3),k)
            for C in combinations(range(len(cols)),k)]
def rank(cols):
    return next((k for k in (3,2,1) if any(minors(cols,k))),0)
def ubasis(j):
    plus=j<=2
    order=(1,2,0) if plus else (0,2,1)
    v0=list(I3)
    if j in (1,3):
        v0[2]=(1,0,1) if plus else (0,1,1)
    return tuple(v0[i] for i in order),order
pair_table={}
for j,k in product(range(1,5),repeat=2):
    A,idx=ubasis(j);B,jdx=ubasis(k)
    assert all(abs(a)<=1 for d in (1,2,3) for a in minors(A+B,d))
    R=[[i+l-rank(A[:i]+B[:l]) for l in range(4)] for i in range(4)]
    q=[(idx[i],jdx[l]) for i in range(3) for l in range(3)
       if R[i+1][l+1]-R[i][l+1]-R[i+1][l]+R[i][l]]
    assert len(q)==3
    if (j<=2)!=(k<=2):
        assert set(q)=={(0,0),(1,1),(2,2)}
    pair_table[j,k]=q
plain=[q for q in scores if q not in ("E","K") and not q.startswith(("U","D"))]
for q in triads:
    for label in plain:
        for key in ("-","+"):
            assert S.expand(scores[label][q[key]]-scores[label][q["s"]])>=0
    for e in edges:
        for j in range(1,5):
            order=("+","s","-") if j<=2 else ("-","s","+")
            A=scores[f"U{e}{j}"]
            equal(A[q[order[0]]]-A[q[order[1]]],M-g)
            equal(A[q[order[1]]]-A[q[order[2]]],g)

from functools import lru_cache
@lru_cache(None)
def cov(a,z):
    x,y=scores[a],scores[z]
    val=sum(x0*y0 for x0,y0 in zip(x,y))/n
    ga,ca=fill[a];gz,cz=fill[z]
    if ga is not None and gz is not None:
        if ga==gz:
            val+=ca*cz*b*b
        elif ga[1]==gz[1]:
            val-=ca*cz*T/2
    if a.startswith("U") and z.startswith("U"):
        for q in triads:
            ids=[q["-"],q["+"],q["s"]]
            val+=sum(x[ids[i]]*(y[ids[j]]-y[ids[i]]) for i,j in pair_table[int(a[-1]),int(z[-1])])/n
    return reduce(val)

# Exhaust physical tables, ordered comparables/independence and equalities.
phys={name:[a[i] for a in atoms] for i,name in enumerate(axis)}
norms={name:S.Integer(1) for name in axis}
for k,e in enumerate(edges,1):
    Je=f"J{e}"
    phys[Je]=[(a[0],a[k]) for a in atoms]
    norms[Je]=S.Integer(2)
    for sig in (-1,1):
        Ce=f"C{e}{sig}"
        cp=[(a[0],a[k] if a[0]==sig else 0) for a in atoms]
        phys[Ce]=cp
        norms[Ce]=F(Q(3,2))
        for ell,f0 in enumerate(edges,1):
            if f0==e:
                continue
            Le=f"L{e}{f0}{sig}"
            phys[Le]=[(o,a[ell]) for o,a in zip(cp,atoms)]
            norms[Le]=F(Q(5,2))
    for j,(x,y) in enumerate(((1,1),(1,-1),(-1,1),(-1,-1)),1):
        Ue=f"U{e}{j}"
        phys[Ue]=[int(a[0]==x and a[k]==y) for a in atoms]
        norms[Ue]=2*p

def table(A,B):
    return tuple(tuple(sum(a==x and b0==y for a,b0 in zip(A,B)) for y in sorted(set(B)))
                 for x in sorted(set(A)))
@lru_cache(None)
def canon(X):
    def q(A):
        return len(A),len(A[0]),min(tuple(sorted(tuple(r[j] for j in per) for r in A))
                                    for per in permutations(range(len(A[0]))))
    return min(q(X),q(tuple(zip(*X))))
classes={}; comp=ind=0
for i,a in enumerate(phys):
    for z in list(phys)[i:]:
        Q0=table(phys[a],phys[z]);r=cov(a,z)
        key=canon(Q0)
        prev=classes.get(key)
        if prev:
            assert r==prev[0],(a,z,r,prev,key)
        else:
            classes[key]=r,(a,z)
        if all(sum(v0!=0 for v0 in col)==1 for col in zip(*Q0)):
            equal(r,norms[a]);comp+=1
        if a!=z and all(sum(v0!=0 for v0 in row)==1 for row in Q0):
            equal(r,norms[z]);comp+=1
        if all(Q0[i][j]*16==sum(Q0[i])*sum(row[j] for row in Q0)
               for i in range(len(Q0)) for j in range(len(Q0[0]))):
            equal(r,0);ind+=1
print(len(phys),"marks",len(phys)*(len(phys)+1)//2,"pairs",len(classes),
      "tables with no conflicts;",comp,"comparable and",ind,"independent checks")

# Deliberate failure OUTSIDE the 37-mark list: carried singletons.
assert hi_g0+zeta<2
def raw_product(e,other,j):
    u=f"U{e}{j}"
    return [a+b0 for a,b0 in zip(scores[u],scores[other])],fill[u]
def raw_dot(A,B):
    x,(f1,s1)=A;y,(f2,s2)=B
    v0=sum(a*b0 for a,b0 in zip(x,y))/n
    if f1==f2:
        v0+=s1*s2*b*b
    elif f1[1]==f2[1]:
        v0-=s1*s2*T/2
    return reduce(v0)
negative=0
for e in edges:
    for other in edges:
        if e==other:
            continue
        labels=[[(u,v0) for u,v0 in zip(phys[f"U{e}{j}"],phys[other])]
                for j in (1,2,3)]
        assert canon(table(labels[0],labels[1]))==canon(table(labels[0],labels[2]))
        P=[raw_product(e,other,j) for j in (1,2,3)]
        for Q0 in triads:
            # On U1 or U3's modified source/target, adding the spectator
            # bit reverses the jump. Shear now preserves the raw product.
            equal(P[0][0][Q0["s"]]-P[0][0][Q0["-"]],g-2)
            equal(P[2][0][Q0["s"]]-P[2][0][Q0["+"]],g-2)
        equal(raw_dot(P[0],P[1])-raw_dot(P[0],P[2]),T)
        negative+=1
print(negative,"outside-list carried-singleton pairs reproduce the exact conflict T")
