#!/usr/bin/env python3
"""Exact finite-lattice controls for a shared boundary certificate, not W data."""
from itertools import product
from math import gcd,prod
from random import Random
from sympy import Matrix,ZZ,eye,zeros
from sympy.matrices.normalforms import smith_normal_decomp

def smith(M):
    if not M.rows or not M.cols:return [],eye(M.rows),eye(M.cols),[]
    D,U,V=smith_normal_decomp(M,domain=ZZ)
    ii=[i for i in range(min(D.shape)) if D[i,i]]
    return [abs(int(D[i,i])) for i in ii],U,V,ii

def ker(M):
    ds,U,V,ii=smith(M)
    return V[:,len(ds):]

def take(M,ii):return M.extract(list(ii),list(range(M.cols)))

def sig(M):
    d,*_=smith(M);return len(d),prod(d)

def same(A,B):return sig(A)==sig(B)==sig(A.row_join(B))

def root(M,q):
    d,U,_,ii=smith(M)
    return U.inv()[:,ii]*Matrix.diag(*(z//gcd(q,z) for z in d)) if d else zeros(M.rows,0)

def val(a,p):
    k=0
    while a%p==0:a//=p;k+=1
    assert a==1;return k

def relative(A,B,p):
    r,a=sig(A);s,b=sig(B)
    assert r==s and b%a==0 and sig(A.row_join(B))==sig(A)
    return val(b//a,p)

def source_q(S,q,out,zonly=None):
    if zonly is None:zonly=list(range(out.rows))
    keep=list(zonly)
    I=eye(out.rows)[:,keep]
    eq=(out*S).row_join(-q*I)
    return S*ker(eq)[:S.cols,:]

rng=Random(27051); segments=checks=positive=credit=bulk=0
for seed in range(24):
    m=2+seed%3; d=2*m+3
    # True terminal T_i is coordinate interval i:d-i. Receiver rows are
    # all L, all entering/right-tail nuisance Z, then the common overlap.
    H=Matrix(2*m+1,d,lambda j,k:rng.randrange(-4,5))
    if seed in (0,1):
        m,d=2,7
        H=zeros(5,d)
        H[:,0]=Matrix([2 if seed==0 else 0,0,0,2 if seed else 0,0])
        H[:,1]=Matrix([0,2,0,0,0])
        H[:,2]=Matrix([0,0,0,1,0])
        H[:,3]=Matrix([0,0,2,0,0])
        if seed:H[:,4]=Matrix([2,0,0,0,0])
    Id=eye(d)
    source=Id*ker(take(H,[2*m]))
    Out=take(H,range(2*m))
    # Boundary signature: the two actual source strips outside T_last,
    # and precisely union of all O_i minus their common overlap.
    term=list(range(m-1))+list(range(d-m+1,d))
    earlier=list(range(1,m))+list(range(m,2*m-1))
    Phi=take(Id,term).col_join(take(H,earlier))
    K0=source*ker(Phi*source)
    Kb=Id[:,m-1:d-m+1];Kb=Kb*ker(take(H,earlier+[2*m])*Kb)
    assert same(K0,Kb)
    U=zeros(d,0);Ws=zeros(Phi.rows,0)
    for i in range(m):
        Oi=[*range(i+1,m),*range(m,m+i),2*m]
        Ti=Id[:,i:d-i]
        Ki=Ti*ker(take(H,Oi)*Ti)
        term_mask=[k for k,h in enumerate(term) if h<i or h>=d-i]
        early_mask=[len(term)+k for k,h in enumerate(earlier) if h in Oi]
        Pi=source*ker(take(Phi,term_mask+early_mask)*source)
        assert same(Ki,Pi)
        U=U.row_join(Ki);Ws=Ws.row_join(Phi*Pi)
    E=Out*U;E0=Out*K0;W=Phi*U
    N=Phi*U*ker(E)
    assert same(W,Ws) and same(Phi*U*ker(Phi*U),zeros(Phi.rows,0))
    assert sig(E)[0]-sig(E0)[0]==sig(W)[0]-sig(N)[0]
    Z=range(m,2*m)
    Ez=E*ker(take(E,range(m)))
    segments+=1
    for p,j in product((2,3,5,7),(1,2)):
        q=p**j
        Re,R0,Rz=root(E,q),root(E0,q),root(Ez,q)
        roof=R0.row_join(Rz).row_join(E)
        base=Rz.row_join(E)
        carried=relative(Re,base,p)
        bulkcredit=relative(roof,base,p)
        residual=relative(Re,roof,p)
        assert carried==bulkcredit+residual
        assert bulkcredit<=relative(R0,E0,p)
        Wq=Phi*source_q(U,q,Out)
        Wqz=Phi*source_q(U,q,Out,Z)
        den=N.row_join(q*W)
        assert relative(Wq,den.row_join(Wqz),p)==residual
        assert residual<=j*sig(W)[0]
        if residual:positive+=1
        credit+=relative(Wq,den,p)>residual
        bulk+=bulkcredit>0
        checks+=1
assert positive and credit and bulk
print('Synthetic exact source-specific masks:',segments,'; bulk-boundary capped checks:',checks)
print('Positive thin residual:',positive,'; strict whole-nuisance credit:',credit,'; nonzero bulk credit:',bulk)
print('Scope: exact finite coefficient controls, not native W weighted loss.')
