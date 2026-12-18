#!/usr/bin/env python3
"""Exact Chapter 65/CP-S17 coefficients and CP109-W native finite lift bounds."""
from itertools import product
from math import factorial,prod
from sympy import symbols,expand,Poly
from relative_primitive_filtration import valuation

def parts_counts(d,j=1):
    if d==0:yield ();return
    for k in range(d//j+1):
        z=d-k*j
        if z==0:yield (k,)
        elif z>=j+1:
            for t in parts_counts(z,j+1):yield (k,)+t

def choose(b,l):
    return prod(b-j for j in range(l))//factorial(l)

def big():
    count=0
    for p,b,N in product((2,3,5),(-6,-5,-3,-2,1,2,3,4,5,6,8,9),range(2,6)):
        a=valuation(abs(b),p)
        for D,r,s in product(range(1,10),range(N),range(N)):
            found=True
            for d in range(1,D+1):
                for mon in parts_counts(d):
                    l=sum(mon)
                    c=choose(b,l)*factorial(l)//prod(factorial(j) for j in mon)
                    if c and N*valuation(abs(c),p)+l*s<r:found=False
            assert found==(p**a>D or p**a*s>=r)
            count+=1
    return count

def digits(p,b,n):
    X=symbols(f'x:{n}')
    Y=[]
    for j in range(n):
        W=sum(p**i*X[i]**(p**(j-i)) for i in range(j+1))
        y=expand((b*W-sum(p**i*Y[i]**(p**(j-i)) for i in range(j)))/p**j)
        assert all(c.q==1 for c in Poly(y,*X).coeffs())
        Y.append(y)
    return X,Y

def typical():
    count=0
    for p,b,n in ((2,2,4),(2,-2,4),(2,4,4),(2,8,4),(2,3,4),(3,3,3),(3,-3,3),(3,9,3),(3,2,3),(5,5,2)):
        X,Y=digits(p,b,n);a=valuation(abs(b),p)
        for N,D in product(range(2,7),range(1,p**(n-1)+3)):
            for r,s in product(range(N),repeat=2):
                tests=[N*valuation(abs(int(c)),p)+sum(k)*s>=r
                       for j,y in enumerate(Y) if p**j<=D
                       for k,c in Poly(y,*X).terms() if c]
                assert all(tests)==(a>=n or p**a>D or p**a*s>=r)
                count+=1
    return count

def cp109():
    count=0
    for p,N in product((2,3,7),range(2,13)):
        for a,b,r in product(range(N),repeat=3):
            ins=(a,b,2*a,a+b,2*b);outs=(r,2*r)
            M=((2,1,0,0,0),(1,0,4,2,1))
            good=all(N*valuation(x,p)+outs[i]-ins[j]>=0 for i,row in enumerate(M) for j,x in enumerate(row) if x)
            assert good==(b<=r and a<=(2*r if p==2 else r))
            count+=1
    return count

def inherited_zero():
    count=0
    for D,M in product(range(2,12),range(1,20)):
        N0=D+2;N=M*N0
        r0,r1=M-1,M
        assert D*max(r0,r1)<N
        for j,k in product(range(D+1),repeat=2):
            if j+k<=D:
                assert 0<=j*r0+k*r1<N
                count+=1
    return count

if __name__=='__main__':
    print(big(),'actual big Witt coefficient cases')
    print(typical(),'actual typical digit coefficient cases')
    print(cp109(),'exact CP109-W weight-two root LP cases')
    print(inherited_zero(),'literal invariant finite-monomial carry checks')
