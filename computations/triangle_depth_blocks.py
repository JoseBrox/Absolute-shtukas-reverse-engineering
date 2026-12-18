#!/usr/bin/env python3
"""Exact signed-state transducers and actual triangle occupancy Smith forms."""
from math import isqrt
from four_edge_parity_torsion import relation_columns
from triangle_particle_torsion import partitions
from cyclotomic_bit_atlas import smith
from two_row_parity import manual_smith

PROGRAMS=[
    ((4,2,3,5,1,5,0)+(4,2,3,1,5,0)*6+(4,2,4,0,5,0,4,0),1140973),
    ((5,1,3,5,1,3,2,4,2,3,1,5,0)+(4,2,3,1,5,0)*3+(4,2,3,2,4,0,4,2,3,2,4,0,4,2,4,0),2**18),
    ((4,5,0,4,2,4,0,5,1,5,0,4,0,5,0),47),
    ((4,5,0,4,2,4,0,5,0,4,0),16),
]


def magnitudes(code):
    v=[1,0,0,0,0,0]
    for t in code:
        c=t%3;base=0 if t>=3 else 3
        v[t]=sum(v[base+i] for i in range(3) if i!=c)
        assert v[t]>0
    assert code[-1]==0
    return v[0]


def rows(code,k):
    records=[(0,0,0)];last=1
    for _ in range(k):
        v=[last,0,0,0,0,0]
        for t in code:
            c=t%3;base=0 if t>=3 else 3
            last+=1;r=tuple(last if j==c else v[base+j] for j in range(3))
            assert sum(a!=0 for a in r)>=2
            records.append(r);v[t]=last
    records.append((last,0,0))
    assert len(records)==len(set(records))==len(code)*k+2
    return records


def check(code,q,k):
    T=rows(code,k);P=partitions(T);N=len(T);target=q**k
    elementary=[2] if q%2==0 else []
    for j in range(5):
        M=relation_columns(N,P,j)
        ds=smith(M);assert ds==manual_smith(M)
        expect=[[],elementary,elementary+[target],[target],[]][j]
        assert [x for x in ds if x!=1]==expect,(q,k,j,ds,expect)


if __name__=='__main__':
    for code,q in PROGRAMS:
        assert magnitudes(code)==q,(len(code),q,magnitudes(code))
        if q%2:assert all(q%d for d in range(2,isqrt(q)+1))
        check(code,q,1)
        if len(code)<20:check(code,q,2)
        print(len(code),'columns per block, factor',q,'verified',flush=True)
    print('30 exact occupancy Smith controls in two algorithms passed.')
