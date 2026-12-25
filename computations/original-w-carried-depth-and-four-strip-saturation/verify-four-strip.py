#!/usr/bin/env python3
"""Exact coefficient and lattice controls, not a computed native W image."""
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
    s,U,_,ix=sm(M)
    return hnf(U.inv()[:,ix]*Matrix.diag(*(z//gcd(q,z) for z in s))) if s else zeros(M.rows,0)
def rows(M,ix):return M.extract(list(ix),list(range(M.cols)))
def sat(A):
    _,U,_,ix=sm(A)
    return hnf(U.inv()[:,ix])
def project(P,A):
    s,U,_,ix=sm(P)
    assert all(v==1 for v in s)
    return hnf(rows(U*A,range(len(s),P.rows)))
def cat(*items):
    A=items[0]
    for B in items[1:]:A=A.row_join(B)
    return hnf(A)
def inter(A,B):return hnf(A*ker(A.row_join(-B))[:A.cols,:])
def pre(F,A):return hnf(ker(F.row_join(-A))[:F.cols,:])
def idx(A,B,p):
    x,*_=sm(A);y,*_=sm(B)
    assert len(x)==len(y) and prod(y)%prod(x)==0 and hnf(A)==cat(A,B)
    z=prod(y)//prod(x);k=0
    while z%p==0:z//=p;k+=1
    assert z==1;return k

def test(F,G,U,S,p,j):
    q=p**j
    assert cat(S,ker(F),ker(G))==hnf(S) and cat(U,S)==hnf(U)
    E,V,W,Es,Ws,wide=map(hnf,(F*U,G,G*U,F*S,G*S,F))
    P,B=sat(Es),sat(Ws)
    assert pre(F,P)==pre(G,B)==sat(S)
    e,v,w,x=project(P,E),project(B,V),project(B,W),project(P,wide)
    C,H,T,Y=project(P,roots(E,q)),roots(e,q),inter(roots(e,q),x),roots(w,q)
    C0=inter(C,T);Y0=inter(Y,v)
    assert idx(T,e,p)==idx(Y0,w,p)
    c,h,t,i=(idx(A,e,p) for A in (C,H,T,C0))
    y=idx(Y,w,p)
    a=idx(roots(Es,q),Es,p);b=idx(roots(wide,q),wide,p);d=idx(roots(V,q),V,p)
    assert h-c<=a and h-t<=b and y-t<=d
    assert c-i<=b and y-i<=a+d
    assert c-b<=y<=c+a+d
    return (h-c,h-t,y-t)

for p in (2,3,7):
    I=eye(2);J=Matrix.diag(1,p)
    a=test(I,I,Matrix([[p,1],[0,p]]),Matrix([[p],[0]]),p,1)
    b=test(J,I,I,I[:,0],p,1)
    c=test(I,J,I,I[:,0],p,1)
    assert (a,b,c)==((1,0,0),(0,1,0),(0,0,1))

rng=Random(28092);cases=0
for m,k in product((3,4,5),range(8)):
    d=2*m+3
    F0=Matrix(2*m+1,d,lambda r,c:rng.randrange(-3,4))
    # True shape of the four-mask equations, with synthetic coefficients.
    T=ker(rows(F0,[2*m]))
    Fs=rows(F0,range(2*m))
    L=lambda i:[*range(i+1,m),*range(m,m+i),2*m]
    K=[]
    for i in range(m):
        R=eye(d)[:,i:d-i]
        K.append(R*ker(rows(F0*R,L(i))))
    # Source K_* basis T; pull back actual source memberships before images.
    Ks=[pre(T,R) for R in K]
    U=cat(*Ks);S=cat(Ks[0],Ks[m//2],Ks[-1])
    terminal=[*range(m-1),*range(d-m+1,d)]
    earlier=[*range(1,m),*range(m,2*m-1)]
    G=rows(T,terminal).col_join(rows(F0*T,earlier))
    for p,j in product((2,3,7),(1,2)):
        test(Fs*T,G,U,S,p,j)
        cases+=1

grams=0
for b,g in product((1,4),range(9)):
    cols=4+4*b+(b+1)*g
    eq=[{0:1,1:-1},{0:1,2:-1,3:-1}]
    guards=lambda ix,start:[{ix:1,start+k:-1} for k in range(g)]
    eq+=guards(0,4+4*b)
    out=[]
    for i in range(b):
        y=4+4*i
        eq += [{y:1,y+1:-1},{0:1,y:-1,y+2:-1,y+3:-1}]
        eq += guards(y,4+4*b+(i+1)*g)
        out.append({y:1})
    eq+=out
    M=Matrix(len(eq),cols,lambda i,k:eq[i].get(k,0))
    need=2**(g*(b+1))*(17+3*g)**(b-1)*((17+3*g)*(11+3*g+2*b)-4*b)
    assert (eye(M.rows)+M*M.T).det(method='bareiss')==need
    grams+=1
print('Synthetic four-mask quotient and common-intersection checks:',cases)
print('Each separate arithmetic discrepancy is necessary in the algebraic controls at 2, 3 and 7.')
print('Exact stacked certificate Gram determinants:',grams)
print('No actual W torsion positivity or purity is claimed by this replay.')
