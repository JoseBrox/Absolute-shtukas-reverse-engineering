#!/usr/bin/env python3
"""Actual projected root kernels, gluing conductor, primitive Apéry output."""
from itertools import product
from math import lcm
from sympy import Matrix,eye,zeros
from sympy.matrices.normalforms import hermite_normal_form
from multi_root_tracked_branch_prices import apery, valuation
from relative_native_frobenius_square import smith, power_matrix

def kernel_image(P, A):
    # The upper-pivot columns of the joined column HNF are the exact
    # intersection of its image with zero in the A block.
    H = hermite_normal_form(Matrix.vstack(P, A))
    piv = [max(i for i in range(H.rows) if H[i,j]) for j in range(H.cols)]
    assert piv == sorted(set(piv))
    return H[:P.rows, [j for j,i in enumerate(piv) if i < P.rows]]

def branch(p,N,m,a,k=None):
    ratios=(m,m) if k is None else (m,m,k)
    L=N*lcm(*ratios);aexp=[L//(N*v) for v in ratios]
    s=apery(aexp,L)
    limits=[N*m,m]+([] if k is None else [k])
    D=list(product(*(range(v) for v in limits)));idx={d:i for i,d in enumerate(D)}
    r=len(D)
    def mult(side):
        Z=zeros(r,r)
        for i,t in enumerate(D):
            u=list(t);u[side]+=a
            for j in range(len(u)-1,0,-1):
                q,u[j]=divmod(u[j],ratios[j]);u[0]+=m*q
            power,u[0]=divmod(u[0],N*m)
            Z[idx[tuple(u)],i]=p**power
        return Z
    A=Matrix.hstack(mult(0),-mult(1));P=Matrix.hstack(zeros(r,r),eye(r))
    K=kernel_image(P,A)
    beta=zeros(L,r)
    for j,t in enumerate(D):
        v=sum(x*y for x,y in zip(t,aexp));i=v%L
        beta[i,j]=p**((v-s[i])//L)
    d=(L//(N*m))*min(a,m-a)
    expected=sorted(p**((d+v-s[(d+v)%L])//L) for v in s)
    assert smith(beta*K)==expected
    dlt=sorted(p**((d+v)//L) for v in s)
    norm=Matrix.diag(*(p**(v//L) for v in s))
    assert smith(norm*beta*K)==dlt
    # Recompute true kernel after the two roots become the SAME branch root.
    U=zeros(L,L);u=a*aexp[0]
    for j,v in enumerate(s):
        U[(v+u)%L,j]=p**((v+u-s[(v+u)%L])//L)
    assert smith(kernel_image(Matrix.hstack(zeros(L,L),eye(L)),Matrix.hstack(U,-U)))==[1]*L
    if k is None:
        z=p**valuation(m,p)*power_matrix(p,m*N,m-1)
        assert sum(valuation(v,p) for v in smith(z))==m*N*valuation(m,p)+m-1
    return True

def ap_control(p,N,ratios,d):
    L=N*lcm(*ratios);s=apery([L//(N*m) for m in ratios],L)
    u=[v+L*max(0,(s[(v+d)%L]-v-d)//L) for v in s]
    def shift(src,a):
        M=zeros(L,L)
        for j,v in enumerate(src):
            i=(v+a)%L
            assert v+a>=s[i]
            M[i,j]=p**((v+a-s[i])//L)
        return M
    M0=shift(u,0);M1=shift(u,d)
    A=Matrix.vstack(Matrix.hstack(eye(L),M0,zeros(L,L)),Matrix.hstack(zeros(L,L),M1,-eye(L)))
    P=Matrix.hstack(zeros(L,2*L),eye(L))
    Y=kernel_image(P,A)
    ds=smith(Y)
    assert ds==sorted(p**((d+v-s[(d+v)%L])//L) for v in u)
    assert sum(valuation(i,p) for i in ds)==d+sum((v-w)//L for v,w in zip(u,s))
    # Independent repetition on the true normalized ambient.
    Z=power_matrix(p,L,d);O=eye(L);O0=zeros(L,L)
    B=Matrix.vstack(Matrix.hstack(O,O,O0),Matrix.hstack(O0,Z,-O))
    assert sum(valuation(i,p) for i in smith(kernel_image(P,B)))==d
    if ratios==(2,3,7) and N==d==1:
        assert ds==[1]*30+[p]*12
    if ratios==(2,3,7) and N==1 and d==5:
        assert ds==[1]*29+[p]*11+[p**2]*2
    return True

if __name__=='__main__':
    print(sum(branch(p,N,m,a,k) for p,N,m,k in product((2,3,5),range(1,3),range(2,5),(None,3,4))
              for a in range(1,m)), 'actual two-/three-root branch kernel and conductor checks')
    print(sum(ap_control(p,N,m,d) for p,N,m,d in product((2,3,5),range(1,3),((2,3),(2,2,3),(2,3,7)),(1,2,5))),
          'actual Apéry and normalized primitive kernel-output checks')
