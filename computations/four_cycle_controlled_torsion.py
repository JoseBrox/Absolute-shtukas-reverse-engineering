#!/usr/bin/env python3
"""Independent exact checks of full occupancy torsion for the four-cycle encoder."""
from random import Random
from sympy import Matrix,zeros
from check_parity_weighted import smith
from check_parity_two_row import manual_smith
from four_edge_parity_torsion import encode,relation_columns


def check(rel):
    n,P=encode(rel);m=len(rel[0])
    groups=P[1];g={x:i for i,block in enumerate(groups) for x in block}
    def pushed(p):
        cols=[]
        for block in p:
            for a,b in zip(block,block[1:]):
                cols.append(Matrix([int(g[a]==i)-int(g[b]==i) for i in range(1,m+1)]))
        return Matrix.hstack(*cols) if cols else zeros(m,0)
    a,b=pushed(P[0]),pushed(P[-1])
    s=a.rank()+b.rank()-Matrix.hstack(a,b).rank()
    ds=smith(Matrix(rel))
    two=s-sum(x%2 for x in ds)
    assert two>=0
    for k,S in enumerate(([],[x for x in ds if x!=1],[2]*two,[],[])):
        T=relation_columns(n,P,k);lhs=smith(T);rhs=manual_smith(T)
        assert lhs==rhs and [x for x in lhs if x!=1]==S,(rel,k,lhs,rhs,S)


def main():
    for m in range(1,11):check([[m]])
    for rel in ([[2,0],[0,3]],[[1,2],[1,-3]],[[2,4,0],[0,0,0]],[[0,0],[0,0]],
                [[5,4],[7,-2]],[[2,0,0],[0,4,0],[0,0,9]],[[1,-1,0],[0,1,0]]):check(rel)
    rng=Random(146147)
    for _ in range(32):
        r,c=rng.randrange(1,4),rng.randrange(1,4)
        check([[rng.randrange(-3,4) for j in range(c)] for i in range(r)])
    print('49 presentations and 245 occupancy readouts agree with both exact integer Smith routines.')


if __name__=='__main__':main()
