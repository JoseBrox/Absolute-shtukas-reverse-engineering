
#!/usr/bin/env python3
"""Exact integer checks of chain and shear identities, not native W valuations."""
from random import Random
from itertools import product
from sympy import Matrix, ZZ, diag, eye, zeros
from sympy.matrices.normalforms import hermite_normal_form as hnf, smith_normal_decomp

def sm(A):
    if not A.rows or not A.cols:
        return zeros(A.rows,A.cols),eye(A.rows),eye(A.cols)
    return smith_normal_decomp(A,domain=ZZ)

def kernel(A):
    D,S,T=sm(A)
    return T[:,sum(bool(D[i,i])for i in range(min(D.shape))):]

def nrm(A):
    return hnf(A)

def sumlat(*A):
    return nrm(Matrix.hstack(*A))

def rows(A,idx):
    return A.extract(list(idx),list(range(A.cols)))

def inter(A,B):
    return nrm(A*kernel(A.row_join(-B))[:A.cols,:])

def pull(F,A):
    return nrm(kernel(F.row_join(-A))[:F.cols,:])

def sat(A):
    D,S,T=sm(A)
    return nrm(S.inv()[:,[i for i in range(min(D.shape))if D[i,i]]])

def index(A,B,p):
    assert A.rows==B.rows and sumlat(A,B)==nrm(A)
    def contents(X):
        d,_,_=sm(X)
        data=[abs(int(d[i,i]))for i in range(min(d.shape))if d[i,i]]
        from math import prod
        return len(data),prod(data)
    a,x=contents(A);b,y=contents(B)
    assert a==b and y%x==0
    z=y//x;j=0
    while not z%p:z//=p;j+=1
    assert z==1
    return j

def delta(A,p,h0):
    q=p**h0;D,S,T=sm(A)
    return sum(min(h0,val(abs(int(D[i,i])),p))
              for i in range(min(D.shape)) if D[i,i])

def val(t,p):
    n=0
    while t%p==0:t//=p;n+=1
    return n

def tors(A,B,p,h0):  # B/A, actual A subset B, neither need be pure
    assert sumlat(A,B)==nrm(B)
    g=sat(A); pa=inter(g,B)
    # Represent A inside the exact integer basis of pa, using an integral solve.
    C=Matrix(pa.cols,A.cols,lambda i,j:0)
    for j in range(A.cols):
        sol,_=pa.gauss_jordan_solve(A[:,j])
        assert all(t.q==1 for t in sol)
        C[:,j]=sol
    return delta(C,p,h0)

def test(C,n):
    l,k=C.shape
    I=eye(l)
    T=lambda i:eye(k)[:,i:k-i]
    H=lambda i:range(i,n+i+1)
    K=[]
    for i in range(n):
        U=T(i)
        K.append(U*kernel(rows(C*U,range(i+1,n+i+1))))
    D=rows(C,range(n))
    F=rows(I,range(n,2*n+1))
    A=C*T(n)
    B=sumlat(*(D*t for t in K))
    E=sumlat(A,I[:,:n]*B)
    independent=I
    for i in range(n+1):
        H0=H(i)
        independent=inter(independent,pull(rows(I,H0),rows(C*T(i),H0)))
    assert E==independent
    assert inter(E,I[:,:n])==nrm(I[:,:n]*B)
    core=kernel(rows(C,range(n,n+1)))
    U=sumlat(*K)
    assert nrm(U)==inter(U,core)
    Fwide=D*core
    # True terminal two collars, internal-left strip after L0, and right strip.
    term=rows(eye(k),[*range(n-1),*range(k-n+1,k)])
    early=rows(C,[*range(1,n),*range(n+1,2*n)])
    Phi=term.col_join(early)
    V=Phi*core;W=Phi*U
    assert sumlat(U,core*kernel(D*core))==U
    assert sumlat(U,core*kernel(Phi*core))==U
    Tshort=C*T(n)[:,1:2]     # arbitrary smaller fixed terminal, exact subset
    Kshear=Matrix(l,2,lambda i,j: (i+2*j)%5-2)
    L=diag(3,6)
    eF=E.row_join(-Kshear*(L/3)).col_join(zeros(2,E.cols).row_join(L))
    sF=Tshort.row_join(-Kshear*(L/3)).col_join(zeros(2,Tshort.cols).row_join(L))
    assert all(t.q==1 for t in eF) and all(t.q==1 for t in sF)
    stats=[]
    for p,h0 in product((2,3,5),(1,2,3)):
        d,w=delta(B,p,h0),delta(W,p,h0)
        t=tors(U,core,p,h0)
        assert 0<=delta(E,p,h0)-d<=delta(F*A,p,h0)
        assert 0<=d-t<=delta(Fwide,p,h0)
        assert 0<=w-t<=delta(V,p,h0)
        rs=delta(eF,p,h0)-delta(sF,p,h0)
        d_det=delta(E,p,h0)-delta(Tshort,p,h0)
        tax2=int(p==3)*nrm(Kshear).cols
        assert abs(rs-d_det)<=tax2
        tax=int(p==3)*l
        assert w-delta(V,p,h0)-delta(Tshort,p,h0)-tax<=rs
        assert rs<=w+delta(F*A,p,h0)+delta(Fwide,p,h0)+tax
        stats.append((w,rs,d_det))
    return stats

rng=Random(28072026)
cases=true_tors=shear=0
for n in (2,3,4,5):
    for _ in range(10):
        C=Matrix(2*n+1,2*n+3,lambda i,j:rng.randrange(-3,4))
        for w,rs,d in test(C,n):
            cases+=1;true_tors+=w>0;shear+=rs!=d
assert true_tors
print("Chain/hull exact caps: %d; fixture nonzero thin caps: %d; fixture nonzero 3-shear differences: %d."%(cases,true_tors,shear))
Q=Matrix([[1,-1],[0,3]])
S=Matrix([[3,-1],[0,3]])
assert delta(Q,3,1)-delta(S,3,1)==0
assert delta(Matrix([[1]]),3,1)-delta(Matrix([[3]]),3,1)==-1
assert delta(Q,3,2)-delta(S,3,2)==-1
print("A synthetic 3-index discrepancy is sharp at the shallow cap and changes with depth.")
print("No native thin purity or unbounded native rank-normalized deficit was measured.")
