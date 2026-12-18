#!/usr/bin/env python3
"""Exact 3-edge shared-star covariance checker, including physical equal tables."""
from fractions import Fraction as Q
from itertools import product, combinations, permutations
import sympy as S
p,h,b=S.symbols("p h b", positive=True)
t=Q(1,100);m=3
L=3-8*t
F=lambda x:S.Rational(x.numerator,x.denominator) if isinstance(x,Q) else S.sympify(x)
e2=F(2*t*L)*h*h
k2=S.Integer(0)
g=F(L)*h+2*p;M=8*p
T=F(t)*g*g
b2=2*p-3*p*p-e2-k2
relation=T-e2-p*(5*p-2)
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
def poly(H,a):
    return t*(2*a+L*H)**2-2*t*L*H*H-a*(5*a-2)
lo_h,hi_h=Q(9,100),Q(13,100)
assert t*(2*phi+L*lo_h)**2-2*t*L*lo_h*lo_h-plo*(5*plo-2)<0
assert t*(2*plo+L*hi_h)**2-2*t*L*hi_h*hi_h-phi*(5*phi-2)>0
assert 2*phi+L*hi_h<8*plo
b2_lower=2*plo-3*phi**2-2*t*L*hi_h**2
T_upper=t*(2*phi+L*hi_h)**2
assert 0<T_upper<b2_lower

# 16 bit states, each of rank 25.  Equal ranks y=z=w align exactly
# the N_e,D_e of each shared triad.  Outside it allocate balanced sign pairs.
atoms=list(product((1,-1),repeat=4))
records=[];triads=[{} for _ in range(8)]
pairs=[[32,tuple(1 if i==j else -1 if i==k else 0 for i in range(3))] for j,k in combinations(range(3),2)] + [[1,(1,b,c)] for b,c in product((1,-1),repeat=2)]
def rec(bits,d,tag=None):
    if tag:
        j,name=tag
        triads[j][name]=len(records)
    records.append((bits,tuple(map(Q,d)),tag))
