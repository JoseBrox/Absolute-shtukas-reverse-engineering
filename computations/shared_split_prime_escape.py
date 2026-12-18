#!/usr/bin/env python3
"""Exact checked graph sum/Smith spectra and a finite scalar-cell mixture."""
from itertools import product
from fractions import Fraction
from sympy import Matrix,eye,zeros
from check_parity_weighted import smith
from check_parity_two_row import manual_smith


def graph(A):return Matrix.vstack(eye(A.cols),A)


def template(N,cyclic):
    S=zeros(N)
    for j in range(N-1):S[j+1,j]=1
    S[0,N-1]=int(cyclic)
    R=S.copy();R[0,N-1]=1;R[N-1,N-1]=2
    A=graph(2*eye(N));B=graph(S);U=graph(R)
    assert (S-R).rank()==1
    m=2**N-int(cyclic)
    for V,exp in ((B,[1]*(2*N-1)+[m]),(U,[1]*(2*N))):
        C=Matrix.hstack(A,V)
        assert smith(C)==manual_smith(C)==exp,(N,cyclic,smith(C))
    return A,B,U,m


def cell_test(N,cyclic):
    A,B,U,m=template(N,cyclic)
    n=0;bad_products=[]
    for b1,b2,b3,W in product((-1,0,1),(-1,0,1),(-1,0,1),(Fraction(1,2),Fraction(5,2))):
        def step(g,graph):
            if 2*g>W:return eye(2*N)
            if 2*g<-W:return zeros(2*N,0)
            return graph
        g1=Fraction(2*b1+b2,2);g2=Fraction(2*b1+b3,2)
        F=step(g1,A);G=step(g2,B);J=step(g2,U)
        p=smith(Matrix.hstack(F,G));q=smith(Matrix.hstack(F,J))
        assert len(p)==len(q) and all(x==1 for x in q)
        w=int(abs(2*g1)<W and abs(2*g2)<W);n+=w
        assert [x for x in p if x!=1]==([m] if w else [])
        bad_products.append(w)
    assert 0<n<54
    return n


if __name__=='__main__':
    for N in (2,3,4,5,7,9,11,13,19,23,31):
        for cyclic in (False,True):template(N,cyclic)
    print('44 actual integer Smith forms agree in two algorithms for the shift/repair family.')
    assert cell_test(3,True)==cell_test(3,False)
    print('108 exact scalar-cell comparisons match the both-high torsion law.')
