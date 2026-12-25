#!/usr/bin/env python3
"""Exact finite controls for extreme-source roots; not native W matrices."""
from math import gcd,prod
from itertools import product
from random import Random
from sympy import Matrix,ZZ,eye,zeros
from sympy.matrices.normalforms import hermite_normal_form as hnf,smith_normal_decomp

def smith(M):
    if not M.rows or not M.cols:return [],eye(M.rows),eye(M.cols),[]
    D,U,V=smith_normal_decomp(M,domain=ZZ)
    ii=[i for i in range(min(D.shape)) if D[i,i]]
    return [abs(int(D[i,i])) for i in ii],U,V,ii
def ker(M):
    s,U,V,ix=smith(M);return V[:,len(s):]
def roots(M,q):
    s,U,V,ix=smith(M)
    return hnf(U.inv()[:,ix]*Matrix.diag(*(z//gcd(q,z) for z in s))) if s else zeros(M.rows,0)
def rows(M,ix):return M.extract(list(ix),list(range(M.cols)))
def cat(*items):
    A=items[0]
    for B in items[1:]:A=A.row_join(B)
    return hnf(A)
def restrict(A,ix):return hnf(A*ker(rows(A,ix)))
def inter(A,B):return hnf(A*ker(A.row_join(-B))[:A.cols,:])
def pre(A,ix,B,mult=1):
    return hnf(A*ker((mult*rows(A,ix)).row_join(-B))[:A.cols,:])
def sig(A):
    s,*_=smith(A);return len(s),prod(s)
def indx(A,B,p):
    r,a=sig(A);t,b=sig(B)
    assert r==t and b%a==0 and hnf(A)==cat(A,B)
    d=b//a;k=0
    while d%p==0:d//=p;k+=1
    assert d==1;return k

rng=Random(28041);checks=middle=uncovered=protection=killed=0
for m,seed in product((3,4),range(14)):
    n=2*m+3
    F=Matrix(2*m+1,n,lambda r,k:rng.randrange(-4,5))
    if m==3 and seed in (0,1):
        F=zeros(7,n); F[0,0]=1;F[1,1]=2;F[5,1]=seed;F[2,2]=1
        F[5,0]=2
        F[5,3]=2
    Aall=[]
    for i in range(m):
        Ti=F[:,i:n-i]; Oi=[*range(i+1,m),*range(m,m+i),2*m]
        Aall.append(rows(restrict(Ti,Oi),range(2*m)))
    A,C=Aall[0],Aall[-1];E=cat(*Aall);Y=range(1,m)
    B0=F[:,m-1:n-m+1]
    E0=rows(restrict(B0,[*range(1,m),*range(m,2*m-1),2*m]),range(2*m))
    assert hnf(A)==restrict(E,Y) and cat(A,E0)==hnf(A)
    Dext=cat(A,C);L=rows(C,Y);H=rows(E,Y)
    assert Dext==pre(E,Y,L)
    N=restrict(E,range(m))
    assert N==restrict(Dext,range(m))
    if m==3:
        # Retain exactly L_mid and L_last while still computing roofs
        # from their complete original earlier/outer zero constraints.
        Gmid=rows(Aall[1],[1]);Qmid=rows(restrict(C,[2]),[1])
        assert cat(Gmid,Qmid)==hnf(Gmid)
        YY=cat(rows(Aall[1],Y),L)
        assert YY==hnf(H)
        assert hnf(rows(pre(rows(Aall[1],Y),range(2),L),[0]))==hnf(Qmid)
        middle+=1
    for p,j in product((2,3,5),(1,2)):
        q=p**j;U=roots(E,q);V=roots(Dext,q)
        den=cat(E,roots(E0,q),roots(N,q))
        assert V==pre(U,Y,L,q)
        observed_inside=cat(V,den)
        rem=indx(U,observed_inside,p)
        assert rem==indx(cat(q*rows(U,Y),L),cat(q*H,L),p)
        den_ext=cat(Dext,roots(E0,q),roots(N,q))
        killed0=indx(inter(V,den),den_ext,p)
        killed1=indx(inter(H,roots(L,q)),L,p)
        assert killed0==killed1
        assert indx(observed_inside,den,p)+killed0==indx(V,den_ext,p)<=indx(V,Dext,p)
        killed+=killed0>0
        if m==3 and seed in (0,1) and p==2 and j==1:
            assert rem==1-seed
        uncovered+=rem>0;protection+=indx(observed_inside,den,p)>0
        checks+=1
assert uncovered and protection
print('Full-observer extreme-roof rooted quotient controls:',checks)
print('Three-step exact middle-port profiles:',middle,'; strict uncovered synthetic classes:',uncovered,'; strict protected synthetic classes:',protection)
print('Exact protected-map kernels:',checks,'; nonzero synthetic middle torsion kernels:',killed)
print('Scope: exact coefficient controls on synthetic lattices only; no native W loss measured.')
