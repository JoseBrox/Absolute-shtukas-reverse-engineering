#!/usr/bin/env python3
"""Integer branch map, gcd rank loss, and exact semigroup conductor."""
from itertools import product
from math import gcd
from sympy import zeros
from cyclotomic_bit_atlas import smith

def check():
    records=0
    for p,N,m,n in product((2,3,7),range(1,4),range(1,8),range(1,8)):
        g=gcd(m,n);mp,np=m//g,n//g
        P=m*n*N
        T=zeros(P,P)
        for a,b in product(range(m*N),range(n)):
            d,r=divmod(n*a+m*b,P)
            T[r,a*n+b]=p**d
        actual=smith(T)
        z=(mp-1)*(np-1)//2
        assert actual==[1]*(P//g-z)+[p]*z
        assert sum(mp*b//np for b in range(np))==z
        if g==1:assert sum(m*b//n for b in range(n))==z
        conductor=(mp-1)*(np-1)
        span={mp*a+np*b for a,b in product(range(conductor+np+mp+2),repeat=2)}
        assert all(x in span for x in range(conductor,conductor+max(mp,np)+1))
        if conductor:assert conductor-1 not in span
        records+=1
    return records

if __name__=='__main__':
    print(check(),'exact full Cartesian-to-single-root Smith/rank and conductor checks')
