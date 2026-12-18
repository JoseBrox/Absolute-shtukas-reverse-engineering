#!/usr/bin/env python3
"""Exact finite scalar-cell and pair checks for the fixed residual sheet."""
from itertools import combinations,product
from collections import Counter
from fractions import Fraction
from sympy import Matrix,eye,zeros
from check_parity_weighted import high_columns,smith
from check_parity_two_row import manual_smith
from four_edge_parity_torsion import encode


def pairs():
    E=list(combinations(range(4),2))
    for e,f in combinations(E,2):
        M=Matrix.hstack(*(high_columns(*e,4)+high_columns(*f,4)))
        assert smith(M)==manual_smith(M)==[1]*12
    print('15 mixed parity pair joins have rank 12 and only unit Smith factors; upper mass 8 each.')


def stage():
    n,P=encode([[3]])
    edges=list(combinations(range(4),2))
    used=[k for k,p in enumerate(P) if len(p)<n]
    sources={}
    for k in used:
        e=edges[k]
        for status,vs in [('H',high_columns(*e,4)),('F',list(eye(16).columnspace())),('E',[])]:
            out=[]
            for block in P[k]:
                for a,b in zip(block,block[1:]):
                    d=[int(i==a)-int(i==b) for i in range(1,n)]
                    out.extend(Matrix.vstack(*(x*v for x in d)) for v in vs)
            sources[k,status]=out
    counts=Counter()
    for bits in product((Fraction(-1,2),Fraction(1,2)),repeat=4):
        for W in product((Fraction(1,4),Fraction(2)),repeat=4):
            g=[bits[edges[k][0]]+bits[edges[k][1]]/2 for k in used]
            def status(b,w):
                if -w<2*b<w:return 'H'
                return 'F' if 2*b>w else 'E'
            counts[tuple(status(b,w) for b,w in zip(g,W))]+=1
    assert sum(counts.values())==256 and counts['H','H','H','H']==16
    torsion=Counter()
    for key,mass in counts.items():
        rows=[v for k,s in zip(used,key) for v in sources[k,s]]
        M=Matrix.hstack(*rows) if rows else zeros(16*(n-1),0)
        d=smith(M);assert d==manual_smith(M)
        nonunits=tuple(x for x in d if x!=1);torsion[nonunits]+=mass
        if key==('H','H','H','H'):assert nonunits==(3,)
    print('State comparisons:',len(counts),'patterns, 256 scalar cells; Smith torsion count:',dict(torsion))


if __name__=='__main__':
    pairs();stage()
