#!/usr/bin/env python3
"""Exact finite controls for envelope/root/clip identities, not native ranks."""
from itertools import product
from math import gcd,prod
from random import Random
from sympy import Matrix,ZZ,eye,zeros
from sympy.matrices.normalforms import hermite_normal_form as hnf,smith_normal_decomp

def smith(M):
    if not M.rows or not M.cols:return [],eye(M.rows),eye(M.cols),[]
    D,U,V=smith_normal_decomp(M,domain=ZZ)
    ii=[i for i in range(min(D.shape)) if D[i,i]]
    return [abs(int(D[i,i])) for i in ii],U,V,ii
def ker(M):
    ds,U,V,ix=smith(M)
    return V[:,len(ds):]
def sig(M):
    ds,*_=smith(M);return len(ds),prod(ds)
def root(M,q):
    d,U,_,ix=smith(M)
    return U.inv()[:,ix]*Matrix.diag(*(z//gcd(q,z) for z in d)) if d else zeros(M.rows,0)
def sect(A,B):
    return hnf(A*ker(A.row_join(-B))[:A.cols,:])
def val(x,p):
    k=0
    while x%p==0:x//=p;k+=1
    assert x==1;return k
def rel(A,B,p):
    r,a=sig(A);s,b=sig(B)
    assert r==s and b%a==0 and hnf(A)==hnf(A.row_join(B))
    return val(b//a,p)
def take(A,ii):return A.extract(list(ii),list(range(A.cols)))

rng=Random(28031); checks=primes=protected=clipping=0
both=bulk_credited=nuisance=0
for k in range(32):
    m=1+k%3; d=m+2
    P=[i for i in range(1,m+1)]; Z=[d-1]
    if k==0:J=eye(d)
    elif k==1:J=Matrix.diag(2,2,1,1)
    elif k==2:J=Matrix.diag(2,1,2,1,2)
    else:J=hnf(Matrix(d,d+1,lambda i,j:rng.randrange(-4,5)))
    Q0=hnf(J*ker(take(J,P)))
    if k<3:
        addin=2*J if k in (0,2) else J
    else:
        addin=J*Matrix(J.cols,m+1,lambda i,j:rng.randrange(-4,5))
    E=hnf(Q0.row_join(addin))
    E0=hnf(2*Q0*ker(take(Q0,Z))) if k%2 else hnf(Q0*ker(take(Q0,Z)))
    N=hnf(E*ker(take(E,range(d-1))))
    BL=take(J,P);AL=take(E,P)
    assert hnf(E*ker(AL))==Q0
    for p,j in product((2,3,5,7),(1,2)):
        q=p**j
        A=root(E,q); AM=root(J,q); I=sect(A,J)
        M=hnf(E.row_join(root(E0,q)).row_join(root(N,q)))
        assert sect(I,M)==E
        ins=rel(I,E,p)
        assert ins==rel(sect(root(AL,q),BL),AL,p)
        ext=rel(A.row_join(J),M.row_join(J),p)
        delta=rel(AM,J,p)
        assert rel(A,M,p)==ins+ext and 0<=ext<=delta
        e=J.cols
        # A_full=(J u,u) is primitive with actual discarded grades u.
        # The clipped apparent kernel on omitted rows u is precisely J u=0 mod q.
        inp=ker(J.row_join(-q*eye(d)))[:e,:]
        true=ker(J)
        obs=inp.row_join(q*eye(e));trueobs=true.row_join(q*eye(e))
        assert rel(obs,trueobs,p)==delta
        assert ins==0 if rel(root(AL,p),AL,p)==0 else True
        assert ext==0 if rel(root(J,p),J,p)==0 else True
        checks+=1;protected+=ins>0;clipping+=ext>0;both+=ins>0 and ext>0
        bulk_credited+=ext<delta
        nuisance+=rel(root(N,q),N,p)>0
assert protected and clipping and both
print('Exact envelope and clipping-root identities:',checks)
print('Protected later roots:',protected,'; exterior residues:',clipping,'; both:',both)
print('Strict exterior overestimates from full clipping carry:',bulk_credited,'; nonzero nuisance-root controls:',nuisance)
print('Scope: exact coefficient controls only; no native W valuations measured.')
