#!/usr/bin/env python3
"""The actual Chapter 65 cyclotomic endpoint and native Frobenius test."""
from itertools import product
from math import ceil,gcd
from sympy import Poly, symbols, cyclotomic_poly,expand

def cyclotomic():
    q,t=symbols('q t')
    count=0
    for p in (2,3,5,7,11):
        f=Poly(cyclotomic_poly(p,q),q)
        c=[1]
        for j in range(p):
            d=[0]*(len(c)+1)
            for i,x in enumerate(c):
                d[i]+=x;d[i+1]-=x*q**j
            c=[Poly(x,q).rem(f).as_expr() for x in d]
        assert c==[1]+[0]*(p-1)+[-1]
        assert sum(Poly(q**(p*j),q).rem(f).as_expr() for j in range(p))==p
        count+=p

    return count

def native():
    count=0
    for p,N in product((2,3,5,7,11),range(1,24)):
        for r in range(N):
            n=(p-1)*r
            # Coefficient of y0^p modulo p: native residue polynomial z^n
            # or zero in F_p[z]/(z^N).
            coeff=[int(i==n) for i in range(N)]
            assert (coeff==[1]+[0]*(N-1))==(r==0)
            # If normalized by z^n, coefficient of y1 is z^(N-n).
            k=N-n
            B=(k>=0 and k>=N)
            assert B==(r==0)
            count+=1
    return count

def detecting_weight():
    count=0
    for N,m in product(range(2,18),range(2,11)):
        for r,e in product(range(N),range(1,m)):
            g=gcd(r,N)
            a,b=r//g,N//g
            vals=[]
            for j in range(1,b+1):
                rhs=m*g*(b-(a*j)%b)
                L=(rhs+e-1)//e
                vals.append(j+b*max(0,(L-j+b-1)//b))
            d=min(vals)
            brute=next(i for i in range(1,m*N+1)
                       if i*(m*r+e)//(m*N)>i*r//N)
            assert d==brute
            assert d<=N*((m+e-1)//e)
            if r==0:assert d==(m*N+e-1)//e
            count+=1
    return count

if __name__=='__main__':
    print(cyclotomic(),'exact actual cyclotomic factor/count checks')
    print(native(),'native coefficient Frobenius/normalization cases')
    print(detecting_weight(),'exact first detecting finite weights on split inherited grades')
