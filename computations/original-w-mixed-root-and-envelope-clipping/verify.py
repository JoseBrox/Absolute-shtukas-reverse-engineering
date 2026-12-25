#!/usr/bin/env python3
"""Exact finite-lattice checks for the two-window mixing index, not W data."""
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
    ds,*_=smith(M);return len(ds),prod(ds)

def same(A,B):return sig(A)==sig(B)==sig(A.row_join(B))

def root(M,q):
    d,U,_,ii=smith(M)
    return U.inv()[:,ii]*Matrix.diag(*(z//gcd(z,q) for z in d)) if d else zeros(M.rows,0)

def inter(A,B):
    return A*ker(A.row_join(-B))[:A.cols,:]

def ord_index(A,B,p):
    r,a=sig(A);s,b=sig(B)
    assert r==s and b%a==0 and sig(A.row_join(B))==sig(A)
    v=b//a;k=0
    while v%p==0:v//=p;k+=1
    assert v==1
    return k

rng=Random(28003);pairs=tests=strict=protected=hostile_pattern=0
for frame in range(32):
    # Rows (X,Y,entering outer, retained outer, common overlap).
    C=Matrix(5,7,lambda i,k:rng.randrange(-4,5))
    if frame in (0,1):
        C=zeros(5,7)
        C[:,0]=Matrix([1,0,0,1,0])
        C[:,1]=Matrix([1,2 if frame==0 else 1,0,1,0])
        C[:,2]=Matrix([0,0,0,2,0])
    # T_b is a genuine nested coordinate band of this synthetic frame.
    T=C[:,1:6]
    A=take(C*ker(take(C,[1,4])),range(4))
    B=take(T*ker(take(T,[2,4])),range(4))
    E=A.row_join(B);Z=[2,3]
    assert same(A,E*ker(take(E,[1])))
    Ez=E*ker(take(E,[0,1]))
    assert same(Ez,A*ker(take(A,[0,1])))
    assert same(take(E,[1]),take(B,[1]))
    pairs+=1
    for p,j in product((2,3,5,7),(1,2)):
        q=p**j
        rA,rB,rE,rZ=(root(x,q) for x in (A,B,E,Ez))
        roof=rA.row_join(rB)
        assert same(roof,roof.row_join(rZ))
        mix=ord_index(rE,roof,p)
        # Direct observed intersection quotient, not just a rank subtraction.
        qD=q*eye(4)
        fake=inter(A.row_join(qD),B.row_join(qD))
        actual=inter(A,B).row_join(qD)
        assert ord_index(fake,actual,p)==mix
        cE,cB=take(rE,[1]),take(rB,[1]);g=take(B,[1])
        assert ord_index(cE,cB,p)==mix
        narrow_gap=ord_index(root(g,q),cB,p)
        assert mix<=narrow_gap
        assert mix==ord_index(rE,E,p)-ord_index(rA,A,p)-ord_index(cB,g,p)
        # Whole nuisance roots leave no new mixed credit.
        assert ord_index(rE,roof.row_join(rZ),p)==mix
        if not narrow_gap:
            assert mix==0
            protected+=1
        strict+=mix>0
        if frame==0 and p==2:
            assert mix==1 and narrow_gap==1
            hostile_pattern+=1
        tests+=1
assert strict and protected and hostile_pattern==2
print('Synthetic full-overlap pairs:',pairs,'; exact capped mixed/intersection checks:',tests)
print('Strict synthetic mixed residue:',strict,'; protected later-root cases:',protected,'; explicit hostile powers:',hostile_pattern)

chains=graded=double_strict=0
for hcase in range(24):
    m=3;d=9
    # Three nested terminal windows, actual-shaped successive zero masks,
    # and a common observer carrying every outer nuisance coordinate.
    C=Matrix(7,d,lambda i,k:rng.randrange(-4,5))
    if hcase==0:
        C=zeros(7,d)
        C[:,0]=Matrix([1,0,0,0,0,0,0])
        C[:,1]=Matrix([1,2,0,0,0,0,0])
        C[:,2]=Matrix([1,2,2,0,0,0,0])
        C[:,3]=Matrix([0,0,0,0,0,2,0])
    roofs=[]
    for i in range(m):
        Ti=C[:,i:d-i]
        oi=[*range(i+1,m),*range(m,m+i),6]
        roofs.append(take(Ti*ker(take(Ti,oi)),range(6)))
    full=roofs[0].row_join(roofs[1]).row_join(roofs[2])
    Z=full*ker(take(full,range(m)))
    assert same(Z,roofs[0]*ker(take(roofs[0],range(m))))
    for p,j in product((2,3,5),(1,2)):
        q=p**j
        r=[root(S,q) for S in roofs]
        fullroot=root(full,q);R=r[0].row_join(r[1]).row_join(r[2])
        assert same(R,R.row_join(root(Z,q)))
        counts=[]
        prefix=roofs[0];prev_own=r[0]
        for i in (1,2):
            new=prefix.row_join(roofs[i]);nr=root(new,q)
            new_own=prev_own.row_join(r[i])
            assert same(nr*ker(take(nr,[i])),root(prefix,q))
            assert same(new_own*ker(take(new_own,[i])),prev_own)
            exact_grade=ord_index(take(nr,[i]),take(r[i],[i]),p)
            assert exact_grade==ord_index(nr,root(prefix,q).row_join(r[i]),p)
            counts.append(exact_grade)
            prefix=new;prev_own=new_own;graded+=1
        assert ord_index(fullroot,R,p)==sum(counts)
        if hcase==0 and p==2:
            assert counts==[1,1]
            double_strict+=1
        chains+=1
assert double_strict==2
print('Three-step common-observer checks:',chains,';',graded,
      'exact consecutive grades;',double_strict,'double-strict synthetic powers.')
print('Scope: exact integer controls only; no native W weighted loss or root purity measured.')
