#!/usr/bin/env python3
"""Finite exact tests of gamma cone subdivision and radius-profile identities."""
from fractions import Fraction as Q
from itertools import product
from random import Random

N=24

def mul(a,b,p):
    z=[0]*N
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b[:N-i]):
                if y: z[i+j]=(z[i+j]+x*y)%p
    return z

def unit(a): return [a]+[0]*(N-1)

def inv(a,p):
    z=unit(pow(a[0],-1,p))
    for i in range(1,N):
        z[i]=-sum(a[j]*z[i-j] for j in range(1,i+1))*z[0]%p
    return z

def factor(a,d,C,p):
    assert d>0
    z=unit(1)
    for i,x in enumerate(a[:N-d]): z[d+i]=-C*x%p
    return z

def gamma(A,B,d,e,X,C,shift,p):
    # normalized G(q,r,C*t^shift*X), X(0)=1
    Xi=inv(X,p); out=unit(1)
    for i in range((N+shift)//d+1):
        for j in range((N+shift)//e+1):
            v=i*d+j*e
            a=v+d+e-shift
            b=v+shift
            if a<N:
                c=pow(A,i+1,p)*pow(B,j+1,p)*pow(C,-1,p)%p
                out=mul(out,factor(Xi,a,c,p),p)
            if i+j and b<N:
                c=pow(A,i,p)*pow(B,j,p)*C%p
                out=mul(out,inv(factor(X,b,c,p),p),p)
    return out

def check_subdivision():
    count=0
    for p,d,e,(a,b) in product((5,7,11),(1,2,3),(2,3,4),((1,2),(2,3))):
        X=unit(1); X[1]=-2%p; X[2]=3%p
        G=gamma(a,b,d,e,X,1,0,p)
        H=gamma(a,a*b,d,d+e,X,1,0,p)
        J=gamma(b,a*b,e,d+e,X,b,e,p)
        assert mul(G,factor(X,e,b,p),p)==mul(H,J,p)
        count+=N
    print('exact gamma subdivision coefficients:',count)

def check_profiles():
    rng=Random(10010); count=0
    for _ in range(1000):
        a=[Q(rng.randrange(-40,41),rng.randrange(1,10)) for j in range(10)]
        b=[Q(rng.randrange(-40,41),rng.randrange(1,10)) for j in range(10)]
        # Treat entries as arbitrary signed logarithmic radii, all with equal weights.
        assert 2*sum(max(x,y) for x,y in zip(a,b))==sum(a)+sum(b)+sum(abs(x-y) for x,y in zip(a,b))
        if sum(max(x,y) for x,y in zip(a,b))<=0:
            assert sum(abs(x-y) for x,y in zip(a,b))<=-sum(a)-sum(b)
        count+=1
    # Ideal boundary profiles, independent prime exponents in abstract units.
    triples=0
    from math import gcd
    for a,b in product(range(1,31),repeat=2):
        if gcd(a,b)!=1: continue
        c=a+b
        # At each finite prime, the maximum ideal radius log corresponds to
        # the product of the three pairwise coprime coefficients.
        assert gcd(a,c)==gcd(b,c)==1
        assert a*b*c//min(a,b,c)==c*max(a,b)
        assert 2*c*max(a,b)>=c*c
        triples+=1
    print('selection-profile identities:',count,'primitive boundary profile cases:',triples)

if __name__=='__main__':
    check_subdivision();check_profiles()
