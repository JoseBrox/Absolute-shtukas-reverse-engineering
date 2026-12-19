#!/usr/bin/env python3
"""Verify the reduction-tower classification, independently of prior censuses.

Requires SymPy with smith_normal_decomp. Deterministic; no network or randomness.
"""
from collections import Counter
from itertools import combinations, permutations, product
from math import gcd
import sympy as S
from sympy.matrices.normalforms import hermite_normal_form as hnf, smith_normal_decomp as dec
from sympy.polys.domains import ZZ

def parts(n):
    if n == 0:
        yield ()
        return
    for p in parts(n-1):
        yield p + ((n-1,),)
        for i in range(len(p)):
            yield p[:i] + (p[i]+(n-1,),) + p[i+1:]

def component_weights(n):
    es=list(combinations(range(n),2)); counts=Counter()
    for m in range(2**len(es)):
        cl=[{i} for i in range(n)]
        for k,(i,j) in enumerate(es):
            if (m>>k)&1:
                a=next(c for c in cl if i in c); b=next(c for c in cl if j in c)
                if a is not b: a.update(b); cl.remove(b)
        counts[tuple(sorted(tuple(sorted(c)) for c in cl))]+=1
    return counts

# Enumerate up to permutations of component labels and separate permutations
# of kept and discarded output rows; keep labelled graph multiplicities.
def matrices(n, old_cuts=False):
    cnt=Counter(); weights=component_weights(n)
    for X in parts(n):
        perms=list(permutations(range(len(X))))
        for Y in parts(n):
            M=tuple(tuple(len(set(x)&set(y)) for x in X) for y in Y)
            for mask in range(2**len(Y)):
                if old_cuts and set(x for i,grp in enumerate(Y) if (mask>>i)&1 for x in grp) not in ({0,1},{2,3}): continue
                if mask in (0,2**len(Y)-1):
                    cnt[None]+=weights[X]; continue
                a,b=(tuple(row for i,row in enumerate(M) if bool(mask>>i&1)==v) for v in (True,False))
                def key(p):
                    return tuple(tuple(sorted(tuple(row[j] for j in p) for row in rows)) for rows in (a,b))
                cnt[min(map(key,perms))]+=weights[X]
    return cnt

def factors(D): return tuple(abs(int(D[i,i])) for i in range(min(D.shape)) if D[i,i])
def smith(M):
    if not min(M.shape): return (),S.eye(M.rows),S.eye(M.cols)
    D,U,V=dec(M,domain=ZZ); assert U*M*V==D
    return factors(D),U,V
def data(a,b):
    A,B=S.Matrix(a),S.Matrix(b);w=B.cols
    d,_,V=smith(B)
    L=hnf(A*V[:,len(d):])
    P=hnf(A[:,[j for j in range(w) if not any(B[:,j])]])
    return A,B,P,L,d,V
