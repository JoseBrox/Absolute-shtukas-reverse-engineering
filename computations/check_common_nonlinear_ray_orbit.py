#!/usr/bin/env python3
"""All true table tests for the six-member nonlinear moving-ray family."""
import runpy
from pathlib import Path
from collections import Counter
import sympy as S
from itertools import permutations, product, chain, combinations

ctx=runpy.run_path(Path(__file__).with_name('check_invariant_nonlinear_word_scores.py'))
old,W,tab,canon,entropy=map(ctx.get,('old','W','tab','canon','entropy'))
p,h0=S.symbols('p h0')
h1=2+S.Rational(3,2)*p
h3=h0-(1-p)/2
h=p+S.Rational(13,16)+h0/2 # = 5/2+p-(5/16)log2(5)
b=(h-1)/2
def ray(a,k):return (a[0],a[1],a[0]*a[1])[k]
def raw(w,d,k):
    a,B=w[:2],w[2:]
    if d: a,B=B,a
    plus=(1,1)
    if a==plus and B!=plus:return (1,B)
    if ray(a,k)==1:return (0,0)
    return (2,int(B==plus))
R=[canon(raw(w,d,k) for w in W) for d,k in product(range(2),range(3))]
assert len(set(R))==6 and R[0]==tuple(int(c,16) for c in '0123000045554555')
assert all(tuple(sorted(Counter(a).values()))==(1,1,1,2,5,6) for a in R)
base=['0000123452346234','0123044405550666','0111200030004000','0123400040004000']
base=[tuple(int(c,16) for c in P) for P in base]
basea=[(1,h1/2-1),(h1/2-1,1),(h3/2,0),(0,h3/2)]
baseh=[h1,h1,h3,h3]

def es(P):
    h1=entropy(P); assert not any(h1[3:])
    return S.expand(h1[0]+S.Rational(h1[1])*S.Rational(8,3)*(1-p)
                    +S.Rational(h1[2])*S.Rational(8,5)*(S.Rational(27,8)-h0))
assert all(es(P)==h for P in R)
assert {tuple(sorted(Counter(a).values())) for a in R}.isdisjoint(
     {tuple(sorted(Counter(P).values())) for _,P,v in old}|
     {tuple(sorted(Counter(P).values())) for P in base})

def dval(name,d,k):
    c=[S.S(0)]*4;z=0;d0=2*d
    kind=name[0]
    if kind=='J':
        for t in name[1]:c[t]+=1
    elif kind=='C':
        _,i,j,a,L=name;c[i]+=1;c[j]+=S.Rational(1,2)
        for t in L:c[t]+=1
    elif kind=='U':
        _,i,j,a,B,L=name;c[i]+=p;c[j]+=p
        for t in L:c[t]+=1
    elif kind=='P':
        _,i,j,L=name;z=int(i==d0)
        for t in L:c[t]+=1
    elif kind=='UP':
        _,i,j,a,B=name;c[i]+=p;c[j]+=p;z=int(i!=d0)
    elif kind=='PP':z=1
    elif kind=='Q':c=[p]*4
    else: raise Exception(name)
    a,B=c[d0:d0+2]
    # All coefficients are nonnegative affine functions of p with ordered
    # differences obvious here (0<p<1/2).
    delta=a-B;m=delta.subs(p,S.Rational(2,5))
    ab=(delta if m>=0 else -delta)
    return ((delta-z)/2,(-delta-z)/2,(-ab+z)/2)[k]

def value(name,v,d,k):
    X,Y,U,V=v
    half= S.Rational(1,2)*( X+U*p if not d else Y+V*p )
    Jopp=Y+V*p if not d else X+U*p
    return S.expand(dval(name,d,k)+half+b*Jopp)
def signature(P,Q):
    C=tab(P,Q); counts=Counter(P)
    groups=[[i for i,n in counts.items() if n==j] for j in sorted(set(counts.values())-{1})]
    return min(tuple(sorted(tuple(c[j] for j in chain.from_iterable(lst))
                            +(sum(c[j] for j,n in counts.items() if n==1),) for c in C))
               for lst in product(*(permutations(G) for G in groups)))
def relations(P,Q):
    C=tab(P,Q); D=list(zip(*C))
    return (all(sum(x>0 for x in c)==1 for c in C),
            all(sum(x>0 for x in c)==1 for c in D),
            all(16*x==Counter(P)[i]*sum(col) for col in C for i,x in enumerate(col)))
groups={}; Ctotal=Counter()
for i,P in enumerate(R):
    d,k=divmod(i,3)
    for name,Q,v in old:
        z=value(name,v,d,k)
        key=signature(P,Q)
        assert S.expand(groups.setdefault(key,z)-z)==0,(i,name,groups[key],z)
        f,g,ind=relations(P,Q)
        assert not ind
        if f: assert S.expand(z-h)==0,(i,name,'finer',z)
        if g: assert S.expand(z-es(Q))==0,(i,name,'coarser',z)
        if f or g:Ctotal[name[0]]+=1
    for j,Q in enumerate(base):
        a,b0=(basea[j] if not d else basea[j][::-1])
        z=S.expand(a+2*b*b0)
        key=signature(P,Q)
        assert S.expand(groups.setdefault(key,z)-z)==0,(i,j,'base table',groups[key],z)
        f,g,ind=relations(P,Q)
        assert not ind
        if f:assert S.expand(z-h)==0,(i,j,'base finer',z)
        if g:assert S.expand(z-baseh[j])==0,(i,j,'base coarser',z)
        if f or g:Ctotal['mixed']+=1
    for j,Q in enumerate(R):
        if j<=i:continue
        f,g,ind=relations(P,Q)
        assert not(f or g or ind)
        k=min(signature(P,Q),signature(Q,P))
        assert S.expand(groups.setdefault(k,h-1)-(h-1))==0
print("six transported nonlinear flags,",len(groups),"full table classes,",dict(Ctotal),"comparables in complete 244-base extension")
