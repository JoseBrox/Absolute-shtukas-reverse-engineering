#!/usr/bin/env python3
"""Actual anchored matrices, directed cone vertices, and vacancy escape."""
from itertools import product,combinations
from fractions import Fraction
from sympy import zeros,Matrix
from cyclotomic_bit_atlas import smith
from six_edge_primitive_price import kernel_image
from all_edge_native_prime_escape import block_inputs,pairs
from native_relative_price_refinement import power_matrix

def bounded(d,k):
    if d==0:yield ();return
    for v in range(-k,k+1):
        for t in bounded(d-1,k-abs(v)):
            yield (v,)+t

def lp():
    count=0
    M=12
    diffs=list(product((-1,0,1),repeat=4))
    for mark in product((False,True),repeat=3):
        cut=[0]+[i+1 for i,v in enumerate(mark) if v]+[4]
        B=list(zip(cut,cut[1:]))
        X=[u for u in bounded(4,M) if all(u[i]<=u[i+1] for i in range(3) if not mark[i])]
        for d in diffs:
            vals=[Fraction(0)]
            for a,b in B:
                vals += [-Fraction(sum(d[a:j]),j-a) for j in range(a+1,b+1)]
                vals += [Fraction(sum(d[j:b]),b-j) for j in range(a,b)]
            best=max(sum(x*y for x,y in zip(u,d)) for u in X)
            assert best==M*max(vals)
            count+=len(X)
    return count

def P(i,j):
    X=zeros(8,8)
    for w in range(8):
        if (w>>i)&1:
            X[w,w]=1
            if not ((w>>j)&1):
                X[w^(1<<i)^(1<<j),w]=1
    return X

def commutators():
    a,b,c=P(0,1),P(0,2),P(1,2)
    I=c*a-a*c;J=a*b-b*a
    assert b*c==c*b
    for U,sgn in ((I,1),(J,-1)):
        T=zeros(8,8)
        T[2,1]=1;T[4,1]=sgn;T[6,3]=-1;T[6,5]=1
        assert T==U
        for p,N,ts in product((2,5,47),(5,7),((0,0,1),(0,1,1),(0,1,2),(1,1,1))):
            R=[sum(ts[i] for i in range(3) if (w>>i)&1) for w in range(8)]
            Z=zeros(8*N,8*N)
            for i,j in product(range(8),repeat=2):
                if U[i,j]:
                    Z[i*N:(i+1)*N,j*N:(j+1)*N]=U[i,j]*power_matrix(p,N,R[i]-R[j])
            delta=ts[1]-ts[0]
            assert smith(Z)==[1]*(2*(N-delta))+[p]*(2*delta)

def vacancy():
    H,_,_=block_inputs()
    W=sorted(range(16),key=lambda x:(x.bit_count(),x))
    source=W.index(7);target=W.index(15)
    for p,state in product((5,7,47),range(3)):
        flags=[int(state==2 or (state==1 and (w>>3)&1)) for w in W]
        G=[]
        for F in H:
            E=F.copy()
            for j in range(F.cols):
                supp=[i for i in range(F.rows) if F[i,j]]
                low=min(flags[i] for i in supp)
                for i in supp:E[i,j]*=p**(flags[i]-low)
            G.append(E)
        A=Matrix.hstack(*G)
        P=zeros(16*len(pairs),48)
        for k,(i,j) in enumerate(pairs):
            val=int(state==1)
            # Positions are measured in the actual grade lattice basis.
            P[16*k+target,8*i:8*(i+1)]=p**val*G[i][source,:]
            P[16*k+target,8*j:8*(j+1)]=-p**val*G[j][source,:]
        d=smith(kernel_image(P,A))
        assert len(d)==5
        assert sum(v%p==0 for v in d)==5*int(state==1)

if __name__=='__main__':
    print(lp(),'exact directed tied-block support optimizations')
    commutators()
    print('48 actual local commutator Smith forms')
    vacancy()
    print('9 actual marked vacancy kernel-output grade calculations at 5,7,47')
