#!/usr/bin/env python3
"""Exact polynomial checks for weighted Kummer radicands (A21).
No actual cohomology or comparison-ring computation is asserted.
"""
from fractions import Fraction as F
from math import comb
from collections import defaultdict


def vp(a,p):
    if not a:return float('inf')
    v=0
    while a%p==0:a//=p;v+=1
    return v


def rem(a,b):
    a=a[:]; n=len(b)-1
    for i in range(len(a)-1,n-1,-1):
        c=a[i]
        if c:
            for j in range(n+1):a[i-n+j]-=c*b[j]
    return a[:n]


def cyclo_shift(p,s):
    n=p**s; h=n//p; e=n-h
    return [sum(comb(a*h,j) for a in range(p) if a*h>=j) for j in range(e+1)]


def cv(coeff,p,s):
    e=p**s-p**(s-1)
    t=[sum(c*comb(i,j) for i,c in enumerate(coeff) if i>=j) for j in range(len(coeff))]
    a=rem(t,cyclo_shift(p,s))
    return min((F(vp(c,p))+F(i,e) for i,c in enumerate(a) if c),default=float('inf'))


def weighted_sums():
    cases=0
    for p,rmax in [(5,3),(7,3),(11,2),(13,2),(17,1),(19,1)]:
        for r in range(1,rmax+1):
            n=p**r
            for j in range(1,p-2):
                assert sum(i**j for i in range(n))%n==0
                cases+=1
                for s in range(1,r+1):
                    m=p**s
                    coeff=[sum(i**j for i in range(h,n,m)) for h in range(m)]
                    assert cv(coeff,p,s)==F(r)-F(j,m-m//p),(p,r,s,j)
                    cases+=1
    return cases


# Work in Q[z,x]/(Phi_p(z),x^p-p^d*u), reducing integer coefficients modulo p^5.
# For p not dividing d, the x^i*(z-1)^j basis has pairwise different
# valuation classes modulo Z; hence the weighted minimum is exact below 5.
def ring(p,d,u):
    mod=p**5; X=p**d*u%mod
    def mul(a,b):
        c=defaultdict(int)
        for (i,j),v in a.items():
            for (h,l),w in b.items():
                ii=i+h; jj=(j+l)%p
                v0=v*w*(X if ii>=p else 1); ii%=p
                c[ii,jj]=(c[ii,jj]+v0)%mod
        return {key:v for key,v in c.items() if v}
    one={(0,0):1}
    def powr(a,n):
        b=one
        while n:
            if n&1:b=mul(b,a)
            n//=2
            if n:a=mul(a,a)
        return b
    def product(j,a=1):
        out=one
        for i in range(p):
            if i**j:out=mul(out,powr({(0,0):1,(1,i):(-a)%mod},i**j))
        return out
    def val(a):
        z=[]
        for i in range(p):
            cc=[(a.get((i,j),0)-a.get((i,p-1),0))%mod for j in range(p-1)]
            for j in range(p-1):
                v=sum(cc[l]*comb(l,j) for l in range(j,p-1))%mod
                if v:z.append(F(vp(v,p))+F(i*d,p)+F(j,p-1))
        return min(z,default=float('inf'))
    def sub(a,b):return {key:(a.get(key,0)-b.get(key,0))%mod for key in a.keys()|b.keys()}
    return product,val,sub,powr,mul,one


def products():
    cases=border=0
    for p,kmax in [(5,2),(7,4),(11,4),(13,4)]:
        for j in range(1,kmax+1):
            for d in range(1,j+3):
                for u in [1,2]:
                    prod,val,sub,powr,mul,one=ring(p,d,u)
                    v=F(d,p)+F(p-1-j,p-1)
                    D=prod(j)
                    assert val(sub(D,one))==v,(p,d,j,u)
                    assert val(sub(prod(j,-1),D))==v
                    cases+=2
                    if d==j+1:
                        for a in range(1,p):
                            # D_j(a x)/D_j(x)^a is in the p-th-power depth range.
                            assert val(sub(prod(j,a),powr(D,a)))>F(p,p-1)
                            border+=1
    return cases,border


def thresholds():
    count=0
    for p in (5,7,11,13,17,19,23,29):
        for k in range(1,p-2):
            for r in range(1,5):
                n=p**r; d=(n+k*p)//(p-1)+1
                for j in range(1,k+1):
                    for a in range(r+4):
                        b=(F(r-a)+F(p**a*d,n)-F(j*p**a,n-n//p)) if a<r else F(d*p**(a-r)+r-a)
                        assert b>r+F(1,p-1)
                        count+=1
                for d0 in range(1,k+3):
                    v=F(d0,p)+F(p-1-k,p-1)
                    assert (v<F(p,p-1))==(d0<=k+1)
                    assert (v*p*(p-1)).denominator==1
                    assert int(v*p*(p-1))%p!=0
                    count+=1
    return count


if __name__=='__main__':
    s=weighted_sums(); a,b=products(); c=thresholds()
    print(dict(weighted_sums=s,radicand_valuations=a,border_scalings=b,depth_thresholds=c,total=s+a+b+c))
