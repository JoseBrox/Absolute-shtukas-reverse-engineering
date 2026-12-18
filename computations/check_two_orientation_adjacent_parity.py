#!/usr/bin/env python3
"""Independent geometry and equal-table extension of the adjacent two-orientation chart."""
from fractions import Fraction as Q
from itertools import product,combinations_with_replacement
from pathlib import Path
import runpy
import sympy as S
orig=runpy.run_path(Path(__file__).with_name("check_two_orientations_literal_adjacent.py"))
n=orig["n"];s,u,v=(orig[q] for q in ("s","u","v"))
atoms=orig["atoms"];tab,canon=(orig[q] for q in ("tab","canon"))
old=orig["all_marks"]([(0,1),(0,2)])
c,p=orig["c"],orig["p"]
p_lo,p_hi=orig['pL'],orig['pH']; c_lo,c_hi=orig['box'][c]
assert 2*p_lo+(8*v-2)*c_hi>0
assert 2-2*p_hi+(2-8*v)*c_lo>0

# Relocate common and private x packets to outer---, and use different
# x levels for the two almost-filled outer+++ target words.
packs=[
 (s,(1,-1,-1,-1),(-1,-1,-1,-1),(2,0,-2,0)),
 (u,(1,-1,-1,-1),(-1,-1,-1,-1),(2,0,0,0)),
 (u,(1,-1,-1,-1),(-1,-1,-1,-1),(0,0,2,0)),
 (v,(1,1,1,1),(1,-1,1,1),(0,2,0,0)),
 (v,(-1,1,1,1),(-1,1,-1,1),(0,0,0,2)),
]
# Put the nonzero ordinary scalar fills at identical indices in all three
# vertices of the x=+, one-outer-plus Hamming level; the four residue rows
# left over from the two outer axes go in otherwise unused extreme rows.
oneplus=[a for a in atoms if a[0]==1 and a[1:].count(1)==1]
ledger={a:[] for a in atoms}
for m,t,s0,d in packs:
    ledger[t]+=[d]*int(n*m)+[tuple(-x for x in d)]*int(n*m)
    ledger[s0]+=[(0,)*4]*int(n*m)
def share(d,count):
    a=count//6
    for q in oneplus:
        ledger[q]+=[d]*a+[tuple(-x for x in d)]*a
    rest=count-6*a
    assert not rest%2
    if rest:
        q=(1,-1,-1,-1)
        ledger[q]+=[d]*(rest//2)+[tuple(-x for x in d)]*(rest//2)
share((1,0,1,0),int(8*s*n))
for i in range(4):
    share(tuple(int(i==j) for j in range(4)),int(n*(Q(1,4)-(8*(2*s+u) if i in (0,2) else 8*v))))
for a in atoms:
    assert len(ledger[a])<=n//16
    ledger[a]+=[(0,)*4]*(n//16-len(ledger[a]))
    assert all(sum(d[i] for d in ledger[a])==0 for i in range(4))
for i,j in product(range(4),repeat=2):
    assert sum(d[i]*d[j] for a in atoms for d in ledger[a])==int(i==j)*n//4

for j,k in ((2,3),(1,3),(1,2)):
    for a in atoms:
        if a[j]!=a[k]:
            swap=tuple(-b if i in (j,k) else b for i,b in enumerate(a))
            assert ledger[a]==ledger[swap]
    # Any shear that actually moves a tested bit has source in its parity
    # middle and target in literal ++; otherwise the grade is constant on
    # its relevant extreme. Thus the shear preserves the parity high plane.
    for m,t,s0,d in packs:
        assert (t[j]==t[k] and s0[j]==s0[k] and t[j]==s0[j]) or (t[j]==t[k]==1 and s0[j]!=s0[k])

# Independent evaluation of each old-old table uses the closed rank
# skeleton; the new rank-two graph gives the literal smaller coefficient.
marks=dict(old)
for j,k in ((2,3),(1,3),(1,2)):
    marks[("P",j,k)]=([a[j]*a[k] for a in atoms],None,1)
data={};bad=[];C=I=0
for a,b in combinations_with_replacement(marks,2):
    x,v,na=marks[a];y,w,nb=marks[b]
    R=tab(x,y); key=canon(R)
    if a[0]!=b[0] or a[0]!="P":
        if a[0]=="P" or b[0]=="P":
            if a[0]=="P": _,j,k=a
            else: _,j,k=b;w=v
            z=min((w[j],w[k]),key=lambda q:S.sympify(q).subs(p,orig["q"](orig["p0"])))
        else: z=orig["cov"](a,b,v,w)
    else: z=int(a==b)
    z=S.expand(z)
    first=data.setdefault(key,(a,b,z))
    if z!=first[2]: bad.append((a,b,z,first))
    if all(sum(t!=0 for t in col)==1 for col in zip(*R)):
        assert z==na
        C+=1
    if a!=b and all(sum(t!=0 for t in row)==1 for row in R):
        assert z==nb
        C+=1
    if all(R[i][j]*16==sum(R[i])*sum(row[j] for row in R) for i,j in product(range(len(R)),range(len(R[0])))):
        assert z==0
        I+=1
print("ADJACENT-PLUS",len(marks),len(marks)*(len(marks)+1)//2,len(data),C,I,"BAD",len(bad),bad[:5])
assert not bad

def varied_physical(U,J,C0,P0):
    x,_coeff,_norm=old[U+((J,),)]
    y,_coeff,_norm=old[C0+((),)]
    return tab(x,list(zip(y,marks[P0][0])))
for xe in ((0,1),(0,2)):
    sx,xi=xe
    eg=(0,(2 if xi==1 else 1))
    z=eg[1]; P0=("P",min(xi,3),max(xi,3))
    for X0,Y0 in (eg,):
        for sign in (-1,1):
            U0=('U',sx,xi,sign,1); C0=('C',X0,Y0,sign)
            A=varied_physical(U0,3,C0,P0); B=varied_physical(U0,z,C0,P0)
            assert canon(A)==canon(B),(A,B,U0,C0)
            Utop=old[U0+((3,),)][1];Ubottom=old[U0+((z,),)][1]
            Upar=old[C0+((xi,),)][1];F0=old[C0+((),)][1]
            upper=orig["cov"](U0+((3,),),C0+((xi,),),Utop,Upar)
            lower=orig["cov"](U0+((z,),),C0+((),),Ubottom,F0)
            assert S.expand(lower-upper)==S.Rational(1,2)-p
print("compound U/C tables: both edges, common-coordinate orientations, both biases, exact gap 1/2-p")
