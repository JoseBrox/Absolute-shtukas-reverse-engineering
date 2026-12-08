#!/usr/bin/env python3
"""Exact checks for A11: finite-field reflection, periodic q-coefficients and
wild divided-operator polynomial identities. Not a verification of GP."""
from fractions import Fraction as Q
from math import isqrt
import sympy as S


def prime(p):
    return p >= 2 and all(p%d for d in range(2,isqrt(p)+1))


def reflection():
    count=0
    for n,p in ((5,101),(7,197),(11,661),(25,2551),(49,10193)):
        assert prime(p) and (p-1)%n==0
        l=next(d for d in range(2,n+1) if n%d==0)
        z=next(w for w in range(2,p) if pow(w,n,p)==1 and pow(w,n//l,p)!=1)
        zs=[pow(z,i,p) for i in range(n)]
        def fs(x): return [(1-v*x)%p for v in zs]
        def D(x):
            v=1
            for i,f in enumerate(fs(x)): v=v*pow(f,i,p)%p
            return v
        d0=D(1)
        assert d0*d0%p==pow((-1)**((n-1)//2)*n,n,p)
        C=d0*pow((-1)**((n-1)//2)*n,-((n-1)//2),p)%p
        assert pow(C,n,p)==d0
        def H(x,y):
            a=1; v=1
            for f in fs(x)[:-1]:
                a=a*f*pow(y,-1,p)%p; v=(v+a)%p
            return (1-y)*v%p
        powers={}
        for y in range(1,p): powers.setdefault(pow(y,n,p),[]).append(y)
        for x in range(1,p):
            u=pow(x,n,p); v=(1-u)%p
            if not v: continue
            for y in powers.get(v,[])[:2]:
                Hxy=H(x,y); Hyx=H(y,x)
                assert Hxy and Hyx
                assert D(x)*D(y)*pow(Hxy,n,p)%p==d0*pow(u,n,p)%p
                assert Hyx*u%p==Hxy*v%p
                assert H(z*x%p,y)*(1-x)%p==Hxy*y%p
                assert H(x,z*y%p)*(1-y)%p==Hxy*x%p
                J=pow(-1,(n-1)//2,p)*pow(x,-((n-1)//2),p)%p
                for f in fs(x)[1:]: J=J*f%p
                assert D(x)*D(pow(x,-1,p))%p==pow(J,n,p)
                count+=1
    print('finite-field reflection/inversion cases:',count)


def qints(n,m):
    # Coefficients in Z[q]/(q^n-1): [m] and ([m]-m)/(q-1).
    a=[0]*n; b=[0]*n
    for j in range(m):
        a[j%n]+=1
    for j in range(m-1): b[j%n]+=m-1-j
    return a,b


def periodicity():
    count=0
    for p,r in ((3,1),(3,2),(5,1),(5,2),(7,1)):
        n=p**r
        for s in (1,2,3):
            L=n*p**s
            for m in range(1,3*n+1):
                if m%p==0: continue
                a,b=qints(n,m); A,B=qints(n,m+L)
                assert all((u-v)%p**s==0 for u,v in zip(a,A))
                assert all((u-v)%p**s==0 for u,v in zip(b,B))
                # polynomial identity ([m]-m)=(q-1)B_m modulo q^n-1
                assert all(a[j]-int(j==0)*m==b[(j-1)%n]-b[j] for j in range(n))
                count+=1
    print('periodic q-integer and divided coefficient cases:',count)


def bezout_and_ghosts():
    q=S.symbols('q'); bez=rank=0
    for p,r in ((3,1),(3,2),(3,3),(5,1),(5,2),(7,1),(7,2)):
        n=p**r; phi=S.Poly(S.cyclotomic_poly(p,q),q)
        f=S.div(S.Poly(q**n-1,q),phi)[0]
        B=S.Poly(sum(j*q**j for j in range(p)),q)
        C,R=S.div(S.Poly(n,q)-f*B,phi)
        assert R.is_zero and all(c.q==1 for c in C.all_coeffs()); bez+=1
        # All stages, exact ghost determinant and kernel fraction.
        for k in range(0,10):
            ker=0; cost=Q(0)
            for i in range(k+1):
                dim=1 if i==0 else p**i-p**(i-1)
                s=max(0,r-k+i)
                if s==1: ker+=dim
                elif s==0: cost+=dim
                else: cost+=Q(dim,p**(s-1))
            if k<r-1:
                K=Q(0); V=Q(p+k*(p-1),n)
            elif k==r-1:
                K=Q(p,n); V=Q((r-1)*(p-1),n)
            else:
                K=Q(p-1,n); V=Q(1+(r-1)*(p-1),n)
            assert Q(ker,p**k)==K and cost/p**k==V
            rank+=1
    print('integral Bezout identities:',bez,'graded ghost rank/index cases:',rank)


if __name__=='__main__':
    reflection();periodicity();bezout_and_ghosts()
