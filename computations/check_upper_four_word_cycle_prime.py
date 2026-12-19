"""Actual upper and pre-anchor witnesses, four-cycle Smith profiles and frozen cut."""
from itertools import combinations, product
from functools import cache
from math import gcd, prod
from collections import Counter
from pathlib import Path
from runpy import run_path
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

D=run_path(str(Path(__file__).with_name('check_multi_grade_selective_window.py')))
ids,tags,reps,probe,absolute,read,top,right=(D[k] for k in (
    'ids','tags','reps','probe','absolute','read','top','right'))
cyc=((0,1),(1,2),(2,3),(3,0))
tri=((0,1),(1,2),(2,0))
arms={(s,i) for s,i in cyc}|{(i,s) for s,i in cyc}
def opposite(s):return (s+2)%4
def mate_matching(s,i):return next(M for M in reps if frozenset((s,i)) in M)
literal_words=[{s} for s in ids]+[set(e) for e in combinations(ids,2)]
assert {frozenset(w) for w in literal_words if any(set(e)<=w for e in cyc)}=={frozenset(e) for e in cyc}

def mark(s,i,side,outer):
    k=next(j for j in ids if j not in (s,i,opposite(s)))
    return probe(s,i,side,outer,k)

def uc(s,i,k):
    E=tuple(sorted((s,i)))
    eps=tuple(1 if j==s else -1 for j in E)
    return mate_matching(s,i),E,k,eps

@cache
def grade(d,flags):
    g,l=absolute(d,*flags)
    F=read(g,l,right,False)
    assert F==read(g,l,top,True)
    return F

@cache
def middle(d,flags):
    g,l=absolute(d,*flags)
    F=read(g,l,D['c1'],False)
    assert F==read(g,l,D['c2'],True)
    return F

def named(weights, early=False):
    fs=[]
    for (s,i),(a,b) in zip(cyc,weights):
        for u,v,w,other in ((s,i,a,b),(i,s,b,a)):
            if early and other==1:
                k=next(j for j in ids if j not in (u,v,opposite(u)))
                fs.append(uc(u,v,k))
            else:
                fs.append(mark(u,v,0,1))
            if w==2 or not early:
                fs.append(mark(u,v,1,1 if w==2 else -1))
    assert len(set(fs))==(sum(a+b for a,b in weights) if early else 16)
    return tuple(fs)

def capture(fs,words,replay=grade):
    by={}
    for s in ids:
        profiles=[]
        for d in (d for d in tags if d[0]==s):
            forms=[replay(d,flags) for flags in fs]
            Z=set().union(*(z for _,z,_ in forms))
            L={v for _,_,v in forms if v is not None}
            x=all(x for x,_,_ in forms) and not (Z&L)
            profiles.append((x,Z,L))
        assert all(profile==profiles[0] for profile in profiles)
        by[s]=profiles[0]
    free=[]; B=[]
    for j,(s,i) in enumerate(words):
        b=[0]*4
        for u,v in ((s,i),(i,s)):
            x,Z,L=by[u]
            for k in (0,1):
                t=(v,k)
                if t not in Z|L:
                    free.append(tuple(int(j==h) for h in range(len(words))))
                if x and t in L:
                    b[u]+=1
        B.append(tuple(b))
    return tuple(B),tuple(free)

def minors(B,h):
    return [int(B.extract(Q,C).det())
            for Q in combinations(range(B.rows),h)
            for C in combinations(range(B.cols),h)]

d0={s:next(d for d in tags if d[0]==s) for s in ids}
eligible=0
for M,E,c,eps in product(reps,combinations(ids,2),ids,product((-1,1),repeat=2)):
    if c in E:continue
    forms={s:grade(d0[s],(M,E,c,eps)) for s in ids}
    if not all(x for x,_,_ in forms.values()):continue
    if any({(i,0),(i,1)}<=forms[s][1] for s,i in arms):continue
    assert sum((i,b) in forms[s][1] or forms[s][2]==(i,b)
               for s,i in arms for b in (0,1))<=1
    eligible+=1
assert eligible==104

