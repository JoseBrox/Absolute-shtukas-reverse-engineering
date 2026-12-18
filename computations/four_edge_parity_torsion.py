#!/usr/bin/env python3
"""Exact checks of arbitrary-torsion parity encoding and smallest odd-prime rank."""
from itertools import combinations
from sympy import Matrix,zeros
from check_parity_weighted import high_columns,smith
from check_parity_two_row import manual_smith

edges=list(combinations(range(4),2))


def parity_upper(i,j,k=None):
    """Positive-cut columns, optionally in a single occupancy sector."""
    upper=high_columns(i,j,4)
    if k is None:return upper
    inds=[t for t in range(16) if t.bit_count()==k]
    restricted=[v[inds,:] for v in upper]
    return [v for v in restricted if any(v)]


def relation_columns(n,edge_partitions,k=None):
    out=[]
    for (i,j),p in zip(edges,edge_partitions):
        for block in p:
            # Use adjacent pairs instead of the proof's spanning-star choice.
            for a,b in zip(block,block[1:]):
                d=[int(x==a)-int(x==b) for x in range(1,n)]
                out.extend(Matrix.vstack(*(t*v for t in d)) for v in parity_upper(i,j,k))
    nmask=16 if k is None else sum(t.bit_count()==k for t in range(16))
    return Matrix.hstack(*out) if out else zeros((n-1)*nmask,0)


def encode(relations):
    nvar=len(relations[0]);assert all(len(r)==nvar for r in relations)
    group=[];A=[];B=[]
    for rel in relations:
        coeff=[-sum(rel),*rel];pos=[];neg=[]
        for i,a in enumerate(coeff):
            for _ in range(abs(a)):
                (pos if a>0 else neg).append(len(group));group.append(i)
        assert len(pos)==len(neg)
        for j in range(len(pos)):
            A.append((pos[j],neg[j]))
            B.append((neg[j],pos[(j+1)%len(pos)]))
    for i in range(nvar+1):
        if i not in group:
            A.append((len(group),));B.append((len(group),));group.append(i)
    C=[tuple(i for i,j in enumerate(group) if j==k) for k in range(nvar+1)]
    inert=[(j,) for j in range(len(group))]
    # Physical edge order is 01,02,03,12,13,23.
    return len(group),[A,C,inert,inert,C,B]


def exact_check(M, ds):
    a=smith(M);b=manual_smith(M)
    assert a==b and [d for d in a if d!=1]==ds,(M.shape,a,b,ds)
    return len(a)


def main():
    N=Matrix([[1,1,1,1],[1,0,1,0],[0,1,1,0],[0,0,1,0]])
    assert abs(N.det())==1
    for m in (1,2,3,4,5,8,13):
        n,P=encode([[m]])
        M=relation_columns(n,P,1)
        exact_check(M,[m] if m>1 else [])
        print('cyclic relation',m,'coefficient vertices',n,'smith check passed')
    for rel in ([[2,0,0],[0,4,0],[0,0,9]], [[2,4,0],[0,0,0]], [[0,0],[0,0]], [[5,4],[7,-2]]):
        n,P=encode(rel);T=[x for x in smith(Matrix(rel)) if x!=1]
        exact_check(relation_columns(n,P,1),T)
        print('presentation',rel,'expected finite factors',T,'passed')
    RGS=('00112','00121','00122','01201','01120','01012')
    P=[[tuple(i for i,x in enumerate(p) if x==c) for c in sorted(set(p))] for p in RGS]
    M=relation_columns(5,P)
    assert exact_check(M,[2,6])==56
    for k,s in enumerate(([],[6],[2],[],[])):exact_check(relation_columns(5,P,k),s)
    print('Rank-four witness: all 5 integral occupancy blocks passed (whole SNF rank 56, nonunits 2 and 6).')


if __name__=='__main__':main()
