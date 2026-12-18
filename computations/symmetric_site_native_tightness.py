#!/usr/bin/env python3
"""Exhaustive no-carry grade checks and actual six-edge sharp controls."""
from itertools import product
from sympy import Matrix,zeros
from cyclotomic_bit_atlas import smith
from six_edge_primitive_price import kernel_image
from all_edge_native_prime_escape import block_inputs, pairs, equivariance

def track(N,a,b):
    return [tuple(j>=N-((4-k)*a+k*b) for k in range(5)) for j in range(N)]

def enumeration():
    count=0
    for N,m in product(range(1,17),range(1,10)):
        amax=(N-1)//4
        for a,b in product(range(amax+1),repeat=2):
            orig=track(N,a,b)
            for e,f in product(range((m-1)//4+1),repeat=2):
                ap,bp=m*a+e,m*b+f
                assert 4*max(ap,bp)<N*m
                fine=track(m*N,ap,bp)
                assert orig==fine[::m]
                if a!=b:
                    assert (a-b)*(ap-bp)>0
                    assert 4*abs(ap-bp)>=3*m*abs(a-b)
                count+=1
    return count

def sharp():
    H,A,P=block_inputs()
    T=zeros(P.rows, P.cols)
    for i in range(len(pairs)):
        for row in (11,12,13,14): # four words of Hamming weight three
            T[16*i+row,:]=P[16*i+15,:]
    equivariance(H,A,T)
    base=smith(kernel_image(T,A));assert len(base)==5
    assert all(x in (1,2,3,6) for x in base)
    count=0
    for p,N,m in product((5,7,47),range(5,9),range(1,22,4)):
        old=track(N,1,0);new=track(m*N,m,(m-1)//4)
        assert old==new[::m]
        old_counts=[int(s[3])-int(s[4]) for s in old]
        new_counts=[int(s[3])-int(s[4]) for s in new]
        assert sum(old_counts)==1
        assert sum(new_counts)==(3*m+1)//4
        for c in set(old_counts+new_counts):
            d=smith(kernel_image(p**c*T,A))
            assert d==[p**c*x for x in base]
            assert sum(x%p==0 for x in d)==5*c
        count+=1
    return count

if __name__=='__main__':
    print(enumeration(),'exact no-carry inherited grade/interval checks')
    print(sharp(),'actual six-edge primitive sharp chart checks')
