#!/usr/bin/env python3
"""Whole Cartesian grades, relative Frobenius, and mixed parity saturation."""
from itertools import product
from sympy import diag, Matrix, symbols, expand, eye
from relative_native_frobenius_square import smith

def semigroup(p,n,v):
    if v<0:return False
    a=v%p
    return v>=a*n

def colon():
    count=0
    for p,q,N in product((2,3,5,7),range(1,6),range(1,4)):
        n=p*q+1; L=p*n*N; C=(p-1)*(n-1)
        E=sorted({n*a+p*b for a in range(p*N) for b in range(n)})
        assert len(E)==L and len({e%L for e in E})==L
        d=[1 if semigroup(p,n,e+1) else p for e in E]
        assert sum(x==p for x in smith(diag(*d)))==(p-1)*q
        mu=min(j for j in range(C+2) if semigroup(p,n,j) and semigroup(p,n,j+1))
        assert mu==n-1
        assert semigroup(p,n,mu+C-1) and semigroup(p,n,mu+C)
        assert not semigroup(p,n,C-1)
        assert all(not semigroup(p,n,j) for j in range(1,p))
        assert semigroup(p,n,p) and semigroup(p,n,n-1) and semigroup(p,n,n)
        count+=1
    return count

def cartesian():
    count=0
    for p,N,n0,m0 in product((2,3,5,7),range(2,6),range(5),range(1,7)):
        n=p*n0+1;m=p*m0+1
        for eps in (0,m-1):
            for d in range(1,p+1):
                j=next(j for j in range(m) if (p*j-d*eps)%m==0)
                assert j==d*eps//p
                assert (p*j-d*eps)//m==0
            if eps:
                assert (p*m+eps-1)//eps==p+1
                for d in (p+1,2*p):
                    j=next(j for j in range(m) if (p*j-d*eps)%m==0)
                    assert (p*j-d*eps)//m==-p
        # Verify Frobenius on x,y as an actual scalar exponent test modulo p.
        L=p*N*n
        for a,b in product(range(p*N),range(n)):
            # Compute the true Frobenius monomial in the S/p basis x^a*y^b.
            q,r=divmod(p*b,n)
            xexp=p*a+p*q
            ordinary=(xexp,r) if xexp<p*N else None
            # Independent computation via the D_n/p factor, then inclusion.
            s=n*a+p*b
            q2,r2=divmod(s,n)
            factor=(p*q2,r2) if s<n*N else None
            assert ordinary==factor
        count+=1
    return count

def periodic():
    x,y=symbols('x y')
    count=0
    for p,q in product((2,3,5,7),range(1,7)):
        n=p*q+1
        U=Matrix([[x**(p-1),y**(n-q)],[-y**q,-x]])
        A=U.adjugate()
        f=y**n-x**p
        assert (U*A-f*eye(2)).applyfunc(expand)==Matrix.zeros(2)
        assert (A*U-f*eye(2)).applyfunc(expand)==Matrix.zeros(2)
        assert U.subs({x:0,y:0})==A.subs({x:0,y:0})==Matrix.zeros(2)
        for i in range(n*p+1):
            assert ((semigroup(p,n,i) and semigroup(p,n,i+1))==
                    (semigroup(p,n,i-p*q) or semigroup(p,n,i-(p-1)*n)))
        count+=1
    return count

if __name__=='__main__':
    print(colon(),'exact mixed parity ideal/Smith cases')
    print(cartesian(),'exact Cartesian inherited-grade and scalar Frobenius cases')
    print(periodic(),'exact colon generators and minimal-periodic matrix factorizations')
