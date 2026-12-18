#!/usr/bin/env python3
"""Compare exact parity and cubic multiplication Smith forms for cyclic triples."""
from math import prod
from sympy import Matrix,Poly,ZZ,eye,symbols,zeros
from check_parity_weighted import smith
from check_parity_two_row import manual_smith
from four_edge_parity_torsion import relation_columns
from triangle_particle_torsion import partitions


def build(N):
    rows=[(0,0,0)]
    for j in range(N):
        a=[0,0,0]
        for k in (j,(j-1)%N,(j-5)%N):a[k%3]=k+1
        rows.append(tuple(a))
    rows.extend(((1,0,0),(0,2,0)))
    assert len(set(rows))==len(rows)==N+3
    return rows


def cubic(N):
    t=symbols('t');f=Poly(t**2+t+1,t,domain=ZZ);p=Poly(t**3-t+1,t,domain=ZZ)
    q=Poly(t**N-1,t,domain=ZZ).exquo(f)
    cols=[]
    for i in range(3):
        q0=(q*Poly(t**i,t,domain=ZZ)).rem(p)
        cols.append(Matrix([q0.nth(k) for k in range(3)]))
    M=Matrix.hstack(*cols)
    d=smith(M);assert d==manual_smith(M)
    return [x for x in d if x!=1]


def consolidate(ds):
    D=zeros(len(ds))
    for j,a in enumerate(ds):D[j,j]=a
    return [d for d in smith(D) if d!=1]


if __name__=='__main__':
    for m in (2,3,5,7,11,13,17,19):
        N=3*m;rows=build(N);p=partitions(rows)
        g=cubic(N);dyadic=[2]*(2+sum(d%2==0 for d in g))
        expect=[[],dyadic,consolidate(g+dyadic),g,[]]
        for k in range(5):
            R=relation_columns(len(rows),p,k)
            d=smith(R);assert d==manual_smith(R)
            assert [x for x in d if x!=1]==expect[k],(m,k,d,expect[k])
        print('N:',N,'vacancy Smith factors:',g,'check passed',flush=True)
    print('40 full integral occupancy Smith checks agree with the separate cubic presentation.')
