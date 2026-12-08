"""Exact local/Gram tests for the parallel-pair motion counterexample."""
from fractions import Fraction as Q
from itertools import combinations
from math import gcd, prod


def factor(n):
    n=abs(n); out={}; p=2
    while p*p<=n:
        while n%p==0: out[p]=out.get(p,0)+1; n//=p
        p+=1
    if n>1:out[n]=1
    return out

def val(n,p):
    if n==0:return float('inf')
    n=abs(n);v=0
    while n%p==0:n//=p;v+=1
    return v

def det(M):
    M=[list(map(Q,row)) for row in M];d=Q(1)
    for i in range(len(M)):
        j=next((j for j in range(i,len(M)) if M[j][i]),None)
        if j is None:return Q(0)
        if i!=j:M[i],M[j]=M[j],M[i];d=-d
        c=M[i][i];d*=c
        for j in range(i+1,len(M)):
            z=M[j][i]/c
            M[j]=[x-z*y for x,y in zip(M[j],M[i])]
    return d

def solve(A,b):
    A=[list(map(Q,row))+[Q(v)] for row,v in zip(A,b)];n=len(b)
    for i in range(n):
        j=next(j for j in range(i,n) if A[j][i]);A[j],A[i]=A[i],A[j]
        v=A[i][i];A[i]=[x/v for x in A[i]]
        for j in range(n):
            if i==j:continue
            v=A[j][i];A[j]=[x-v*y for x,y in zip(A[j],A[i])]
    return [r[-1] for r in A]

def check(N):
    a=(0,1,N,N+1);edges=list(combinations(range(4),2));d={e:a[e[1]]-a[e[0]] for e in edges}
    primes=set().union(*(factor(x) for x in d.values()))
    def tree(es):
        S={0}
        for _ in range(3):
            for i,j in es:
                if i in S or j in S:S.update((i,j))
        return len(S)==4
    trees=[T for T in combinations(edges,3) if tree(T)]
    assert len(trees)==16
    G=[[Q(0) for _ in range(3)] for _ in range(3)]
    for (i,j),v in d.items():
        b=[int(k==j)-int(k==i) for k in range(1,4)]
        for k in range(3):
            for l in range(3):G[k][l]+=Q(b[k]*b[l],v*v)
    assert det(G)==sum(Q(1,prod(d[e]**2 for e in T)) for T in trees)
    row=[-1,-1,1];assert sum(x*y for x,y in zip(row,a[1:]))==0
    norm2=sum(x*y for x,y in zip(row,solve(G,row)))
    assert 0<norm2<=2
    y=[Q(-1,2),Q(0),Q(1,2)]
    assert sum(x*v for x,v in zip(row,y))==1
    energy=sum(y[i]*G[i][j]*y[j] for i in range(3) for j in range(3))
    assert norm2>=1/energy
    for p in primes:
        T=max(trees,key=lambda T:sum(val(d[e],p) for e in T))
        vals=[]
        for e in T:
            S={e[1]}
            while True:
                old=len(S)
                for i,j in T:
                    if (i,j)==e:continue
                    if i in S or j in S:S.update((i,j))
                if len(S)==old:break
            if 0 in S:S=set(range(4))-S
            step=p**max(0,val(d[e],p)-1)
            motion=[step*int(i in S) for i in range(4)]
            assert all(val(motion[j]-motion[i],p)>=max(0,val(d[(i,j)],p)-1) for i,j in edges)
            vals.append(val(sum(row[i]*motion[i+1] for i in range(3)),p))
        assert min(vals)==max(0,val(N,p)-1)
        assert max(sum(val(d[e],p) for e in T) for T in trees)==2*val(N,p)+val(N-1,p)+val(N+1,p)
        assert 4-len(set(x%p for x in a))==(2 if N%p==0 or p==2 else 1)
    return len(primes)

if __name__=='__main__':
    Ns=sorted(set(range(2,201))|{2**k for k in range(1,21)})
    count=sum(check(N) for N in Ns)
    print(f'{len(Ns)} configurations; {count} local image, determinant and collision-rank checks; exact Gram/dual norm identities verified.')
