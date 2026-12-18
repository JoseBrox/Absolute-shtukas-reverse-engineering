#!/usr/bin/env python3
"""Exact prescribed single-prime graph-sum checks."""
from sympy import Matrix,eye,zeros
from check_parity_weighted import smith
from check_parity_two_row import manual_smith


def check(q):
    bits=tuple(map(int,bin(q)[3:]));k=len(bits);n=2*k+2
    G=eye(n);x=[G[:,i] for i in range(k+1)];y=[G[:,k+1+i] for i in range(k+1)]
    cols=[y[0]-x[0]]
    for i,e in enumerate(bits,1):cols.extend((x[i]-x[i-1],y[i]-2*y[i-1]-e*x[i]))
    D=Matrix.hstack(*cols,y[-1]);V=Matrix.hstack(*cols,x[-1]);assert (D-V).rank()==1
    assert smith(D)==manual_smith(D)==[1]*(n-1)+[q]
    assert smith(V)==manual_smith(V)==[1]*n
    for M,z in ((D,q),(V,1)):
        assert max(sum(abs(a) for a in row) for row in M.tolist())<=3
        assert max(sum(abs(a) for a in col) for col in M.T.tolist())<=4
        C=Matrix.vstack(Matrix.hstack(eye(n),eye(n)),Matrix.hstack(2*eye(n),2*eye(n)-M))
        assert smith(C)==manual_smith(C)==[1]*(2*n-1)+[z]
    assert (2*eye(n)-D).shape==V.shape


if __name__=='__main__':
    for q in (2,3,5,7,11,31,127,257,65537,104729,2147483647):check(q)
    print('44 exact Smith checks, with two implementations, for 11 prescribed primes including 2^31−1.')
