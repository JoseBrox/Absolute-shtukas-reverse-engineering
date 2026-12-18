#!/usr/bin/env python3
"""Actual symmetric six-edge HNF, root price and oriented equivalence checks."""
from itertools import combinations, permutations
from sympy import Matrix,diag,zeros
from cyclotomic_bit_atlas import smith
from four_edge_parity_torsion import parity_upper
from six_edge_primitive_price import kernel_image,cat

edges=list(combinations(range(4),2)); pairs=list(combinations(range(6),2))
words=list(range(16)); by_weight=[sum(x.bit_count()==k for x in words) for k in range(5)]

def block_inputs():
    cuts=[diag(*(cat(parity_upper(*e,k),by_weight[k]) for k in range(5))) for e in edges]
    assert all(H.shape==(16,8) for H in cuts)
    A=Matrix.hstack(*cuts)
    blocks=[]
    for i,j in pairs:
        blocks.append(Matrix.hstack(*(cuts[k] if k==i else -cuts[k] if k==j else zeros(16,8) for k in range(6))))
    return cuts,A,Matrix.vstack(*blocks)

def permutation(v):
    ww=[sum(1<<v[i] for i in range(4) if (x>>i)&1) for x in words]
    W=sorted(words,key=lambda x:(x.bit_count(),x))
    widx={w:i for i,w in enumerate(W)}
    B=zeros(16,16)
    for x in words:B[widx[ww[x]],widx[x]]=1
    edge=[edges.index(tuple(sorted((v[i],v[j])))) for i,j in edges]
    return B,edge

def equivariance(H,A,P):
    for sigma in permutations(range(4)):
        B,epi=permutation(sigma)
        Sd=zeros(48,48)
        for i,k in enumerate(epi):
            cols=[tuple(H[k][:,j]) for j in range(8)]
            for j in range(8):
                idx=cols.index(tuple(B*H[i][:,j]))
                Sd[8*k+idx,8*i+j]=1
        assert A*Sd==B*A
        S=zeros(16*len(pairs),16*len(pairs))
        for idx,(i,j) in enumerate(pairs):
            k,l=epi[i],epi[j]
            jdx=pairs.index(tuple(sorted((k,l))))
            S[16*jdx:16*(jdx+1),16*idx:16*(idx+1)]=(1 if k<l else -1)*B
        assert P*Sd==S*P

if __name__=='__main__':
    H,A,P=block_inputs(); equivariance(H,A,P)
    assert smith(A)==[1]*14+[2]
    base=smith(kernel_image(P,A));assert len(base)==33
    assert all(x in (1,2,3,6) for x in base)
    for p in (5,7,47):
        assert smith(kernel_image(p*P,A))==[p*x for x in base]
        assert sum(x%p==0 for x in base)==0
    print('24 actual site and oriented output symmetries; relation rank 33 and exact p-unit transfer at 5,7,47')
