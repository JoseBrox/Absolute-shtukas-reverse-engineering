#!/usr/bin/env python3
"""Exact native ramified multiplication and relative lattice sandwich checks."""
from itertools import product
from random import Random
from sympy import Matrix, ZZ, diag, eye, zeros
from sympy.matrices.normalforms import hermite_normal_form
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp
from cyclotomic_bit_atlas import smith
from six_edge_primitive_price import kernel_image
from relative_primitive_filtration import valuation


def power_matrix(p,N,a):
    T=zeros(N,N)
    for j in range(N):
        q,r=divmod(j+a,N)
        T[r,j]=p**q
    return T


def ramified():
    count=0
    for p,N,m,a in product((2,3,7),range(1,8),range(1,6),range(16)):
        d=smith(power_matrix(p,N,a))
        fine=smith(power_matrix(p,N*m,a*m))
        assert fine==[v for u in d for v in [u]*m]
        for h in range(1,5):
            n=sum(v%p**h==0 for v in d)
            assert n==min(N,max(0,a-N*(h-1)))
        count+=1
    return count


def groups(A,P):
    C=Matrix.vstack(A,P)
    H,U,V=(Q.to_Matrix() for Q in smith_normal_decomp(DomainMatrix.from_Matrix(C).convert_to(ZZ)))
    assert U*C*V==H
    d=[abs(int(H[i,i])) for i in range(min(H.shape)) if H[i,i]]
    L=U.inv()[:,:len(d)]
    E=hermite_normal_form(L[:A.rows,:])
    # The actual projected lattice E need not itself be saturated.
    R=(E.T*E).inv()*E.T*A if E.cols else zeros(0,A.cols)
    assert E*R==A
    assert all(v.q==1 for v in R)
    return d,smith(kernel_image(P,A)),smith(R)


def sandwich():
    rng=Random(139)
    count=0
    for p,n in product((2,3,5,7),range(2,7)):
        for _ in range(9):
            V,W=3,3
            source=[rng.randrange(2) for _ in range(n)]
            target=[rng.randrange(2) for _ in range(V+W)]
            entries=[rng.randint(-5,5) for _ in range(n*(V+W))]
            C=Matrix(V+W,n,entries)
            for i,j in product(range(V+W),range(n)):
                if source[j]>target[i]:
                    C[i,j]*=p
            D=diag(*(p**u for u in target))*C
            for j,u in enumerate(source):
                D[:,j]=D[:,j]/p**u
            assert all(x.q==1 for x in D)
            a=groups(C[:V,:],C[V:,:]);b=groups(D[:V,:],D[V:,:])
            for ds,es in zip(a,b):
                assert len(ds)==len(es)
                assert abs(sum(valuation(x,p) for x in ds)-sum(valuation(x,p) for x in es))<=len(ds)
                for h in range(1,8):
                    assert sum(x%p**(h+1)==0 for x in ds)<=sum(x%p**h==0 for x in es)
                    assert sum(x%p**(h+1)==0 for x in es)<=sum(x%p**h==0 for x in ds)
            count+=1
    return count


def primitive_at_root(p):
    # A has degree zero unit on s; P(s,t)=z(s+t)v.  Whole A ranks:
    Z=power_matrix(p,2,1);A=Matrix.hstack(eye(2),zeros(2,2))
    P=Matrix.hstack(Z,Z)
    assert smith(kernel_image(P,A))==[1,p]
    # At old grade zero choose zv in W, at inserted grade choose v in W.
    A0=Matrix([[1,0]])
    assert smith(kernel_image(Matrix([[1,1]]),A0))==[1]
    assert smith(kernel_image(Matrix([[p,p]]),A0))==[p]


if __name__=='__main__':
    print(ramified(),'exact ramified multiplication/refinement pairs')
    for p in (2,3,7,47,257):
        primitive_at_root(p)
    print('5 genuine order-two marked primitive examples')
    print(sandwich(),'exact finite lattice sandwiches, with three charge groups each')
