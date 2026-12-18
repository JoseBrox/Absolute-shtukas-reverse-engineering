#!/usr/bin/env python3
"""Actual tensor support valuation and truncated integral Witt ghost checks."""
from fractions import Fraction
from itertools import product
from math import lcm
from native_relative_price_refinement import power_matrix
from cyclotomic_bit_atlas import smith

def ghost_tangent(p,n):
    # Evaluate at x, retaining both value and y-coefficient at y=0.
    # This runs each equation, with actual integer division, not a mod-p ghost.
    for x in (-7,-2,-1,0,1,3,5):
        S=[(x,1)]
        for j in range(1,n):
            val=x**(p**j)
            der=0
            for i,(v,d) in enumerate(S):
                e=p**(j-i)
                val-=p**i*v**e
                der-=p**i*e*v**(e-1)*d
            assert val%p**j==der%p**j==0
            S.append((val//p**j,der//p**j))
        assert S==[(x,1)]+[(0,-x**(p**j-1)) for j in range(1,n)]

def chart():
    words=list(product((0,1),repeat=4))
    count=0
    for A,B,N in product((1,2),(2,3),range(11,15)):
        # Base no-carry word weights; directions with nonnegative site increments.
        res=[(A,0),(A,0),(0,B),(0,B)]
        R=[sum(z[b] for z,b in zip(res,w)) for w in words]
        assert max(R)<N
        for direction in ((Fraction(1,2),Fraction(1,2),0,0),
                          (Fraction(1,4),Fraction(1,4),Fraction(-1,4),Fraction(-1,4)),
                          (0,0,Fraction(-1,2),Fraction(-1,2))):
            E=[sum(max(v,0) if b else max(-v,0) for v,b in zip(direction,w)) for w in words]
            d=lcm(*(Fraction(x).denominator for x in E));m=d+1
            rnew=[m*r+(m-1)*e for r,e in zip(R,E)]
            assert all(x==int(x) and 0<=x<m*N for x in rnew)
            assert all(x//m==r for x,r in zip(rnew,R))
            # All displayed two-input/one-output coefficient supports with
            # old actualness and limiting inequalities must remain actual.
            for i,j,k in product(range(16),repeat=3):
                stiff=R[k]-R[i]-R[j]
                drift=E[k]-E[i]-E[j]
                if stiff>=0 and drift>=-stiff:
                    assert rnew[k]-rnew[i]-rnew[j]>=stiff
                    count+=1
    return count

def powers():
    count=0
    for p,N,m,q in product((2,3,7),range(1,6),range(1,6),range(2,7)):
        for t in range(m):
            # Weight of h1(e)^q changes by z'^q t, and the inherited
            # homogeneous frame removes the exponent mod m only.
            a=(q*t)//m
            S=smith(power_matrix(p,N,a))
            assert all(s==1 for s in S)==(q*t<m)
            count+=1
    return count

def strict_and_ladders():
    W=list(product((0,1),repeat=4))
    one,b,c=(1,0,0,0),(1,1,1,1),(0,0,1,1)
    def mul(x,y):
        if x is None or y is None:return None
        if x==one:return y
        if y==one:return x
        if x==b and y==b:return c
    assert all(mul(mul(x,y),z)==mul(x,mul(y,z)) for x,y,z in product(W,repeat=3))
    def R(w):return 1-w[0]
    def E(w):return w[1]
    count=0
    for m in range(3,30):
        for x,y in product(W,repeat=2):
            z=mul(x,y)
            if z is None:continue
            k=R(z)-R(x)-R(y)
            drift=E(z)-E(x)-E(y)
            assert k>=0
            if (x,y)==(b,b):
                assert k==1 and m*k+(m-1)*drift==2-m<0
                assert m*(7+k)+(m-1)*drift>=0
            else:
                assert k==drift==0
            count+=1
    for m in range(2,30,2):
        for u,v in product(range(-m,m+1),repeat=2):
            if 2*(abs(u)+abs(v))>m-1:continue
            for a,b in product(range(-2,3),repeat=2):
                assert m+a*u+b*v>=2
                count+=1
    return count

if __name__=='__main__':
    print(chart(),'actual two-to-one affine support checks')
    print(powers(),'exact native pure-power carry checks')
    for p,n in product((2,3,5,7,11),range(2,5)):
        ghost_tangent(p,n)
    print('105 exact integral first-jet ghost recursions')
    print(strict_and_ladders(),'positive-slack and restricted-ladder checks')
