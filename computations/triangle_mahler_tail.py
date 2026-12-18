#!/usr/bin/env python3
"""Independent parity-vs-resultant Smith controls for longer lag choices."""
from sympy import Matrix,Poly,ZZ,zeros,symbols
from check_parity_weighted import smith
from check_parity_two_row import manual_smith
from four_edge_parity_torsion import relation_columns
from triangle_particle_torsion import partitions
from triangle_resultant_prime_tail import consolidate


def build(N,d):
    rows=[(0,0,0)]
    for j in range(N):
        a=[0,0,0]
        for k in (j,(j-1)%N,(j-d)%N):a[k%3]=k+1
        rows.append(tuple(a))
    rows.extend(((1,0,0),(0,2,0)))
    assert len(set(rows))==len(rows)==N+3
    return rows


def polynomial_form(N,d):
    t=symbols('t');f=Poly(t**2+t+1,t,domain=ZZ)
    p=Poly(t**d+t**(d-1)+1,t,domain=ZZ).exquo(f)
    q=Poly(t**N-1,t,domain=ZZ).exquo(f)
    cols=[]
    for i in range(d-2):
        u=(q*Poly(t**i,t,domain=ZZ)).rem(p)
        cols.append(Matrix([u.nth(k) for k in range(d-2)]))
    R=Matrix.hstack(*cols)
    z=smith(R);assert z==manual_smith(R) and len(z)==d-2
    return [s for s in z if s!=1]


if __name__=='__main__':
    for d,N in ((8,15),(8,21),(11,21),(11,33),(14,33),(17,39),(23,51)):
        p=partitions(build(N,d));g=polynomial_form(N,d);v=[2]*(2+sum(k%2==0 for k in g))
        expect=[[],v,consolidate(g+v),g,[]]
        for k in range(5):
            R=relation_columns(N+3,p,k)
            z=smith(R);assert z==manual_smith(R)
            assert [x for x in z if x!=1]==expect[k],(d,N,k,z,expect[k])
        print('d,N:',d,N,'vacancy Smith factors:',g,'check passed',flush=True)
    print('35 full occupancy Smith checks agree with the separate power-basis presentation.')
