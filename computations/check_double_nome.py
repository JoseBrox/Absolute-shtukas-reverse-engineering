#!/usr/bin/env python3
"""Exact formal-product and valuation checks for the two-nome gamma quotient.
Tests sample finite identities; they do not prove analytic continuation.
"""
from fractions import Fraction as Q
from math import gcd

N=36

def mul(a,b,p):
    z=[0]*N
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b[:N-i]):
                if y: z[i+j]=(z[i+j]+x*y)%p
    return z

def inv(a,p):
    assert a[0]%p
    z=[pow(a[0],-1,p)]+[0]*(N-1)
    for i in range(1,N):
        z[i]=(-sum(a[j]*z[i-j] for j in range(1,i+1))*z[0])%p
    return z

def unit(a): return [a]+[0]*(N-1)

def factor(a,d):
    z=unit(1)
    for i,x in enumerate(a[:N-d]): z[d+i]-=x
    return z

def prod_shifted(P,Q0,d,e,X,p):
    # normalized gamma (1-X)*Gamma(q,r,X), q=P*t^d, r=Q0*t^e.
    Xi=inv(X,p); out=unit(1)
    for i in range(N//d+1):
        for j in range(N//e+1):
            v=i*d+j*e
            if v+d+e<N:
                c=pow(P,i+1,p)*pow(Q0,j+1,p)%p
                out=mul(out,factor([c*x%p for x in Xi],v+d+e),p)
            if 0<v<N:
                c=pow(P,i,p)*pow(Q0,j,p)%p
                out=mul(out,inv(factor([c*x%p for x in X],v),p),p)
    return out

def ppow(X,k,p):
    a=unit(1)
    for _ in range(k): a=mul(a,X,p)
    return a

def K(P,Q0,d,e,X,Y,p):
    return mul(mul(prod_shifted(P,Q0,d,e,X,p),prod_shifted(P,Q0,d,e,Y,p),p),
               inv(prod_shifted(P,Q0,d,e,mul(X,Y,p),p),p),p)

def check_distribution():
    n=0
    for l,p in ((2,7),(3,7),(3,13),(5,11),(7,29)):
        roots=[i for i in range(1,p) if pow(i,l,p)==1]
        assert len(roots)==l
        for m in (1,2,3):
            d,e=3,3*m+1; P=2; Q0=pow(P,m,p)
            X=unit(1); X[1]=-3%p; Y=unit(1); Y[1]=-2%p
            A=unit(1)
            for z in roots:
                for w in roots:
                    A=mul(A,K(P,Q0,d,e,[z*x%p for x in X],[w*y%p for y in Y],p),p)
            B=K(pow(P,l,p),pow(Q0,l,p),l*d,l*e,ppow(X,l,p),ppow(Y,l,p),p)
            assert A==ppow(B,l,p)
            n+=N
    print('two-nome distribution coefficient checks:',n)

def check_pole_candidates():
    nchecks=0
    for m in range(1,21):
        for k in range(1,9):
            outer=Q(m*k,3*m+1)
            last=Q(0)
            for a in range(1,12):
                n=m*a # hence gcd(n+1,m)=1
                radius=Q(m*n*k,(3*m+1)*n+1)
                assert 0<last+radius-last and last<radius<outer<k
                last=radius
                vq=k-3*radius; vr=m*k-(3*m+1)*radius
                assert vq>0 and vr>0 and n*vr==radius
                for d in (1,2):
                    # exact possibilities for denominator cancellation, from norms alone
                    sol=[]
                    for i in range(int(d*radius/vq)+1):
                        j=(d*radius-i*vq)/vr
                        if j>=0 and j.denominator==1: sol.append((i,int(j)))
                    assert sol==([(0,n)] if d==1 else [(0,2*n),(m,n-1)])
                    nchecks+=1
    print('outer pole valuation/cancellation tests:',nchecks)

def check_capacity():
    n=0
    for m in range(1,21):
        for k in range(1,21):
            A=Q(m*k,3*m+1)
            for L in (k+1,2*k,10*k):
                c1=1/(1/A+Q(1,L)); c2=1/(1/A+Q(2,L+k))
                assert 0<c2<c1<A
                assert 0<A-c1<=A*A/L
                assert 0<A-c2<=2*A*A/(L+k)
                assert Q(k,3)-A==Q(k,3*(3*m+1))
                n+=1
    print('exact capacity exponent and approximation tests:',n)

if __name__=='__main__':
    check_distribution(); check_pole_candidates(); check_capacity()
