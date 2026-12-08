#!/usr/bin/env python3
"""Exact coefficient tests for the variable-exponent scalar obstruction."""
from fractions import Fraction as Q


def valuation(x,p):
    if not x: return float('inf')
    x=Q(x)
    def v(n):
        n=abs(n); k=0
        while n%p==0: n//=p; k+=1
        return k
    return v(x.numerator)-v(x.denominator)


def mul(a,b,N):
    c=[Q(0)]*N
    for i,x in enumerate(a[:N]):
        if x:
            for j,y in enumerate(b[:N-i]):
                if y: c[i+j]+=x*y
    return c


def exp0(L,N):
    assert L[0]==0
    E=[Q(1)]
    for i in range(1,N):
        E.append(sum((j*L[j]*E[i-j] for j in range(1,i+1)),Q(0))/i)
    return E


def log_pochhammer(A,B,d,j,N):
    # q=A*t^d, x=B*t^j, P=product_{k>=0}(1-q^k*x).
    L=[Q(0)]*N
    for k in range((N-1-j)//d+1):
        e=d*k+j; c=A**k*B
        for m in range(1,(N-1)//e+1): L[m*e]-=Q(c**m,m)
    return L


def shift(L,d,c,N):
    return [Q(0)]*d+[c*x for x in L[:N-d]]


def check():
    cases=0; coefficients=0
    for A,B,d,j in ((1,1,1,1),(2,3,2,1),(3,2,1,3),(1,-1,3,2)):
        for p in (5,7,11,13,17,19):
            if A%p==0 or B%p==0: continue
            N=p*j+d+1
            L=log_pochhammer(A,B,d,j,N)
            # Independently construct P as a finite Euler product.
            P=[Q(1)]+[Q(0)]*(N-1)
            for k in range((N-1-j)//d+1):
                e=d*k+j; c=A**k*B
                for i in range(N-1,e-1,-1): P[i]-=c*P[i-e]
            assert exp0(L,N)==P
            # exp((1-q)*log P) and its inverse normalization have first
            # nonintegral coefficient at p*j+d.
            V=mul(P,exp0(shift(L,d,-A,N),N),N)
            assert all(valuation(c,p)>=0 for c in V[:-1])
            assert valuation(V[-1],p)==-1
            cases+=1; coefficients+=N
            for ell in (2,3,5):
                if p==ell: continue
                L2=log_pochhammer(A**ell,B**ell,d*ell,j*ell,N)
                K=[a*ell-b for a,b in zip(L,L2)]
                # exp((q-1)*log U_ell/ell), U_ell=P(q,x)^ell/P(q^ell,x^ell)
                E=exp0([(-a+b)/ell for a,b in zip(K,shift(K,d,A,N))],N)
                assert all(valuation(c,p)>=0 for c in E[:-1])
                assert valuation(E[-1],p)==-1
                cases+=1;coefficients+=N
    print('exact variable-exponent cases:',cases,'coefficients checked:',coefficients)


if __name__=='__main__':
    check()
