#!/usr/bin/env python3
"""Exact finite-lattice controls; these are not physical W score matrices."""
from math import gcd,prod
from random import Random
from itertools import product
from sympy import Matrix,ZZ,eye,zeros
from sympy.matrices.normalforms import smith_normal_decomp

def smith(M):
    if not M.rows or not M.cols:return [],eye(M.rows),eye(M.cols),[]
    D,U,V=smith_normal_decomp(M,domain=ZZ)
    ii=[i for i in range(min(D.shape)) if D[i,i]]
    return [abs(int(D[i,i])) for i in ii],U,V,ii

def primitive_kernel(M):
    ds,U,V,ii=smith(M)
    return V[:,len(ds):]

def take(M,ii):return M.extract(list(ii),list(range(M.cols)))

def restrict(M,ii):return M*primitive_kernel(take(M,ii))

def signature(M):
    ds,*_=smith(M)
    return len(ds),prod(ds)

def same(A,B):
    assert A.rows==B.rows
    return signature(A)==signature(B)==signature(A.row_join(B))

def root(M,q):
    ds,U,_,ii=smith(M)
    return U.inv()[:,ii]*Matrix.diag(*(d//gcd(q,d) for d in ds)) if ds else zeros(M.rows,0)

def val(a,p):
    k=0
    while a%p==0:a//=p;k+=1
    assert a==1;return k

def relative(A,B,p):
    r,a=signature(A);s,b=signature(B)
    assert r==s and b%a==0 and same(A,A.row_join(B))
    return val(b//a,p)

def bz(v):
    c=0;ws=[]
    for a in map(int,v):
        x,y,z,t=c,a,1,0
        while y:
            q=x//y;x,y=y,x-q*y;z,t=t,z-q*t
        sign=-1 if x<0 else 1
        alpha=sign*z
        beta=(sign*x-alpha*c)//a if a else 0
        ws=[alpha*m for m in ws]+[beta]
        c=abs(x)
    assert sum(a*b for a,b in zip(v,ws))==c
    return c,Matrix(ws)

rng=Random(27045); flags=roots=obstructed=with_outer=0
for seed in range(38):
    m=2+seed%3
    d=2*m+3
    # Row block: earlier L list, entering right end strips and actual
    # full outer tail (m rows total), then the fixed common overlap.
    C=Matrix(2*m+1,d,lambda i,k:rng.randrange(-4,5))
    if seed in (0,1):
        m,d=2,7
        C=zeros(5,d)
        if seed==0:
            C[:,0]=Matrix([2,0,1,1,0])
            C[:,1]=Matrix([1,2,0,1,0])
        else:
            C[:,0]=Matrix([2,0,0,2,0])
            C[:,1]=Matrix([2,2,0,0,0])
        C[:,2]=Matrix([0,0,0,2,0])
    Q=[]
    for i in range(m):
        T=C[:,i:d-i]
        # Actual O_i includes later L rows, earlier entering right rows,
        # and the common overlap. Keep the entire remaining outer read.
        O=[*range(i+1,m),*range(m,m+i),2*m]
        Q.append(take(restrict(T,O),range(2*m)))
    E=Q[0]
    for K in Q[1:]:E=E.row_join(K)
    prefix=zeros(2*m,0);G=[]
    for i,K in enumerate(Q):
        prefix=prefix.row_join(K)
        Epre=restrict(E,range(i+1,m))
        assert same(Epre,prefix)
        gi=take(K,[i])
        assert same(gi,take(Epre,[i]))
        G.append((Epre,gi))
    pre0=restrict(E,range(m))
    flags+=1
    for p,j in product((2,3,5,7),(1,2)):
        q=p**j;Er=root(E,q);pre0r=root(pre0,q)
        dsum=0; rootall=0
        for i,(Epre,gi) in enumerate(G):
            Ch=take(restrict(Er,range(i+1,m)),[i])
            rg=root(gi,q)
            dsum+=relative(Ch,gi,p)
            eps=relative(rg,Ch,p)
            rootall+=relative(rg,gi,p)
            # Direct obstruction map: lift q times a generator in the true
            # diagonal, then quotient the nuisance by the preceding prefix
            # and its ambient q floor.
            if rg.cols:
                row=list(take(Epre,[i]));g,w=bz(row)
                assert g and q*int(rg[0,0])%g==0
                e=Epre*w*(q*int(rg[0,0])//g)
                assert int(e[i])==q*int(rg[0,0])
                nu=[*range(i),*range(m,2*m)]
                nh=take(restrict(Epre,[i]),nu)
                den=nh.row_join(q*eye(len(nu)))
                cand=take(e,nu)
                a=signature(den)[1];b=signature(den.row_join(cand))[1]
                assert a%b==0 and val(a//b,p)==eps
                if eps:
                    obstructed+=1
                    with_outer+=int(e[2*m-1])%q!=0
            else:assert eps==0
        assert dsum+relative(pre0r,pre0,p)==relative(Er,E,p)
        assert dsum<=rootall
        roots+=1
assert obstructed and with_outer
print('Nested interval/overlap splice controls:',flags,'; common capped-root telescopes:',roots)
print('Strict nuisance-lift obstructions:',obstructed,'; witnesses with nontrivial outer read:',with_outer)
print('Scope: exact synthetic integer controls, not native W root obstructions.')
