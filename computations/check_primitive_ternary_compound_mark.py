#!/usr/bin/env python3
"""Primitive target trios and exact ternary-per-A-row compound mark."""
from pathlib import Path
from itertools import product,permutations
from collections import Counter,defaultdict
from fractions import Fraction as Q
import runpy
import sympy as S

P=Path(__file__).parent
d=runpy.run_path(P/"check_full_six_disjoint_quarter_products.py")
base=d["base"]; raw=d["D"]; atoms=base["atoms"]; M=d["M"]; p=d["p"]
table=d["table"]; canon=d["canon"]
A=(0,1); B=(2,3)
e=S.Rational(3,4)
I=tuple(base["I"]); pos={ij:k for k,ij in enumerate(I)}
L=raw["L"]; n=raw["n"]
mu=Q(raw["s"]+raw["t"]); delta=Q(1,4)-32*mu/3

# Actual old target allocation: one row of each minority position in
# each trio, and precise same-register copies on the A/B middles.
triads=defaultdict(Counter); solo=Counter()
for w,rows in L.items():
    for code,tag in rows:
        if tag is not None and tag[-1]=="target":
            sites={i for (i,j),z in zip(I,code) if z}
            assert len(sites)==1
            i=next(iter(sites))
            if i not in A:continue
            assert w[:2]==(1,1) and w[2]==w[3]
            arm,m,r,_=tag
            own=code[pos[i,1-i]]
            assert abs(own)==2
            ident=(w,i,arm,r,own)
            relative=tuple(code[pos[i,j]] for j in B)
            triads[ident][m,relative]+=1
        if tag is None and sum(z!=0 for z in code)==1:
            i,j=next(ij for ij,z in zip(I,code) if z)
            if i in A and j in B:
                assert w[0]!=w[1] and w[2:]==(1,1)
                val=code[pos[i,j]]
                assert abs(val)==1
                solo[i,j,w,val]+=1
for (w,i,arm,r,own),cnt in triads.items():
    assert len(cnt)==3 and set(m for m,s in cnt)=={0,1,2} and len(set(cnt.values()))==1
    for j in range(2):
        assert sorted(s[j] for m,s in cnt)==sorted([own,-own,-own])
for i,j in product(A,B):
    assert sum(z for (i0,j0,w,s),z in solo.items() if (i0,j0)==(i,j))==n*delta
    for w in atoms:
        assert solo[i,j,w,1]==solo[i,j,w,-1]
        if w[0]!=w[1]:
            assert L[w]==L[(w[1],w[0],w[2],w[3])]
assert sum(sum(c.values()) for g,c in triads.items())==n*4*mu
assert 2*(2*mu*Q(8,3)+2*delta/4)==Q(1,4)
assert -2*mu*Q(8,3)-delta/2==-Q(1,8)
print("actual old 60000-row ledger: target trios partitioned, crossing fillers mirrored")

# Work in Z[omega] and its explicit prime-depth reductions.
for mod in (0,2,4,8,3,9,27):
    def red(v):return tuple(x%mod if mod else x for x in v)
    def add(x,y):return red((x[0]+y[0],x[1]+y[1]))
    def neg(x):return red((-x[0],-x[1]))
    def mul(x,y):
        a,b=x;c,d=y
        return red((a*c-b*d,a*d+b*c-b*d))
    z=(0,0);one=(1,0);w=(0,1);w2=mul(w,w)
    c=(one,w,w2);iv=(one,w2,w)
    assert all(mul(x,y)==one for x,y in zip(c,iv))
    l=(one,one,one)
    def dot(x,y):
        v=z
        for a,b in zip(x,y):v=add(v,mul(a,b))
        return v
    assert dot(c,l)==z
    def det(X):
        v=z
        for pp in permutations(range(3)):
            k=mul(X[pp[0]][0],mul(X[pp[1]][1],X[pp[2]][2]))
            parity=sum(pp[i]>pp[j] for i,j in ((0,1),(0,2),(1,2)))%2
            v=add(v,k if not parity else neg(k))
        return v
    def ek(j):return tuple(one if i==j else z for i in range(3))
    for i,j,k in permutations(range(3)):
        v=list(ek(j)); v[i]=neg(mul(c[j],iv[i]));v=tuple(v)
        t=ek(i)
        assert dot(c,v)==z and dot(c,t)==c[i]
        assert det(tuple(zip(l,v,t))) in (one,neg(one))
        v=list(ek(j));v[k]=neg(mul(c[j],iv[k]));v=tuple(v)
        t=ek(k)
        assert dot(c,v)==z and dot(c,t)==c[k]
        assert det(tuple(zip(l,v,t))) in (one,neg(one))
    # Cross compensator graph against each old coordinate direction.
    graph=(one,one)
    for coord in ((one,z),(z,one)):
        det2=add(mul(graph[0],coord[1]),neg(mul(graph[1],coord[0])))
        assert det2 in (one,neg(one))
