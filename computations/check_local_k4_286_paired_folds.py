#!/usr/bin/env python3
"""Independent exact check of the actual 286/K4 paired-fold comparisons."""
from collections import Counter
from itertools import combinations, product
from sympy import Matrix, eye, zeros

A={0,1}; B={2,3}; slots=range(4)
edges=list(combinations(slots,2))
graphs=[[e for i,e in enumerate(edges) if mask//(2**i)%2] for mask in range(64)]
V=eye(4)
R=[V[i,:] for i in slots]
def partitions(n):
    if n==0:
        yield []
        return
    for p in partitions(n-1):
        yield p+[[n-1]]
        for j in range(len(p)):
            yield p[:j]+[p[j]+[n-1]]+p[j+1:]
folds=list(partitions(4)); assert len(folds)==15
xy=lambda word:(sum(word[:2])-1,sum(word[2:])-1)
assert {xy(tuple(int(i!=j) for i in slots)) for j in A}=={(0,1)}
assert {xy(tuple(int(i!=j) for i in slots)) for j in B}=={(1,0)}
assert all(sum(int(i!=j) for i in slots)==3 for j in slots)

def indicator(S):return sum((R[i] for i in S),zeros(1,4))
def image_set(L,axis,p):
    return {tuple(int(x)%p for x in L*Matrix(v)) for v in product(range(p),repeat=4)
            if all(v[i]==0 for i in set(slots)-set(axis))}
def prep(F):
    L=Matrix.vstack(*[indicator(U) for U in F])
    cross=[U for U in map(set,F) if U&A and U&B]
    K=Matrix.vstack(L,*[indicator(U&A) for U in cross])
    J=Matrix.vstack(L,*[R[i] for U in F for i in U[1:]])
    assert K.rows==len(F)+len(cross) and K.rank()==K.rows
    assert abs(J.det())==1
    assert L*L.T==Matrix.diag(*map(len,F))
    assert J.T[:,0:len(F)]==L.T
    C=Matrix.hstack(*[V[:,U[0]] for U in F])
    assert L*C==C.T*L.T==C.T*C==eye(len(F))
    return L,K,J,len(cross)

def section_count(p):
    wins=0
    for F in folds:
        L,K,J,cross=prep(F)
        assert len(image_set(L,A,p)&image_set(L,B,p))==p**cross
        assert image_set(K,A,p)&image_set(K,B,p)=={(0,)*K.rows}
        if cross: continue
        choices=[]
        for U in F:
            cols=[]
            for w in product(range(p),repeat=len(U)):
                if sum(w)%p==1:
                    a=[0]*4
                    for i,t in zip(U,w):a[i]=t
                    cols.append(Matrix(a))
            choices.append(cols)
        Ps=[Matrix.hstack(*cols)*L for cols in product(*choices)]
        for G in graphs:
            ok=[]
            for P in Ps:
                good=True
                for i,j in G:
                    if any(int((P[i,k]-P[j,k]))%p for k in slots if k not in (i,j)):
                        good=False; break
                    if int(P[i,i]-P[j,i]+P[i,j]-P[j,j])%p:
                        good=False; break
                if good: ok.append(P)
            wins+=bool(ok)
    return wins
assert [section_count(p) for p in (2,3,4)]==[92,80,73]

# Independent all-forest/cycle/cross phase equations over finite fields.
def rank_mod(M,p):
    A=[list(map(lambda x:int(x)%p,row)) for row in M.tolist()]; r=0
    for j in range(M.cols):
        k=next((k for k in range(r,len(A)) if A[k][j]),None)
        if k is None:continue
        A[r],A[k]=A[k],A[r]
        t=pow(A[r][j],-1,p);A[r]=[t*x%p for x in A[r]]
        for k in range(r+1,len(A)):
            t=A[k][j]
            if t:A[k]=[(x-t*y)%p for x,y in zip(A[k],A[r])]
        r+=1
        if r==len(A):break
    return r
def connected(G):
    S={0}
    while True:
        T=S|{a for a,b in G if b in S}|{b for a,b in G if a in S}
        if T==S:return len(S)==4
        S=T
nscalar=Counter()
bs=[(i,j) for S in (A,B) for i,j in product(sorted(S),repeat=2)]
basis=[]
for i,j in bs:
    X=zeros(4);X[i,j]=1;basis.append(X)
for G in graphs:
    covers={k for i,j in G if i in A and j in B for k in (i,j)}
    criterion=(len(covers)==4 and connected(G))
    rows=[]
    for i,j in G:
        K=Matrix.hstack(V[:,i]+V[:,j],*[V[:,s] for s in slots if s not in (i,j)])
        for k in range(3):rows.append([((R[i]-R[j])*X*K)[k] for X in basis])
    eq=Matrix(rows) if rows else zeros(0,8)
    for p in (2,3,5):
        d=8-rank_mod(eq,p)
        assert (d==1)==criterion
    if criterion:nscalar[len(G)]+=1
assert min(nscalar)==3 and nscalar[3]==8
assert sum(len(G)==3 and connected(G) and all(i in A and j in B for i,j in G) for G in graphs)==4
T0=Matrix([[-1,1],[0,1]]);T1=Matrix([[1,0],[1,-1]])
assert Matrix([[1,-1]])*T0==Matrix([[-1,0]])
assert Matrix([[1,-1]])*T1==Matrix([[0,1]])
print("exact: actual K4 supports, 15 all-prime row repairs, marked-section counts 92/80/73 at 2/3/4, 64 stationary graph tests, four cross-only and eight total sharp 3-edge trees")
