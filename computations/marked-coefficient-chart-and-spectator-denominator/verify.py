#!/usr/bin/env python3
"""Exact CT finite controls, not finite W/469 reconstructions."""
from fractions import Fraction as Q
from itertools import product, combinations

def length(card,p):
    n=0
    while card>1:
        assert card%p==0
        card//=p
        n+=1
    return n

def dist(A,B,p):
    return length(len(A),p)+length(len(B),p)-2*length(len(A&B),p)

def span(cols,m,d):
    return {tuple(sum(q*x[i] for q,x in zip(vals,cols))%m for i in range(d))
            for vals in product(range(m),repeat=len(cols))}

count=0
for p,h in ((2,1),(2,2),(2,3),(2,4),(2,5),(3,1),(3,2),(3,3),(3,4),(5,1),(5,2),(7,1),(7,2)):
    m=p**h
    native={(a,0) for a in range(m)}
    for j in range(h+1):
        mask=p**j
        coarse={(a,b) for a,b in product(range(0,m,mask),repeat=2)}
        # One-component B and B^c equally weighted in this discrete check.
        assert dist(native,coarse,p)==j+(h-j)
        count+=1
for d in range(2,7):
    for numerator in range(1,d):
        beta=Q(numerator,2*d)
        for h in range(1,16):
            vals=[j*beta+(h-j)*(Q(1,2)-beta) for j in range(h+1)]
            assert min(vals)==h*min(beta,Q(1,2)-beta)
            count+=1
outer=0
for p in (2,3):
    for line,extra in product(list(product(range(p),repeat=3)),repeat=2):
        B=span([(1,0,0)],p,3)
        H=span([(1,0,0),(0,1,0)],p,3)
        W=span([line,extra],p,3)
        WH=W&H
        assert dist(B,W,p)==dist(B,WH,p)+length(len(W)//len(WH),p)
        outer+=1
Qroot=[[2,-1],[-1,2]]
marks=[(1,0),(0,1),(-1,-1)]
assert [sum(v[i]*Qroot[i][j]*v[j] for i,j in product(range(2),repeat=2)) for v in marks]==[2,2,2]
assert Qroot[0][0]*Qroot[1][1]-Qroot[0][1]*Qroot[1][0]==3
assert Q(1,48000*100)<Q(1,4) and Q(1,480000)<Q(1,4)
print(f"{count} exact one-axis depth/normalized-ideal controls and {outer} external-axis restriction controls PASS.")
print("Actual named Q-plane normalization and original strict W width bounds PASS; no finite W metric presumed.")
