#!/usr/bin/env python3
"""Actual determinant cup, inherited paired coordinates, and self-dual composition."""
from itertools import product
from sympy import eye,zeros,Matrix
from cyclotomic_bit_atlas import smith
from six_edge_primitive_price import kernel_image
from native_relative_price_refinement import power_matrix

def symbolic_forms():
    B=zeros(16,16)
    for i in range(16):B[i,15^i]=(-1)**i.bit_count()
    assert B.T==B and B*B==eye(16)
    U=zeros(16,16);U[4,15]=U[8,15]=1
    V=B*U.T*B
    S=U-V;I=eye(16)
    assert S*S==zeros(16,16)
    assert S.T*B==-B*S
    assert (I+S).T*B*(I+S)==B
    assert (I+S)*(I-S)==I
    return B,U,V

def orders():
    count=0
    for N,M,m in product(range(5,9),range(1,16,2),range(1,16,2)):
        a0,a1,b0,b1=M,(M-1)//2,0,M
        res=[sum([ [a0,a1][(x>>i)&1] if i<2 else [b0,b1][(x>>i)&1] for i in range(4)]) for x in range(16)]
        fine=[m*r+(m-1)//2*(x&3).bit_count() for x,r in enumerate(res)]
        d=2*(a0+a1+b0+b1)
        assert all(r<N*M for r in res)
        assert all(r<m*N*M for r in fine)
        assert res[4]-res[15]==res[8]-res[15]==1
        assert fine[4]-fine[15]==fine[8]-fine[15]==1
        assert all(res[x]+res[15^x]==d for x in range(16))
        assert all(fine[x]+fine[15^x]==m*d+m-1 for x in range(16))
        assert all(fine[x]//m==res[x] for x in range(16))
        count+=1
    return count

def composition(B,p,z):
    # Work in the NATIVE homogeneous bases with z acting coefficientwise in
    # a ramified DVR. An integer representative for the presentation of sum,
    # its saturation, and the true middle constraint checks the same diagram
    # over the underlying base A. Ascending components use integral HNF.
    s=eye(16)[:,15];v=eye(16)[:,4]+eye(16)[:,8]
    N=z.rows
    from sympy import kronecker_product
    S=kronecker_product(s,eye(N));V=kronecker_product(v,eye(N))
    I=S;J=S+V*z;C=Matrix.hstack(I,J);L=Matrix.hstack(S,V)
    assert all(x==1 for x in smith(L))
    assert smith(C)==[1]*(2*N-1)+[p]
    form=kronecker_product(B,eye(N))
    assert I.T*form*I==zeros(N,N)
    assert I.T*form*J==zeros(N,N)
    assert J.T*form*J==zeros(N,N)
    # From x=0,z=e_v·1, any actual middle is i and remaining increment j.
    # Projection to v of I+J is multiplication by native z, so 1 fails;
    # p·1 succeeds. This identifies the actual generator of the quotient.
    assert sum(x%p==0 for x in smith(z))==1
    assert smith(Matrix.hstack(z,eye(N)[:,0]))==[1]*N

if __name__=='__main__':
    B,U,V=symbolic_forms()
    print(orders(),'exact inherited determinant/complement grade pairs')
    for p,N in product((5,7,47),range(5,11)):
        composition(B,p,power_matrix(p,N,1))
    print('18 actual root-matrix saturation/linking representatives; native adjoint and unit map exact')
