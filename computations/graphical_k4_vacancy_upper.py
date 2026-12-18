#!/usr/bin/env python3
"""Verify the tag-diagonal K4 vacancy controls and Laplace bound."""
from itertools import product
from random import Random
from math import prod
from sympy import Matrix
from cyclotomic_bit_atlas import smith
from two_row_parity import manual_smith
from four_edge_parity_torsion import relation_columns
from k4_pinned_transfer import E


def components(n,edges):
    C=[{i} for i in range(n)]
    for p in edges:
        for i,j in zip(p,p[1:]):
            a=next(T for T in C if i in T);b=next(T for T in C if j in T)
            if a is not b:C.remove(a);C.remove(b);C.append(a|b)
    return C


def check(n,P,expected=None):
    if len(components(n,[x for p in P for x in p]))!=1:return False
    q=[]
    for i in range(4):
        C=components(n,[h for e,p in zip(E,P) if i not in e for h in p]);q.append([T for T in C if 0 not in T])
    V=Matrix([[int(j in C) for j in range(1,n)] for c in q for C in c]) if any(q) else Matrix.zeros(0,n-1)
    z=smith(V);assert z==manual_smith(V)
    T=relation_columns(n,P,3);d=smith(T);assert d==manual_smith(T)
    g=[x for x in z if x!=1]
    assert g==[x for x in d if x!=1]
    assert prod(z)**4<=12**len(z)
    if expected is not None:assert g==expected
    return True


def modular(m):
    rows=[(a,b,c,(-a-b-c)%m) for a,b,c in product(range(m),repeat=3)]
    p=[]
    for i,j in E:
        pool={}
        for h,R in enumerate(rows):
            pool.setdefault(tuple(R[k] for k in range(4) if k not in (i,j)),[]).append(h)
        p.append(list(pool.values()))
    return len(rows),p


if __name__=='__main__':
    rng=Random(182183);c=0
    for _ in range(72):
        n=rng.randrange(4,14);P=[]
        for e in E:
            d={}
            for i in range(n):d.setdefault(rng.randrange(2+n//2),[]).append(i)
            P.append(list(d.values()))
        c+=check(n,P)
    for m in (2,3,4):c+=check(*modular(m),[m])
    print(c,'complete connected GRAPHICAL K4 occupancy controls agree in two integer algorithms.')