print("all line/plane adapted bases have unit determinant, explicitly mod 2^n,3^n")

# Certified finite exact bounds on remaining fresh-register norm.
def mulbox(x,y):
    v=[a*b for a,b in product(x,y)]
    return min(v),max(v)
def interval(f):
    lo=hi=Q(0)
    abc=(p,base["a"],base["b"])
    for powers,c in S.Poly(S.expand(f),*abc).terms():
        vv=(Q(c),Q(c))
        for t,k in zip(abc,powers):
            for _ in range(k):vv=mulbox(vv,base["box"][t])
        lo+=vv[0];hi+=vv[1]
    return lo,hi
f2=2*p-4*p*p-2*base["G"]
assert interval(f2)[0]>0
assert interval(3*f2-2*p*p)[0]>0 # 3/32-p^2/(16 f^2)>0
assert S.Rational(2)+2*e**2+S.Rational(1,4)+S.Rational(1,32)+S.Rational(3,32)==S.Rational(7,2)
assert S.Rational(2)-2==0 and 2*e-S.Rational(1,2)>0
print("normalized score norm 7/2, strict fresh variance and exact upward margins")

def bit(j):return 1 if j<2 else e
def dc(i,j,sg):
    if i<2<=j:return -S.Rational(1,8)
    if i>=2 and j>=2:return -sg*S.Rational(1,16)
    return 0
def uc(i,j,a,b):
    return p*(bit(i)+bit(j))+2*p*(dc(i,j,a)+dc(j,i,b))+(a*b*p/4 if i>=2 else 0)
def cv(z):
    if z[0]=="B":return sum(bit(j) for j in z[1])
    if z[0]=="P":return bit(z[1])
    if z[0]=="PP":return 1+e
    if z[0]=="PB":return bit(z[1])+sum(bit(j) for j in z[3])
    if z[0]=="C":
        _,i,j,s,C=z
        return bit(i)+bit(j)/S.Integer(2)+sum(bit(k) for k in C)+dc(i,j,s)
    if z[0]=="U":
        _,i,j,a,b,C=z
        return uc(i,j,a,b)+sum(bit(k) for k in C)
    if z[0]=="UP":
        _,i,j,a,b=z
        return uc(i,j,a,b)+(e if i<2 else 1)
    if z[0]=="UU":
        _,a,b,c,d=z
        return uc(0,1,a,b)+uc(2,3,c,d)
    raise Exception(z)
w2=tuple(product((-1,1),repeat=2))
rr=((1,2,0,0),(1,0,2,0),(1,0,0,2),(1,0,0,2))
assert all(sorted(Counter(row).values())==[1,1,2] for row in rr)
lookup=dict(zip(w2,rr))
Y=[(w[:2],lookup[w[:2]][w2.index(w[2:])]) for w in atoms]
old=dict(d["seen"]); key=d["key"]
assert key(Y) not in {key(z) for z,_,_ in M.values()}
compar=ind=0
nn=S.Rational(7,2)
for z,(X,_,norm) in (*M.items(),(("R",),(Y,None,nn))):
    W=table(Y,X); k=canon(W)
    v=S.expand(nn if z==("R",) else cv(z))
    prev=old.setdefault(k,(("R",),z,v))
    assert S.expand(v-prev[2])==0,(z,v,prev)
    if all(sum(c!=0 for c in col)==1 for col in zip(*W)):
        assert v==nn;compar+=1
    if z!=("R",) and all(sum(c!=0 for c in row)==1 for row in W):
        assert v==norm;compar+=1
    if all(W[i][j]*16==sum(W[i])*sum(q[j] for q in W)
           for i,j in product(range(len(W)),range(len(W[0])))):
        assert v==0;ind+=1
assert (len(M)+1,len(old))==(241,379), (len(M)+1,len(old))
print("241 marks, 29161 pairs, 379 exact table classes; new comparable/independent checks",compar,ind)
