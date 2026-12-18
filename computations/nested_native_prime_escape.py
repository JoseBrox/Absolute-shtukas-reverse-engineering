#!/usr/bin/env python3
"""Exact native marked restriction and an example schedule with rational log bounds."""
from fractions import Fraction as F
from itertools import product
from sympy import Matrix, primerange
from cyclotomic_bit_atlas import smith
from six_edge_primitive_price import kernel_image

def test_chart(p,N,u):
    ds,dt=(u+1)%N,u
    vals=[]
    for j in range(N):
        a,b=(j-ds)%N,(j-dt)%N
        k=(a+1-b)//N
        assert smith(kernel_image(Matrix([[p**k,p**k]]),Matrix([[1,0]])))==[p**k]
        # Valuations of the two dehomogenized coordinate lattices.
        s=-int(j>=u+1);t=-int(j>=u)
        assert k==s-t
        vals.append((s,t,k))
    assert sum(k for s,t,k in vals)==1
    return vals

def log_interval(k,B=120):
    # log k = 2 atanh((k-1)/(k+1)), with a geometric remainder upper bound.
    t=F(k-1,k+1)
    lo=2*sum(t**(2*i+1)/(2*i+1) for i in range(B))
    hi=lo+2*t**(2*B+1)/((2*B+1)*(1-t*t))
    return lo,hi

def schedule():
    primes=list(primerange(2,30))
    Ns=[]
    for n,p in enumerate(primes,1):
        for j,q in enumerate(primes[:n-1]):
            hi=log_interval(q)[1]
            m=max(1,(hi*n*2**n)//Ns[j]+1)
            Ns[j]*=m
        lo,hi=log_interval(p)
        assert lo//1==hi//1
        Ns.append(max(2,hi//1+1))
        assert sum(log_interval(q)[1]/N for q,N in zip(primes[:n-1],Ns))<=F(1,2**n)
        assert hi/Ns[-1]<=1
    return len(primes)

if __name__=='__main__':
    count=0
    for p,N,m in product((2,3,7),range(2,9),range(1,5)):
        for u in range(1,N):
            old=test_chart(p,N,u);new=test_chart(p,m*N,m*u)
            assert old==new[::m]
            count+=1
    print(count,'exact genuinely marked old/fine restrictions; unique charged grade everywhere')
    print(schedule(),'explicit certified finite stages')