def enlarged(A,L,d,V,p,n):
    # Compare the embedded lattice A ker(B mod p^n) against
    # (A ker_Z B)+p^n H by HNF, not just abstract orders.
    N=p**n; Q=L.row_join(N*S.eye(A.rows))
    T=Q
    for j,dj in enumerate(d): T=T.row_join((N//gcd(N,dj))*A*V[:,j])
    return hnf(T)!=hnf(Q)
def four(old_cuts=False):
    census=Counter()
    all_tests=matrices(4,old_cuts)
    for record,w in all_tests.items():
        if record is None: census['zero']+=w;continue
        A,B,P,L,d,V=data(*record); q=L.cols-P.cols; assert q in (0,1)
        if q:
            pd,U,_=smith(P); assert all(i==1 for i in pd)
            z,_,_=smith((U*L)[P.cols:,:]); assert len(z)==1 and z[0] in (1,2)
            profile='coherent '+str(z[0])
        else: profile='zero';assert L==P
        ld,_,_=smith(L); assert all(x in (1,2) for x in ld) or all(x==1 for x in d)
        for p in (2,3):
            assert all(i in (1,2,3) for i in d)
            flags=[enlarged(A,L,d,V,p,n) for n in (1,2,3)]
            assert flags==[flags[0]]*3
            if flags[0]:
                assert profile=='zero'
                profile='transient '+str(p)
        census[profile]+=w
    if old_cuts:
        assert census=={'zero':376,'coherent 1':28,'coherent 2':16,'transient 2':92}
        print('Two old physical cutoff subsets:',dict(census)); return
    assert census=={'zero':5312,'coherent 1':168,'coherent 2':60,'transient 2':324,'transient 3':152}
    print('K4 labelled graphs/folds/restrictions:',dict(census))
    assert all_tests[None]==1920
    assert sum(census.values())-all_tests[None]==4096
def small_bound():
    # A shorter independent enumeration for the sharp five/six cut:
    # rank defect and outside torsion depend only on the count matrix,
    # not graph multiplicity. For five slots, visit only rows exceeding
    # the discarded-column dependence/nonunit thresholds in the proof.
    tested=0; relevant=0
    for X in parts(5):
        for Y in parts(5):
            for mask in range(1,2**len(Y)-1):
                tested+=1
                J=[i for i in range(len(Y)) if mask>>i&1];K=[i for i in range(len(Y)) if not mask>>i&1]
                if sum(len(Y[i]) for i in K)<3:continue
                B=tuple(tuple(len(set(x)&set(Y[i])) for x in X) for i in K)
                nonzero=[j for j in range(len(X)) if any(row[j] for row in B)]
                if len(nonzero)<2:continue
                # If only unit columns, image is a coordinate summand.
                if max(sum(row[j] for row in B) for j in nonzero)<2:continue
                key=(tuple(tuple(len(set(x)&set(Y[i])) for x in X) for i in J),B)
                A,B,P,L,d,V=data(*key)
                if all(t==1 for t in d) or L==P:continue
                relevant+=1
                assert len(J)==1 and L==S.Matrix([[1]]) and P.cols==0
    A,B,P,L,d,V=data(((1,0),(0,1)),((2,2),))
    assert d==(2,) and P.cols==0 and L.cols==1
    assert all(enlarged(A,L,d,V,2,n) for n in range(1,5))
    print('Five-slot proper partition/fold/subsets:',tested,'with nonprimitive outside matrix and L>P (all have L=H):',relevant)
    print('Six-slot coexistence verified.')

# Independent check of actual adjacent-depth maps on every old-cut case.
# This uses finite additive subgroup enumeration, not Smith or Hermite.
def exact_old_cut_transition_test():
    from itertools import product
    count=0
    for X in parts(4):
        for Y in parts(4):
            for cut in ({0,1},{2,3}):
                keep=tuple(i for i,f in enumerate(Y) if set(f)<=cut)
                if set(x for i in keep for x in Y[i])!=cut: continue
                count+=1
                A=[[len(set(x)&set(Y[i])) for x in X] for i in keep]
                B=[[len(set(x)&set(Y[i])) for x in X] for i in range(len(Y)) if i not in keep]
                j0=tuple(j for j in range(len(X)) if all(b[j]==0 for b in B))
                for p in (2,3):
                    pro=set(); old=set()
                    for z in product(range(p),repeat=len(j0)):
                        old.add(tuple(sum(row[j]*v for j,v in zip(j0,z))%p for row in A))
                    for z in product(range(p*p),repeat=len(X)):
                        if not any(sum(b*v for b,v in zip(row,z))%(p*p) for row in B):
                            pro.add(tuple(sum(b*v for b,v in zip(row,z))%p for row in A))
                    # An independent elementary description of the rational
                    # cancellation generator for an old two-slot complement:
                    # only a single discarded row can share two components.
                    target=set(old)
                    if len(B)==1 and B[0].count(1)==2:
                        l,r=[j for j in range(len(X)) if B[0][j]==1]
                        target={tuple((x+k*(row[l]-row[r]))%p for x,row in zip(t,A)) for t in old for k in range(p)}
                    assert pro==target
    assert count==120
    print('Independent direct depth-two to depth-one maps on all 120 component/fold/old-cut cases (both 2 and 3).')


# Direct finite tests for pure finite coherent torsion versus transient excess.
def vals(n,k):
    return product(range(n),repeat=k)

def vec(A,z,N):
    return tuple(sum(a*b for a,b in zip(row,z))%N for row in A)

def submod(x,y,N):
    return tuple((a-b)%N for a,b in zip(x,y))

def direct(A,B,N,modulus):
    return {vec(A,z,modulus) for z in vals(N,len(B[0])) if not any(vec(B,z,N))}

def pure(A,B,N):
    zero=tuple(i for i in range(len(B[0])) if not any(v[i] for v in B))
    return {vec(tuple(tuple(a[j] for j in zero) for a in A),z,N) for z in vals(N,len(zero))}

def module_group(A,B,N):
    V=direct(A,B,N,N);P=pure(A,B,N)
    assert P<=V
    return {min(submod(v,p,N) for p in P) for v in V}

def projector(A,B,N,M):
    high=module_group(A,B,N)
    return {min(submod(v,p,M) for p in pure(A,B,M)) for v in high}

def cases_at_seven():
    # If L/P is finite nonzero, at least two purely retained slots are needed.
    # With one crossing retained occurrence and four outside, the two pure
    # slots must be in the same row and component or P is primitive.
    for pattern in (((2,2),), ((1,1,0),(0,0,2))):
        B=tuple((0,)+r for r in pattern)
        for cross in range(1,len(B[0])):
            for relocate in range(2):
                if not relocate:
                    A=(tuple(2 if i==0 else int(i==cross) for i in range(len(B[0]))),)
                else:
                    A=(tuple(2 if i==0 else 0 for i in range(len(B[0]))),
                       tuple(int(i==cross) for i in range(len(B[0]))))
                yield A,B,cross

def exact_finite_torsion_transitions():
    outcomes=set()
    for A,B,cross in cases_at_seven():
        isolated=len(B)==2 and cross==3
        for p in (2,3):
            for d in (1,2):
                N=p**d
                V=module_group(A,B,N)
                should_have_excess=isolated and p==2 and (len(A)==2 or d==1)
                assert (projector(A,B,p*N,N)!=V)==should_have_excess
                if isolated:
                    for v in projector(A,B,p*N,N): assert v==(0,)*len(A)
        outcomes.add((len(A),len(B[0]),cross))
    assert len(outcomes)==10

    A=((2,1,0),);B=((0,1,1),)
    for p,d in ((2,1),(2,2),(2,3),(3,1),(3,2)):
        N=p**d
        D=module_group(A,B,N)
        assert len(D)==(2 if p==2 else 1)
        assert projector(A,B,N*p,N)==D

    A=((2,1,0,0),(0,0,0,1));B=((0,1,1,0),(0,0,0,2))
    for p,d in ((2,1),(2,2),(2,3),(3,1),(3,2)):
        N=p**d
        D=module_group(A,B,N)
        assert D==({(a,b) for a,b in product((0,1),(0,N//2))} if p==2 else {(0,0)})
        assert projector(A,B,N*p,N)==({(0,0),(1,0)} if p==2 else {(0,0)})
    print('PASS: all ten seven-slot critical count patterns; five-slot first pure torsion; eight-slot finite-plus-transient sharp witness.')

    # Same finite-torsion limit, different onset because of embedding.
    A=((4,2,0),); B=((0,1,1),)
    assert module_group(A,B,2)=={(0,)}
    for N in (4,8):
        assert module_group(A,B,N)=={(0,),(2,)}
        assert projector(A,B,N*2,N)=={(0,),(2,)}
    print('Delayed coherent torsion detected first at depth two.')

if __name__=='__main__':
    four()
    four(True)
    small_bound()
    exact_old_cut_transition_test()
    exact_finite_torsion_transitions()
