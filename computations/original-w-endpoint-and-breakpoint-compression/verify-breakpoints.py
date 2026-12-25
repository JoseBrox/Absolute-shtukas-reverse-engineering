#!/usr/bin/env python3
"""Finite lattice controls only; no native W rank or index is computed."""
from itertools import product
from math import gcd,prod
from random import Random
from sympy import Matrix,ZZ,eye,zeros
from sympy.matrices.normalforms import hermite_normal_form as hnf,smith_normal_decomp

def sm(M):
    if not M.rows or not M.cols:return [],eye(M.rows),eye(M.cols),[]
    D,U,V=smith_normal_decomp(M,domain=ZZ)
    ii=[i for i in range(min(D.shape)) if D[i,i]]
    return [abs(int(D[i,i])) for i in ii],U,V,ii
def ker(M):
    s,U,V,ix=sm(M);return V[:,len(s):]
def roots(M,q):
    s,U,V,ix=sm(M)
    return hnf(U.inv()[:,ix]*Matrix.diag(*(z//gcd(q,z) for z in s))) if s else zeros(M.rows,0)
def rows(M,ix):return M.extract(list(ix),list(range(M.cols)))
def cat(*items):
    A=items[0]
    for B in items[1:]:A=A.row_join(B)
    return hnf(A)
def restrict(A,ix):return hnf(A*ker(rows(A,ix)))
def inter(A,B):return hnf(A*ker(A.row_join(-B))[:A.cols,:])
def sig(M):
    s,*_=sm(M);return len(s),prod(s)
def idx(A,B,p):
    r,a=sig(A);t,b=sig(B)
    assert r==t and b%a==0 and hnf(A)==cat(A,B)
    z=b//a;k=0
    while z%p==0:z//=p;k+=1
    assert z==1;return k

rng=Random(28071);grades=rootcases=hull_only=whole_without_exact=0
for m,k in product((4,5),range(16)):
    d=2*m+3
    F=Matrix(2*m+1,d,lambda r,c:rng.randrange(-3,4))
    if m==4 and k in (0,1):
        F=zeros(9,d)
        F[0,0]=4 if k==0 else 2
        F[1,1]=2 if k==0 else 1
        if k==0:F[1,2]=4
        F[2,3]=1;F[3,4]=1
        F[7,5]=2
    Q=[]
    for i in range(m):
        Ti=F[:,i:d-i]; O=[*range(i+1,m),*range(m,m+i),2*m]
        Q.append(rows(restrict(Ti,O),range(2*m)))
    S=(0,m//2,m-1);E=cat(*Q);Es=cat(*(Q[i] for i in S))
    pre0=F[:,m-1:d-m+1]
    E0=rows(restrict(pre0,[*range(1,m),*range(m,2*m-1),2*m]),range(2*m))
    N=restrict(E,range(m))
    assert cat(Es,E0,N)==Es
    for i in range(m):
        R=restrict(Es,range(i+1,m))
        ee=restrict(E,range(i+1,m))
        assert hnf(rows(ee,[i]))==hnf(rows(Q[i],[i]))
        if i in S:
            assert hnf(rows(R,[i]))==hnf(rows(Q[i],[i]))
            continue
        s=min(h for h in S if h>i)
        T=F[:,s:d-s]; extzero=[*range(i+1,m),*range(m,m+s),2*m]
        B=rows(restrict(T,extzero),range(2*m))
        assert B==restrict(Q[s],range(i+1,m))
        assert R==cat(B,*(Q[h] for h in S if h<i))
        assert hnf(rows(R,[i]))==hnf(rows(B,[i]))
        grades+=1
    ss,U,V,ii=sm(Es)
    P=hnf(U.inv()[:,ii]);K=inter(E,P)
    def pi(A):return rows(U*A,range(len(ss),2*m))
    for p,j in product((2,3,5),(1,2)):
        q=p**j;Er=roots(E,q);Esr=roots(Es,q);Kr=roots(K,q)
        den=cat(E,roots(E0,q),roots(N,q))
        assert inter(Er,P)==Kr
        shown=cat(Kr,den)
        h=idx(shown,den,p);s=idx(cat(Esr,den),den,p)
        rem=idx(Er,shown,p)
        assert s<=h<=idx(Kr,K,p)<=idx(Esr,Es,p)
        assert rem==idx(pi(Er),pi(E),p)
        if idx(roots(pi(E),p),pi(E),p)==0:assert rem==0
        if m==4 and k==0 and p==2 and j==1:assert h>s
        if m==4 and k==1 and p==2 and j==1:assert rem==0 and E!=Es
        hull_only+=h>s
        whole_without_exact+=rem==0 and E!=Es
        rootcases+=1
assert hull_only and whole_without_exact
print('Nearest true later-window grade identities on synthetic coefficient profiles:',grades)
print('Exact full-floor/hull controls:',rootcases,'; strict hull over exact selected:',hull_only,'; whole bound despite different roof:',whole_without_exact)
print('Scope: exact coefficient controls only; no native W finite-breakpoint cover verified.')
