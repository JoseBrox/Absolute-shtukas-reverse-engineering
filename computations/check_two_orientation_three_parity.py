#!/usr/bin/env python3
"""Exact parity retrofit for the both-orientation three-edge literal chart."""
from fractions import Fraction as Q
from itertools import product,combinations_with_replacement
from pathlib import Path
import runpy
import sympy as S

orig=runpy.run_path(Path(__file__).with_name("check_two_orientations_literal_three_star.py"))
n=120000
s,t,v=[orig[k] for k in ("s","t","v")]
atoms=orig["atoms"];canon,tab=[orig[k] for k in ("canon","tab")]
I=orig["I3"]; pairs=orig["pairs"]; minors=orig["minors"]
p,c=orig["p"],orig["c"];pL,pH=orig["pL"],orig["pH"];cL,cH=orig["box"][c]
assert 2*pL+(8*v-2)*cH>0
assert 2-2*pH+(2-8*v)*cL>0
assert (n*s)%9==0 and (n*t)%72==0

# Reverse (transpose-dual) packet modifies the high target by the source.
def rev(orient,shear):
    order=(1,2,0) if orient==1 else (0,2,1)
    A=list(I)
    if shear:
        i=order[0]
        A[i]=tuple(int(j==i)+int(j==2) for j in range(3))
    return tuple(A[j] for j in order),order
for o1,o2,k1,k2 in product((1,-1),(1,-1),(0,1),(0,1)):
    A,a=rev(o1,k1);B,b=rev(o2,k2)
    assert all(abs(j)<=1 for k in (1,2,3) for j in minors(A+B,k))
    got={(a[i],b[j]) for i,j in pairs(A,B)}
    target={(j,j) for j in range(3)}
    if o1==o2 and k1!=k2:
        high=a[0]
        target={(i,j) for i,j in target if i not in (2,high)}|{(2,high),(high,2)}
    assert got==target

# Ledger entry: six D scores, coded raw E packet and relative role.
zero=(0,)*6; blank=(zero,None)
L={a:[] for a in atoms}
def clone(d,tag,count,word):L[word]+=[(d,tag)]*count
# At each of the three outer-two-plus words, match x packets by row
# labels in their signed-vector, minority, selector and source/target roles.
for m in range(3):
    d=tuple(2*(-1 if i==m else 1) if i<3 else 0 for i in range(6))
    for lane,selector,num in [("a",None,int(n*s/9))]+[("b",r,int(n*t/72)) for r in product((-1,1),repeat=3)]:
        for yzw in product((-1,1),repeat=3):
            if yzw.count(1)!=2: continue
            clone(d,(lane,m,selector,"+"),num,(1,*yzw))
            clone(tuple(-a for a in d),(lane,m,selector,"-"),num,(1,*yzw))
            clone(zero,(lane,m,selector,"s"),num,(-1,*yzw))

outer=[(0,(1,1,1,1),(1,-1,1,1),1),
       (1,(-1,1,1,1),(-1,1,-1,1),1),
       (2,(1,-1,-1,-1),(1,-1,-1,1),-1)]
for i,tar,src,orient in outer:
    d=tuple(2*int(j==3+i) for j in range(6))
    clone(d,("c",i,orient,"+"),int(n*v),tar)
    clone(tuple(-a for a in d),("c",i,orient,"-"),int(n*v),tar)
    clone(zero,("c",i,orient,"s"),int(n*v),src)

# Synchronize D fills across all x=+, outer-one-plus words, independently
# of the reserved reverse source rows already using one of those words.
fillwords=[a for a in atoms if a[0]==1 and a[1:].count(1)==1]
for a in fillwords:
    L[a]+=[blank]*(int(n*v)-len(L[a]))
    assert len(L[a])==n*v

def fill(d,nrows):
    assert nrows%6==0
    for a in fillwords:
        clone(d,None,nrows//6,a)
        clone(tuple(-z for z in d),None,nrows//6,a)
fill((1,1,1,0,0,0),int(8*(s+t)*n/3))
for j in range(6):
    fill(tuple(int(i==j) for i in range(6)),int(n*(Q(1,4)-(Q(32,3)*(s+t) if j<3 else 8*v))))
for a in atoms:
    assert len(L[a])<=n//16
    L[a]+=[blank]*(n//16-len(L[a]))
    assert all(sum(d[i] for d,_ in L[a])==0 for i in range(6))
for i,j in product(range(6),repeat=2):
    assert sum(d[i]*d[j] for a in atoms for d,_ in L[a])==n//4*int(i==j)
for j,k in ((1,2),(1,3),(2,3)):
    for a in atoms:
        if a[j]==a[k]:continue
        b=tuple(-c if i in (j,k) else c for i,c in enumerate(a))
        for (d,r),(f,s0) in zip(L[a],L[b]):
            assert d==f
            if r!=s0:
                r,s0=r or s0,s0 if r else r
                assert s0 is None and r[0]=="c" and r[3]=="s"
    for e,tar,src,orient in outer:
        if src[j]!=src[k]:
            assert tar[j]==tar[k]==orient
        else:
            assert tar[j]==tar[k]==src[j]==src[k]

# Parity covariances on ordinary graph pairs use the smaller structural
# coefficient, since the two source-shift inequalities above prevent all
# grade inversions on the opposite native edge.
marks=orig["all_marks"]([(0,1),(0,2),(0,3)])
for j,k in ((1,2),(1,3),(2,3)):
    marks["P",j,k]=([a[j]*a[k] for a in atoms],None,1)
C=J=0; seen={}
for a,b in combinations_with_replacement(marks,2):
    A,x,N0=marks[a];B,y,N1=marks[b]
    R=tab(A,B); key=canon(R)
    if a[0]==b[0]=="P": z=int(a==b)
    elif a[0]=="P" or b[0]=="P":
        if a[0]=="P": _,j,k=a; w=y
        else: _,j,k=b; w=x
        z=min((w[j],w[k]),key=lambda q:S.sympify(q).subs(p,orig["q"](orig["p0"])))
    else:z=orig["cov"](a,b,x,y)
    z=S.expand(z)
    aa,bb,score=seen.setdefault(key,(a,b,z))
    assert z==score,(a,b,z,aa,bb,score)
    if all(sum(u!=0 for u in col)==1 for col in zip(*R)):assert z==N0; C+=1
    if a!=b and all(sum(u!=0 for u in row)==1 for row in R):assert z==N1; C+=1
    if all(R[i][j]*16==sum(R[i])*sum(row[j] for row in R) for i,j in product(range(len(R)),range(len(R[0])))):
        assert z==0;J+=1
print("BOTH-ORIENTATIONS THREE-EDGE PLUS PARITY",len(marks),len(marks)*(len(marks)+1)//2,len(seen),C,J)
