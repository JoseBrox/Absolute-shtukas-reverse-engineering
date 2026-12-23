#!/usr/bin/env python3
"""AP27AG exact finite primitive graph controls with the literal six right vectors.

The finite physical metrics are controls of the algebra only. They are not
a Gaussian metric or prescribed physical norms on the AP27W realization.
"""
from itertools import product
from math import prod
from sympy import Matrix, Rational as Q, diag, eye, zeros
from sympy.matrices.normalforms import hermite_normal_form as hnf

dim=18
e=[eye(dim)[:,i] for i in range(dim)]
r={i:e[i]+e[dim-1-i] for i in range(10,dim)}
r[15]+=e[12]
r[16]+=e[15]+e[10]
r[17]+=e[13]
t1,t2,lo,hi=10,13,14,17
ts=tuple(range(lo,hi+1))
D=tuple(r[i] for i in range(lo,hi))
E=tuple(e[i] for i in range(lo,hi))
right=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))

def im(A,V):
    return Matrix.hstack(*(A*v for v in V))

def integral(A):
    assert all(x.q==1 for x in A)
    return A.applyfunc(int)

def tensor_stack(v,x):
    return Matrix.vstack(*(u*x for u in v))

def mk(t):
    support=(e[:t1],[r[j] for j in range(t1,dim)],e[:t2],
             [r[j] for j in range(t2,dim)],e[:t],e[t:])
    A=Matrix.hstack(*(tensor_stack(right[j],x) for j,S in enumerate(support) for x in S))
    J=Matrix.hstack(*(tensor_stack(eye(6)[:,j],x) for j,S in enumerate(support) for x in S))
    assert A.rows==A.cols==3*dim
    return A,J

def gram(V,G):
    return V.T*G*V

def cut(G, inds):
    return G.extract(inds,inds)

def deg(V,G):
    return gram(V,G).det()

def determinant0(A):
    return A.det() if A.rows else 1

def main():
    raw=[mk(t) for t in ts]
    # Group a common 3E^3 basis by physical E_i first, then coefficient row.
    basis=[3*tensor_stack(eye(3)[:,j],x) for x in E for j in range(3)]
    Y=Matrix.hstack(*basis)
    lifts=[J*integral(A.inv()*Y) for A,J in raw]
    q=m=len(E)
    for k,L in enumerate(lifts):
        assert L==Matrix.hstack(lifts[-1][:,:3*k],lifts[0][:,3*k:])
    # Names are never changed: the tagged ambient domain is a comparison
    # device, and a literal column identity there verifies actual lifts.
    print(len(ts),"exact full-physical inverse concatenations and integral 3E^3 lifts")

    E_idx=tuple(range(lo,hi))
    bas=Matrix.hstack(e[8],e[9],*(r[i] for i in range(10,dim)),*(e[i] for i in range(10,dim)))
    assert abs(bas.det())==1
    inv=bas.inv()
    grD=Matrix.hstack(*D).extract(E_idx,range(q))
    assert grD==Matrix([[1,0,0],[0,1,1],[0,0,1]])  # native earlier band spill retained
    gramchecks, volumecases=0,0
    for s,t in product((1,2,3,7),repeat=2):
        weights=tuple(Q(1+((s+3*j)%7),1+((t+j)%5)) for j in range(dim))
        G=inv.T*diag(*weights)*inv
        TG=diag(*(G for _ in range(6)))
        U=G.extract(E_idx,E_idx)-G.extract(E_idx,range(lo))*G[:lo,:lo].inv()*G.extract(range(lo),E_idx)
        dgrades=[determinant0(U[:i+1,:i+1])/determinant0(U[:i,:i]) for i in range(q)]
        cov0=None
        for k,((A,J),L) in enumerate(zip(raw,lifts)):
            arm=D[:k]+E[k:]
            M=Matrix.hstack(*arm).extract(E_idx,range(q))*diag(*(3 if j<k else 1 for j in range(q)))
            assert hnf(M)==diag(*(3 if j<k else 1 for j in range(q)))
            ds=tuple(deg(x,G) for x in arm)
            assert prod(ds)/(M.det()**2*U.det())==prod(x/y for x,y in zip(ds,dgrades))/3**(2*k)
            a=determinant0(gram(L[:,:3*k],TG))
            c=determinant0(gram(L[:,3*k:],TG))
            assert gram(L,TG).det()<=a*c
            # Full strict inverse physical residue after exact coefficient index.
            src=gram(J,TG).det()
            target=G.det()**3
            f=ts[k]-t1
            assert abs(A.det())==3**f
            cross=deg(eye(dim)[:,:ts[k]],G)*deg(eye(dim)[:,ts[k]:],G)
            if cov0 is None:
                cov0=cross
            assert cross<=cov0
            fixed=(deg(eye(dim)[:,:t1],G)*deg(Matrix.hstack(*(r[i] for i in range(t1,dim))),G)
                   *deg(eye(dim)[:,:t2],G)*deg(Matrix.hstack(*(r[i] for i in range(t2,dim))),G))
            assert src/target==fixed*cross/(G.det()**3)
            volumecases+=1
        gramchecks+=1
    print(volumecases,"exact triangular grade, full endpoint Hadamard, and strict volume checks")
    print(gramchecks,"rational metrics on the same finite marked model; no numeric Gaussian claim")

if __name__=="__main__":
    main()
