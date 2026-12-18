#!/usr/bin/env python3
"""Exact partial-site symmetry, carry-free residues, and rank-five primitives."""
from itertools import product, permutations, combinations
from sympy import eye, zeros
from cyclotomic_bit_atlas import smith
from six_edge_primitive_price import kernel_image
from all_edge_native_prime_escape import block_inputs, pairs, permutation
from four_edge_parity_torsion import parity_upper
from six_edge_primitive_price import cat

W=sorted(range(16),key=lambda x:(x.bit_count(),x))

def grading(N,res,w):
    return sum(a[(w>>i)&1] for i,a in enumerate(res))

def checks(A,res,N,m):
    r2=[tuple(m*v+((m-1)//len(A) if i in A and b==1 else 0)
              for b,v in enumerate(z)) for i,z in enumerate(res)]
    for w in W:
        for I in [tuple(range(4))]+list(combinations(range(4),2))+[(i,) for i in range(4)]:
            v=sum(res[i][(w>>i)&1] for i in I)
            v2=sum(r2[i][(w>>i)&1] for i in I)
            assert v<N and v2<m*N
            assert m*v<=v2<m*(v+1)
        for E in combinations(range(4),2):
            B=tuple(i for i in range(4) if i not in E)
            assert grading(m*N,r2,w)==sum(r2[i][(w>>i)&1] for i in E)+sum(r2[i][(w>>i)&1] for i in B)
    return r2

def cut_grades(N,res,p):
    # On a parity pair, each disjoint move generator expands only when both
    # its actual word entries expand. Check coefficients in the q-scaled basis.
    for e in combinations(range(4),2):
        H=block_inputs()[0][list(combinations(range(4),2)).index(e)]
        for j in range(N):
            expanded=[j>=N-grading(N,res,w) for w in W]
            for k in range(H.cols):
                supp=[i for i in range(H.rows) if H[i,k]]
                t=all(expanded[i] for i in supp)
                d=[p**(int(expanded[i])-int(t))*int(H[i,k]) for i in supp]
                assert 1 in d

def check_output(A,B,targets):
    H,C,P=block_inputs()
    T=zeros(P.rows, P.cols)
    for i in range(len(pairs)):
        for t in targets:
            T[16*i+W.index(t),:]=P[16*i+15,:]
    G=[s for s in permutations(range(4)) if {s[i] for i in A}==set(A) and {s[i] for i in B}==set(B)]
    for s in G:
        U,ep=permutation(s)
        assert all(U[W.index(t),:].dot(U[W.index(t),:])==1 for t in targets)
        D=zeros(48,48)
        for i,k in enumerate(ep):
            cols=[tuple(H[k][:,j]) for j in range(8)]
            for j in range(8):
                ix=cols.index(tuple(U*H[i][:,j]))
                D[8*k+ix,8*i+j]=1
        L=zeros(P.rows,P.rows)
        for i,(k,l) in enumerate(pairs):
            k,l=ep[k],ep[l]
            j=pairs.index(tuple(sorted((k,l))))
            L[16*j:16*(j+1),16*i:16*(i+1)]=(1 if k<l else -1)*U
        assert C*D==U*C
        assert T*D==L*T
    M=smith(kernel_image(T,C));assert len(M)==5
    for p in (5,7,47):
        assert all(x%p for x in M)
        assert smith(kernel_image(p*T,C))==[p*x for x in M]
    return len(G)

if __name__=='__main__':
    count=0
    for A,B in (((0,1),(2,3)),((0,),(1,2,3))):
        s=len(A); rest=tuple(i for i in range(4) if i not in A+B)
        r=[(1,0) if i in A else (0,s-1) if i in B else (0,0) for i in range(4)]
        T=[15^sum(1<<i for i in A+(b,)) for b in B]
        assert all(grading(5,r,t)-grading(5,r,15)==1 for t in T)
        print('actual group order',check_output(A,B,T),'and five primitive factors at 5,7,47')
        for N,m,k in product(range(5,9),range(1,10,s),range(1,6,s)):
            r2=checks(A,r,N,m);r3=checks(A,r2,m*N,k)
            for rr,n in ((r,N),(r2,N*m),(r3,N*m*k)):
                assert all(grading(n,rr,t)-grading(n,rr,15)==1 for t in T)
            cut_grades(N,r,5)
            count+=1
    print(count,'exact pair/word grade and two successive inherited tensor checks')
