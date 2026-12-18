#!/usr/bin/env python3
"""Exact non-TU maximal-minor controls and bordered-kernel output checks."""
from itertools import combinations
from math import prod
from random import Random
from sympy import Matrix,ZZ,eye,zeros,kronecker_product
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp
from check_parity_weighted import high_columns,smith
from check_parity_two_row import manual_smith


def raw(B, choices):
    out=[]
    for j,c in enumerate(choices):
        if c=='whole': E=list(eye(16).columnspace())
        elif c=='zero': E=[]
        elif isinstance(c,int):
            E=[eye(16)[:,i] for i in range(16) if i&c==c]
        else:E=high_columns(*c,4)
        out.extend(kronecker_product(B[:,j],v) for v in E)
    return Matrix.hstack(*out) if out else zeros(B.rows*16,0)


def height(B):
    r=B.rows
    ans=max(abs(int(B[:,list(s)].det())) for s in combinations(range(B.cols),r))
    assert ans>0
    return ans


def charge(M, double=False):
    a=smith(M)
    if double:assert a==manual_smith(M)
    return prod(a)


def saturation(M):
    D,U,V=smith_normal_decomp(DomainMatrix.from_Matrix(M).convert_to(ZZ))
    assert U.to_Matrix()*M*V.to_Matrix()==D.to_Matrix()
    rank=sum(s!=0 for s in D.diagonal())
    return U.to_Matrix().inv()[:,:rank],V.to_Matrix()[:,rank:]


def verify(B,p,cuts,g):
    r=B.rows;d=height(B);M=raw(B,cuts)
    raw_J=charge(M,True);assert raw_J<=2**(7*r)*d**16
    A,P=M[:16*p,:],M[16*p:,:]
    ker=saturation(A)[1];Y=P*ker;G=kronecker_product(g,eye(16));SY=saturation(Y)[0]
    assert all(x.q==1 for x in SY)
    J=charge(Y,True);Jg=charge(G*Y,True);Jsg=charge(G*SY,True)
    Jborder=charge(Matrix.vstack(A,G*P),True)
    assert raw_J%J==0 and Jborder%Jg==0 and Jg%Jsg==0
    return raw_J


def main():
    rng=Random(169170)
    cases=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3),'whole','zero',1,5,8]
    n=0
    for r in (2,3,4):
        for it in range(6):
            B=Matrix.hstack(2*eye(r),Matrix([[rng.randrange(-5,6) for _ in range(3)] for _ in range(r)]))
            cuts=[rng.choice(cases) for _ in range(B.cols)]
            p=r-1;g=Matrix([[rng.choice((-4,-1,1,7))]])
            v=verify(B,p,cuts,g)
            T=eye(r);T[0,1]=4001
            X=T*B
            assert height(X)==height(B) and charge(raw(X,cuts))==v
            n+=1
    print(n,'non-TU full-minor bounds, primitive kernel-output divisibilities, and large unimodular basis changes passed.')


if __name__=='__main__':main()