for bits in atoms:
    begin=len(records)
    if bits==(1,1,1,1):
        for j in range(8):
            rec(bits,(-2,)*3,(j,"-"));rec(bits,(2,)*3,(j,"+"))
    if bits==(-1,1,1,1):
        for j in range(8):
            rec(bits,(0,)*3,(j,"s"))
    for item in pairs:
        rem,sig=item
        take=min(rem,(50-(len(records)-begin))//2)
        for _ in range(take):
            rec(bits,tuple(Q(a) for a in sig))
            rec(bits,tuple(-Q(a) for a in sig))
        item[0]-=take
    while len(records)-begin<50:
        rec(bits,(0,)*3)
    assert len(records)-begin==50
assert all(rem==0 for rem,_ in pairs)
n=len(records)
assert n==800
assert all(set(q)=={"-","+","s"} for q in triads)
# Literal physical grading comparison, stronger than Gaussian second moments.
for q in triads:
    assert [records[q[k]][0] for k in ('-','+','s')]==[(1,1,1,1),(1,1,1,1),(-1,1,1,1)]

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

E=[]
for bits,d,tag in records:
    coef=2 if tag and tag[1]=="s" else -1 if tag else 0
    E.append(F(coef+4*t*bits[0])*h)
scores["E"]=E
equal(sum(E))
for q in axis+tuple("D"+e for e in edges):
    equal(sum(a*b0 for a,b0 in zip(E,scores[q])))
equal(sum(a*a for a in E)/n,e2)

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
        scores[u]=[p*x+2*sig*p*d+a for x,d,a in zip(scores["J"+e],scores["D"+e],E)]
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
plain=[q for q in scores if q not in ("E",) and not q.startswith(("U","D"))]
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

# A label is its original basis mark plus a set of independently carried bits.
# For singleton shears all unused bits are literally constant on the triad,
# and every bit joint and split grade is preserved. Thus those added score
# sums are simultaneous in the same two-flag comparison basis.
labels={}
phys={}
norms={}
def attach(name,parts,word,norm):
    labels[name]=parts;phys[name]=word;norms[name]=norm
for occ in range(1,1<<4):
    S0=tuple(axis[i] for i in range(4) if occ&(1<<i))
    name="B_"+"".join(S0)
    attach(name,S0,[tuple(a[i] for i in range(4) if occ&(1<<i)) for a in atoms],F(len(S0)))
for k,e in enumerate(edges,1):
    others=tuple((j,f0) for j,f0 in enumerate(edges,1) if j!=k)
    for sig in (-1,1):
        mark=f"C{e}{sig}"
        base=[(a[0],a[k] if a[0]==sig else 0) for a in atoms]
        for r in range(4):
            carry=tuple(f0 for i,(_,f0) in enumerate(others) if r&(1<<i))
            word=[(u,tuple(a[j] for i,(j,_) in enumerate(others) if r&(1<<i)))
                  for u,a in zip(base,atoms)]
            attach(mark+":"+"".join(carry),(mark,)+carry,word,F(Q(3,2)+len(carry)))
    for j,(x,y) in enumerate(((1,1),(1,-1),(-1,1),(-1,-1)),1):
        mark=f"U{e}{j}"
        base=[int(a[0]==x and a[k]==y) for a in atoms]
        for r in range(4):
            carry=tuple(f0 for i,(_,f0) in enumerate(others) if r&(1<<i))
            word=[(u,tuple(a[j0] for i,(j0,_) in enumerate(others) if r&(1<<i)))
                  for u,a in zip(base,atoms)]
            attach(mark+":"+"".join(carry),(mark,)+carry,word,2*p+len(carry))

def table(A,B):
    return tuple(tuple(sum(a==x and b0==y for a,b0 in zip(A,B)) for y in sorted(set(B)))
                 for x in sorted(set(A)))
def components(X):
    remaining=set(range(len(X)))
    out=[]
    while remaining:
        R={min(remaining)}; J=set()
        while True:
            J1={j for i in R for j,v in enumerate(X[i]) if v}
            R1={i for i,row in enumerate(X) if any(row[j] for j in J1)}
            if R1==R and J1==J:
                break
            R,J=R1,J1
        out.append(tuple(tuple(X[i][j] for j in sorted(J)) for i in sorted(R)))
        remaining-=R
    return out

@lru_cache(None)
def component_key(A):
    nr,nc=len(A),len(A[0])
    Y=A if nc<=nr else tuple(zip(*A))
    return nr,nc,min(tuple(sorted(tuple(r[j] for j in per) for r in Y))
                     for per in permutations(range(len(Y[0]))))

@lru_cache(None)
def canon(X):
    def kc(A):
        return len(A),len(A[0]),tuple(sorted(component_key(B) for B in components(A)))
    return min(kc(X),kc(tuple(zip(*X))))

classes={}; comp=ind=0
failures={}
for i,a in enumerate(phys):
    for z in list(phys)[i:]:
        Q0=table(phys[a],phys[z])
        r=reduce(sum(cov(min(q,s),max(q,s)) for q in labels[a] for s in labels[z]))
        key=canon(Q0)
        prev=classes.get(key)
        if prev:
            if r!=prev[0]:
                failures.setdefault(key,[]).append((a,z,r,prev))
        else:
            classes[key]=r,(a,z)
        if all(sum(v0!=0 for v0 in col)==1 for col in zip(*Q0)):
            equal(r,norms[a]);comp+=1
        if a!=z and all(sum(v0!=0 for v0 in row)==1 for row in Q0):
            equal(r,norms[z]);comp+=1
        if all(Q0[i][j]*16==sum(Q0[i])*sum(row[j] for row in Q0)
               for i in range(len(Q0)) for j in range(len(Q0[0]))):
            equal(r,0);ind+=1
assert (len(phys),len(classes),comp,ind)==(87,180,857,115)
print(len(phys),"marks",len(phys)*(len(phys)+1)//2,"pairs",len(classes),
      "tables;",len(failures),"conflicting classes;",comp,"comparable and",ind,"independent checks")
for key,fl in failures.items():
    print(key,fl[:4])
assert not failures
