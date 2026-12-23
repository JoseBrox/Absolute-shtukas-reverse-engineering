#!/usr/bin/env python3
"""AP27AD exact buffer design / old two-cut arithmetic / native transverse layer checks."""
from fractions import Fraction as Q
from itertools import product, permutations

def affine(q,k): # prime-field finite replay; proof allows every power of two field
    return tuple(tuple(sorted((a*i+b)%q for i in range(k))) for a in range(1,q) for b in range(q))
def mean(x): return Q(sum(x),len(x))
def lin(a,b):return tuple(x*y for x in a for y in b)
def basis_vector(i,n):return tuple(int(i==j) for j in range(n))

mom=0; thresholds=0; attained=0
for N,q,k in ((5,7,3),(6,7,4),(7,7,5)):
    F=affine(q,k)
    for i,j in permutations(range(q),2):
        got=sum(i in s and j in s for s in F)
        assert Q(got,len(F))==Q(k*(k-1),q*(q-1))
    lists=list(product((-1,1),repeat=N))
    for L in lists:
        v=mean(L); centered=tuple(x-v for x in L)+(0,)*(q-N)
        a=[sum(centered[i] for i in S) for S in F]
        assert mean(a)==0
        assert mean([x*x for x in a])==Q(k*(q-k),q-1)*mean([x*x for x in centered])
        mom+=1
    # Finite check only for covered lists, distinct from analytic large-k guarantee.
    eta=Q(1,2); delta=eta*k/(4*N)
    for left,right in product(lists,repeat=2):
        found=False
        for S in F:
            S=tuple(j for j in S if j<N);m=len(S)
            if 3*m<k or any(mean([L[j] for j in S])>mean(L)+eta/8 for L in (left,right)):
                continue
            for L,surplus in zip((left,right),(Q(0),Q(1,7))):
                alpha=mean(L)+eta-surplus
                assert sum(L)>=N*(alpha-eta)
                comp=sum(L[j] for j in range(N) if j not in S)
                assert comp>=(N-m)*(alpha-eta)-m*eta/8
                assert comp+m*(alpha-eta/8)>=N*(alpha-eta+delta)
                thresholds+=1
            found=True
        attained+=found
print(mom,'exact affine moments; ',attained,'covered paired lists;',thresholds,'old-test threshold implications')

def inv_times(cols,target):
    n=len(target); A=[[Q(c[i]) for c in cols]+[Q(target[i])] for i in range(n)]
    for j in range(n):
        k=next(i for i in range(j,n) if A[i][j]); A[k],A[j]=A[j],A[k]
        v=A[j][j]; A[j]=[x/v for x in A[j]]
        for k in range(n):
            if k!=j:
                v=A[k][j]; A[k]=[x-v*y for x,y in zip(A[k],A[j])]
    x=tuple(A[i][-1] for i in range(n))
    assert tuple(sum(c[i]*t for c,t in zip(cols,x)) for i in range(n))==tuple(target)
    return x
def integral3(v):return all(Q(x).denominator%3 for x in v)
E1=(1,0,0); B2=(1,1,1); B3=(1,0,3)
B=tuple(lin(r,c) for r,q in zip((E1,B2,B3),(3,7,3)) for c in ((1,0),(1,q)))
for i in range(6):
    v=tuple(9*t for t in basis_vector(i,6))
    assert integral3(inv_times(B,v))
# Retain the true 1− and 3+ pivot sources; original retained sublattice is not saturated.
Vrows=(0,1,4,5)
T=tuple(tuple(c[i] for i in Vrows) for c in B[:2]+B[-2:])
assert not integral3(inv_times(T,basis_vector(3,4)))
# AP27Z literal stable-middle twisted raw plane as complement.
rs=(((1,0),(0,9)),((1,3),(0,9)))
count=0; saturated_would_fail=0
for R in rs:
    TR=tuple(lin(t,r) for t in T for r in R)
    for i,r in product(range(4),R):
        x=basis_vector(i,4); y=tuple(9*s for s in lin(x,r))
        assert integral3(inv_times(TR,y))
        # The coordinate constraint V does not give permission to saturate raw R.
        saturated_would_fail+=not integral3(inv_times(TR,tuple(9*s for s in lin(x,(0,1)))))
        count+=1
assert saturated_would_fail>0
print('6 native strict buffer conductor axes;',count,'transverse primitive×raw conductor lifts;',
      saturated_would_fail,'incorrect saturated-complement cases rejected')
# Ordinary intrinsic can differ even when two ambient reductions agree: one paid scalar direction.
def clipped(exponent,h):return max(0,h-exponent)
assert clipped(1,1)==clipped(2,1) and min(1,2-1)==1
print('intrinsic-versus-ambient paid-axis check passed')
