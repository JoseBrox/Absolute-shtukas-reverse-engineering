#!/usr/bin/env python3
"""Exact relative primitive control, optimal precision, and extension-tail tests."""
from itertools import product
from math import gcd,prod
from random import Random
from sympy import Matrix, ZZ, diag, eye, zeros, factorint
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp
from cyclotomic_bit_atlas import smith
from six_edge_primitive_price import split_coeff, joins, kernel_image
from triangle_particle_torsion import double


def valuation(d,p):
    k=0
    while d%p==0:
        k+=1
        d//=p
    return k


def check_relative(A,P):
    C=Matrix.vstack(A,P)
    H,U,V=(Q.to_Matrix() for Q in smith_normal_decomp(DomainMatrix.from_Matrix(C).convert_to(ZZ)))
    assert U*C*V==H
    d=[abs(int(H[i,i])) for i in range(min(H.shape)) if H[i,i]]
    L=U.inv()[:,:len(d)]
    assert all(x.q==1 for x in L)
    X=L[:A.rows,:]; E0=prod(smith(X*diag(*d)))
    Y=kernel_image(P,A)
    finite={p for n in d for p in factorint(n)}
    assert len(smith(Y))==len(d)-X.rank()
    for p in finite:
        prev=E0
        for h in range(1,1+max(valuation(n,p) for n in d)):
            now=prod(smith(X*diag(*(v//gcd(v,p**h) for v in d))))
            assert prev%now==0 and prev//now==p**valuation(prev//now,p)
            assert sum(v%p**h==0 for v in d)-valuation(prev//now,p)==sum(v%p**h==0 for v in smith(Y))
            prev=now
    return len(finite)


def six_edge(c,status=None):
    old,_=double(2,False)
    new,parts=split_coeff(old); I,J,T=joins(len(new),parts,3,status)
    A=Matrix.hstack(I,J,-c*T)
    P=diag(J,eye(T.cols))
    P=Matrix.hstack(zeros(P.rows,I.cols),P)
    return check_relative(A,P)


def sharp(p,e,h):
    C=diag(Matrix([[p**e,0],[p-1,p**(h-1)]]),
           Matrix([[p**(e-1),0],[1,p**(h+1)]]))
    D=C.copy();D[0,1]=-p**(h+e-1);D[2,3]=(p-1)*p**(h+e-1)
    assert smith(C)==smith(D)
    assert all(x%p**(h+e-1)==0 for x in C-D)
    A,A2=C[[0,2],:],D[[0,2],:]; P,P2=C[[1,3],:],D[[1,3],:]
    assert smith(A)==smith(A2)==[p**(e-1),p**e]
    K,K2=kernel_image(P,A),kernel_image(P2,A2)
    assert smith(K)==[p**(h-1),p**(h+1)] and smith(K2)==[p**h,p**h]
    def trunc(A,P,H):
        return kernel_image(Matrix.hstack(P,zeros(2,2)),Matrix.hstack(A,-p**H*eye(2)))
    def obs(K):
        return prod(smith(Matrix.hstack(K,p**h*eye(2))))
    assert obs(trunc(A,P,h+e))==obs(K)
    assert obs(trunc(A2,P2,h+e))==obs(K2)
    assert obs(trunc(A,P,h+e-1))==obs(trunc(A2,P2,h+e-1))
    check_relative(A,P);check_relative(A2,P2)


def extension_tails():
    count=0
    for p,exps in ((2,(3,2)),(2,(2,2,1)),(3,(2,1)),(5,(2,))):
        M=tuple(p**a for a in exps)
        G=set(product(*(range(a) for a in M)))
        def mul(q,u):
            return tuple(q*x%m for x,m in zip(u,M))
        def add(u,v):
            return tuple((x+y)%m for x,y,m in zip(u,v,M))
        gens=[{mul(i,u) for i in range(max(M))} for u in G]
        subs={frozenset(K) for K in gens}
        rng=Random(139)
        for _ in range(40):
            K,L=rng.choice(gens),rng.choice(gens)
            subs.add(frozenset(add(u,v) for u in K for v in L))
        for K in subs:
            def data(h):
                ph=p**h
                Gp={mul(ph,u) for u in G};Kp={mul(ph,u) for u in K}
                # |p^h (G/K)| counted independently as distinct cosets.
                Bp={min(add(u,k) for k in K) for u in Gp}
                return len(Gp),len(Kp),len(Bp)
            for a,b in product(range(4),repeat=2):
                g,k,v=data(a)
                assert k*v<=g
                assert data(a+b)[0]<=k*data(b)[2]
                count+=2
    return count


def random_relative():
    rng=Random(63312)
    for n in range(1,7):
        for _ in range(8):
            A=Matrix(n,n+2,[rng.randint(-3,3) for _ in range(n*(n+2))])
            P=Matrix(3,n+2,[rng.randint(-3,3) for _ in range(3*(n+2))])
            check_relative(A,P)
    return 48


if __name__=='__main__':
    for c in (0,1,2):
        six_edge(c)
    for u in ((0,1,1,1,1,1),(2,1,1,1,1,1),(1,1,1,1,1,0)):
        six_edge(1,u)
    print('6 genuine six-edge presentations/statuses: relative layers agree with independent kernel HNF')
    for p,e,h in product((2,3,7,47),(1,2,4),(1,2,5)):
        sharp(p,e,h)
    print('36 exact sharp depth-offset pairs')
    print(random_relative(),'seeded integer two-map presentations')
    print(extension_tails(),'exact finite-group tail inequalities')
