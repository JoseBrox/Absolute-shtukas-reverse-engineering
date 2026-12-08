#!/usr/bin/env python3
"""Exact formal and residue tests for B5: mirror quotient and Frobenius normalization."""
from fractions import Fraction as Q
from math import comb


def mul(a,b,N):
    z=[Q(0)]*N
    for i,x in enumerate(a[:N]):
        for j,y in enumerate(b[:N-i]):
            z[i+j]+=x*y
    return z


def add(a,b,N):
    return [(a[i] if i<len(a) else Q(0))+(b[i] if i<len(b) else Q(0)) for i in range(N)]


def scale(a,c):
    return [c*x for x in a]


def inv(a,N):
    assert a[0]
    z=[1/a[0]]+[Q(0)]*(N-1)
    for i in range(1,N):
        z[i]=-sum((a[j]*z[i-j] for j in range(1,min(i+1,len(a)))),Q(0))/a[0]
    return z


def compose(a,b,N):
    assert not b[0]
    z=[Q(0)]*N
    for x in reversed(a[:N]):
        z=mul(z,b,N); z[0]+=x
    return z


def subst(a,p,N):
    return [a[i//p] if i%p==0 and i//p<len(a) else Q(0) for i in range(N)]


def deriv(a):
    return [(i+1)*a[i+1] for i in range(len(a)-1)]


def vp(x,p):
    if not x:
        return float('inf')
    x=Q(x)
    def v(n):
        n=abs(n); k=0
        while n%p==0:
            n//=p; k+=1
        return k
    return v(x.numerator)-v(x.denominator)


def mod(x,p,r):
    x=Q(x); m=p**r
    assert x.denominator%p
    return x.numerator*pow(x.denominator,-1,m)%m


def log_unit_mod(n,p,r):
    z=n**(p-1)-1
    return mod(sum((Q((-1)**(j+1)*z**j,j*(p-1)) for j in range(1,2*r+1)),Q(0)),p,r)


def series(N):
    F=[Q(comb(2*n,n)**2,16**n) for n in range(N)]
    G=mul(F,F,N)
    A=inv(mul([Q(1),Q(-1)],G,N),N)
    L=[Q(0)]+[A[n]/n for n in range(1,N)]
    J=[Q(1)]
    for n in range(1,N):
        J.append(sum((A[j]*J[n-j] for j in range(1,n+1)),Q(0))/n)
    V=mul([Q(0),Q(1),Q(-1)],deriv(F),N)
    return F,L,J,V


def check_landen():
    N=30; F,L,J,V=series(N)
    f=[Q(0)]+[Q(4*(-1)**(j-1)*j) for j in range(1,N)]
    g=[Q(0),Q(0),Q(1)]+[Q(0)]*(N-3)
    Fl,Fr=compose(F,f,N),compose(F,g,N)
    Vl,Vr=compose(V,f,N),compose(V,g,N)
    assert Fl==mul([Q(1),Q(1)],Fr,N)
    H21=mul([Q(0),Q(1),Q(-1)],inv([Q(1),Q(1)],N),N)
    H22=scale(inv([Q(1),Q(1)],N),Q(2))
    # V uses derivative of a truncated series: compare below top degree.
    assert Vl[:-1]==add(mul(H21,Fr,N),mul(H22,Vr,N),N)[:-1]
    q=[Q(0)]+J[:-1]
    assert mul(compose(q,f,N),compose(q,f,N),N)==scale(compose(q,g,N),Q(16))
    print('Landen period, gauge and mirror identities: degrees <',N-1)


def check_residue_constant():
    count=0
    for p in (3,5,7,11,13,17):
        for r in (1,2,3):
            m=p**r
            psi=sum(pow(k,-1,m) for k in range(1,(m+1)//2) if k%p)%m
            # tilde psi_p(1/2) = -2/p log(2^(p-1)).
            rhs=(-2*(p-1)*log_unit_mod(2,p,r+1)//p)%m
            assert psi==rhs,(p,r,psi,rhs)
            b=(- (p-1)*log_unit_mod(16,p,r))%m
            # K_L=[[1,log4],[0,1/2]] and K_p=[[1,b],[0,p]] commute.
            assert (b+2*(p-1)*log_unit_mod(4,p,r))%m==0
            count+=1
    print('digamma residue / isogeny normalization checks:',count)


def check_matrix():
    N=22; F,L,J,V=series(N)
    count=0
    for p in (3,5,7,11):
        b=Q(-(p-1)*log_unit_mod(16,p,4))
        C=add(scale(L,p),scale(subst(L,p,N),-1),N); C[0]+=b
        assert all(vp(x,p)>=1 for x in C)
        Fp,Vp=subst(F,p,N),subst(V,p,N)
        # B(s) [[1,C],[0,p]] B(s^p)^(-1), B=[[F,0],[V,1/F]].
        u=mul(F,inv(Fp,N),N); w=mul(mul(F,C,N),Fp,N)
        C00=add(u,scale(mul(mul(F,C,N),Vp,N),-1),N)
        C01=w
        C10=add(mul(V,inv(Fp,N),N),scale(mul(add(mul(V,C,N),scale(inv(F,N),p),N),Vp,N),-1),N)
        C11=mul(add(mul(V,C,N),scale(inv(F,N),p),N),Fp,N)
        assert all(vp(x,p)>=0 for row in (C00,C01,C10,C11) for x in row)
        det=add(mul(C00,C11,N),scale(mul(C01,C10,N),-1),N)
        assert det==[Q(p)]+[Q(0)]*(N-1)
        assert (C00[0],C01[0],C10[0],C11[0])==(1,b,0,p)
        count+=N
    print('integral full Frobenius matrix determinant coefficients:',count)


def check_hasse_transform():
    count=0
    for p in (5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97):
        m=(p-1)//2
        H=[comb(m,i)**2%p for i in range(m+1)]
        # H(s/(1-s/2))*(1-s/2)^m; coefficients mod p.
        K=[0]*(m+1)
        for i,x in enumerate(H):
            for j in range(m-i+1):
                K[i+j]=(K[i+j]+x*comb(m-i,j)*pow(-pow(2,-1,p),j,p))%p
        assert H[0]==K[0]==1 and H[1]!=K[1]
        # Consequently not same set of m simple roots (homogenized at infinity).
        count+=1
    print('distinct Hasse branch polynomial tests:',count)


if __name__=='__main__':
    check_landen()
    check_residue_constant()
    check_matrix()
    check_hasse_transform()
