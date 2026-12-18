#!/usr/bin/env python3
"""Actual wrapped pair products and all-edge top-bottom primitive output."""
from itertools import product
from sympy import zeros
from cyclotomic_bit_atlas import smith
from six_edge_primitive_price import kernel_image
from all_edge_native_prime_escape import block_inputs, pairs, equivariance

def residues(N0,M):
    N=N0*M
    a,c=(N+1)//4,(N+M)//2
    r=[c-j*a for j in range(3)]
    R=[M]+[N+M-k*a for k in range(1,5)]
    assert all(0<=x<N for x in r+R)
    assert R[0]-R[4]==1
    for b in product((0,1),repeat=4):
        k=sum(b)
        for i,j,l,h in ((0,1,2,3),(0,2,1,3),(0,3,1,2)):
            s=r[b[i]+b[j]]+r[b[l]+b[h]]
            assert s%N==R[k]
            assert s//N==int(k==0)
    return r,R

def checks():
    n=0
    for N0,M,m in product(range(7,32,4),range(1,20,4),range(1,24,4)):
        r,R=residues(N0,M);s,S=residues(N0,M*m)
        assert s==[m*x+j*(m-1)//4 for j,x in enumerate(r)]
        assert S==[m*x+k*(m-1)//4 for k,x in enumerate(R)]
        assert all(m*x<=y<m*(x+1) for x,y in zip(r+R,s+S))
        n+=1
    return n

def primitive():
    H,A,P=block_inputs()
    T=zeros(P.rows, P.cols)
    for i in range(len(pairs)):
        T[16*i,:]=P[16*i+15,:]
    equivariance(H,A,T)
    base=smith(kernel_image(T,A));assert len(base)==5
    for p in (5,7,47):
        assert all(x%p for x in base)
        assert smith(kernel_image(p*T,A))==[p*x for x in base]

if __name__=='__main__':
    print(checks(),'exact wrapped native chart pairs and all three frame carries')
    primitive()
    print('24 site symmetries; actual all-edge rank-five primitive transfer at p=5,7,47')