S=Counter()
oddparts=set()
first={}
for w in product(product((1,2),repeat=2),repeat=4):
    F=named(w); B,free=capture(F,cyc)
    assert not free
    assert all(B[j][s]==a and B[j][i]==b and sum(B[j])==a+b
               for j,((s,i),(a,b)) in enumerate(zip(cyc,w)))
    early,earlyfree=capture(named(w,True),cyc,middle)
    assert early==B and not earlyfree
    M=sp.Matrix(B)
    absolute_det=abs(int(M.det()))
    assert absolute_det==abs(prod(a for a,b in w)-prod(b for a,b in w))
    delta=[1]
    for j in (1,2,3):
        products=[abs(v) for v in minors(M,j) if v]
        assert all(v&(v-1)==0 for v in products)
        delta.append(min(products))
    delta.append(absolute_det)
    smith=smith_normal_form(M,domain=ZZ)
    diag=tuple(delta[i+1]//delta[i] for i in range(4))
    assert diag==tuple(abs(int(smith[i,i])) for i in range(4))
    S[diag]+=1
    if absolute_det:
        odd=absolute_det//(absolute_det&-absolute_det)
        oddparts.add(odd)
        for p in (3,5,7):
            if absolute_det%p==0:
                first[p]=min(first.get(p,99),sum(a+b for a,b in w))
assert first=={3:10,5:12,7:11}
assert oddparts=={1,3,7,15}
assert sum(S.values())==256 and S[(1,1,1,7)]==8 and S[(1,1,1,15)]==2

for d in [(2,2,1,1),(2,2,2,1),(2,2,2,2)]:
    F=named(tuple((x,1) for x in d))
    B,free=capture(F,cyc)
    M=sp.Matrix(B)
    assert not free and abs(M.det())==prod(d)-1
    for Q in combinations(range(4),3):
        assert gcd(*minors(M[list(Q),:],3))==1
    for i in range(16):
        assert capture(F[:i]+F[i+1:],cyc)[1]
    for q in (2,3,4,5,7,8,9,14,15):
        reached={tuple(sum(a*b for a,b in zip(row,x))%q for row in B)
                 for x in product(range(q),repeat=4)}
        g=gcd(prod(d)-1,q)
        target={(u,v,w,z) for u,v,w,z in product(range(q),repeat=4)
                if (z-d[3]*w+d[3]*d[2]*v-d[3]*d[2]*d[1]*u)%g==0}
        assert reached==target

pi=(0,2,1,3)
def carry(F):
    M,E,k,eps=F
    P=frozenset(frozenset(pi[i] for i in w) for w in M)
    A=tuple(sorted(pi[i] for i in E))
    Q={pi[i]:b for i,b in zip(E,eps)}
    return P,A,pi[k],tuple(Q[i] for i in A)
F=named(((2,1),(2,1),(2,1),(1,1)))
Ft=tuple(carry(f) for f in F)
Wt=[tuple(pi[i] for i in w) for w in cyc]
B,T=capture(F,cyc); Bt,Tt=capture(Ft,Wt)
assert not T and not Tt
assert Bt==tuple(tuple(b[pi[i]] for i in ids) for b in B)
Bf,Tf=capture(Ft,cyc)
assert not any(Bf[0]) and all(g[0]==0 for g in Tf)
assert (0,0,1,0) in Tf
assert gcd(*minors(sp.Matrix([Bf[1],Bf[3]]),2))==1

for tail,charge in [((2,1,1),3),((2,2,1),5),((2,2,2),9)]:
    F=[]
    for (s,i),a in zip(tri,tail):
        k=next(j for j in (0,1,2) if j not in (s,i))
        F.append(uc(s,i,k))
        if a==1:
            F.append(uc(i,s,k))
        else:
            F.extend((probe(i,s,0,1,k),probe(s,i,1,1,k)))
    assert len(set(F))==sum(tail)+3
    for i in range(3):
        B,U=capture(tuple(F),(*tri,(i,3)))
        assert abs(sp.Matrix([b[:3] for b in B[:3]]).det())==charge
        if tail[i]==1:
            assert (0,0,0,1) in U
        else:
            assert not U and B[3]==(0,0,0,0)
print('104 upper signatures; 256 profiles in each clock; exact Smith, depths, paw and carried/frozen controls verified.')
