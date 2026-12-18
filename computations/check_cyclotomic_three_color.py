#!/usr/bin/env python3
"""Exact cyclic opposition check in Z[q]/Phi_m; Python 3 + SymPy.

Builds actual Vandermonde and Newton block charts, takes each indicated square
minor by Laplace expansion *without* using its product formula, and certifies
that its integer norm is 1 in absolute value by a polynomial resultant.
"""
from functools import cache
from itertools import combinations
from math import gcd
import sympy as sp


def verify(n, P, Q):
    m = P * Q
    assert P != Q and min(P,Q) > n and sp.isprime(P) and sp.isprime(Q)
    X = sp.Symbol('X')
    phi = sp.Poly(sp.cyclotomic_poly(m, X), X, domain=sp.ZZ)
    mod = list(reversed([int(t) for t in phi.all_coeffs()]))
    d = len(mod)-1
    zero = (0,)*d
    one = (1,)+(0,)*(d-1)
    q = (0,1)+(0,)*(d-2)
    def add(a,b): return tuple(x+y for x,y in zip(a,b))
    def sub(a,b): return tuple(x-y for x,y in zip(a,b))
    def mul(a,b):
        c = [0]*(2*d-1)
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(b): c[i+j] += x*y
        for k in range(2*d-2,d-1,-1):
            if c[k]:
                z=c[k]
                for j,coef in enumerate(mod): c[k-d+j]-=z*coef
        return tuple(c[:d])
    def prod(xs):
        v=one
        for x in xs: v=mul(v,x)
        return v
    qp=[one]
    for _ in range(m): qp.append(mul(qp[-1],q))
    assert qp[m]==one
    @cache
    def norm(a):
        # Res(Phi_m,A) is the determinant on the integral power basis.
        A = sp.Poly.from_list(list(reversed(a)), gens=X, domain=sp.ZZ)
        return int(sp.resultant(phi, A))
    def det(matrix):
        if len(matrix)==1: return matrix[0][0]
        total=zero
        for j,y in enumerate(matrix[0]):
            if y!=zero:
                term=mul(y,det([row[:j]+row[j+1:] for row in matrix[1:]]))
                total=(add if j%2==0 else sub)(total,term)
        return total
    nodes=qp[1:n+1]
    def newton(nodes):
        return [[prod(sub(x,y) for y in nodes[j+1:]) for j in range(n)] for x in nodes]
    V=[[qp[(r*j)%m] for j in range(n)] for r in range(1,n+1)]
    N1,N2=newton(nodes),newton(nodes[::-1]); counts=[0,0,0]
    for k in range(1,n+1):
        for I in combinations(range(n),k):
            matrices=([V[i][:k] for i in I],
                      [[row[i] for i in I] for row in N1[:k]],
                      [[row[i] for i in I] for row in N2[:k]])
            for t,M in enumerate(matrices):
                value=det(M)
                assert abs(norm(value))==1,(n,t,k,I,value,norm(value))
                counts[t]+=1
    den=[prod(sub(x,y) for i,y in enumerate(nodes) if j!=i) for j,x in enumerate(nodes)]
    expo=(n-1)*(n-2)//2
    if n>=3:
        phase=qp[(-expo)%m]
        if (n-1)%2: phase=sub(zero,phase)
        assert gcd(expo,m)==1 and den[0]==mul(phase,den[-1])
    # Independent entrywise S3 group and Newton-column checks, using only
    # polynomial matrix multiplication and the Pascal recurrence.
    mat=lambda f: [[f(i,j) for j in range(n)] for i in range(n)]
    def summ(vals):
        a=zero
        for z in vals:a=add(a,z)
        return a
    mm=lambda A,B:mat(lambda i,j:summ(mul(A[i][k],B[k][j]) for k in range(n)))
    def bar(z):
        ans=[0]*d
        for k,c in enumerate(z):
            if c:
                w=qp[(-k)%m]
                for l,v in enumerate(w):ans[l]+=c*v
        return tuple(ans)
    bm=lambda A:mat(lambda i,j:bar(A[i][j]))
    I=mat(lambda i,j:one if i==j else zero)
    J=mat(lambda i,j:one if i+j==n-1 else zero)
    H=mat(lambda i,j:zero);H[0][0]=one
    for k in range(1,n):
        for j in range(k+1):
            H[k][j]=add(H[k-1][j-1] if j else zero,mul(qp[(-j)%m],H[k-1][j]))
    sign=lambda z,h:z if h%2==0 else sub(zero,z)
    D=mat(lambda i,j:sign(qp[(-i*(i-1)//2)%m],i) if i==j else zero)
    for j in range(n):
        c=mul(qp[(n*j-j*j)%m],prod(sub(one,qp[r]) for r in range(1,j+1)))
        assert all(mul(c,H[k][j])==N1[n-1-k][n-1-j] for k in range(n))
    HDb=mm(H,D)
    Z=mm(HDb,J)
    assert mm(HDb,bm(HDb))==I
    assert mm(mm(Z,Z),Z)==mat(lambda i,j:D[-1][-1] if i==j else zero)
    N=n-1
    u=sign(qp[(N*(N-1)//2*pow(3,-1,m))%m],N) if n>=3 else sub(zero,one)
    Y=mat(lambda i,j:mul(u,HDb[i][j]));T=mm(Y,J)
    assert mm(Y,bm(Y))==I and mm(mm(T,T),T)==I
    return d,counts


if __name__=='__main__':
    total=0
    for n,P,Q in [(2,3,5),(3,5,7),(4,5,7),(5,7,11)]:
        d,counts=verify(n,P,Q);total+=sum(counts)
        print(f'n={n}, m={P*Q}, lattice rank={n*d}, unit minors (A/B, A/C, B/C)={tuple(counts)}; integral S3 matrices passed',flush=True)
    print(f'All {total} independently computed integer norms have absolute value one.')
