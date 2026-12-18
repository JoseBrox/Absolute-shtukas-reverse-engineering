#!/usr/bin/env python3
"""Actual 3-tag router, literal two q-port marginals, and native old sections."""
from itertools import product
from math import gcd
from sympy import Matrix, SparseMatrix as Sp, diag, eye, zeros, kronecker_product
from sympy.matrices.normalforms import hermite_normal_form as hnf
from cp222_noncoprime_branch_marked_budget import smith, koutput

I=eye(2)
T0=Matrix([[-1,1],[0,1]])
T1=Matrix([[1,0],[1,-1]])
ID=eye(3)
dual=(Matrix([1,0]),Matrix([0,-1]),Matrix([-1,1]))
primal=(Matrix([1,0]),Matrix([0,1]),Matrix([-1,-1]))


def K(a,b):
    return kronecker_product(a,b)


def router(rays):
    X,Y=[],[]
    for i,j in product(range(3),repeat=2):
        if i==j:
            continue
        X.append(K(rays[i],ID[:,j]))
        Y.append(K(rays[i],ID[:,3-i-j]))
    A=Matrix.hstack(*X)
    assert abs(A.det())==1
    F=Matrix.hstack(*Y)*A.inv()
    assert F*F==eye(6)
    return F


def rotors():
    F=router(dual)
    G=router(primal)
    for T,perm in ((T0,(2,1,0)),(T1,(0,2,1))):
        P=Matrix(3,3,lambda i,j:int(i==perm[j]))
        assert all(T.T*dual[i]==dual[perm[i]] for i in range(3))
        assert F*K(T.T,P)==K(T.T,P)*F
    # Primal and separately typed inverse-dual one-polarity tests select
    # precisely different private coordinate input columns for the axes.
    rec=K(I,ID[2:3,:])
    want=Matrix([[0,1,0,0,0,0],[0,0,0,1,0,0]])
    assert rec*F.T==rec*G.T==want
    assert rec*F!=want  # not same-phase bipolar
    # Bipolar rank six: diagonal block of two opposite rotors, then choose
    # paired observer ℓ=e2 first and w=s_first+e2_second.
    H=diag(F.T,G)
    off=Matrix.hstack(rec,zeros(2,6))
    v=K(I,Matrix([[1,1,1]])).row_join(rec)
    assert off*H==want.row_join(zeros(2,6))
    assert v*H.inv().T==K(I,Matrix([[1,1,1]])).row_join(want)
    assert off*v.T==I
    return 3


def rank_three_dual_limit():
    # Entire primal band-preserving equivariant family on actual six-ray
    # basis determined by F(r0 e2) = r0 (x,y,z).
    from sympy import symbols, expand
    a,b,c=symbols('a b c')
    X=[];Y=[]
    for i,j in product(range(3),repeat=2):
        if i==j: continue
        p=(i,3-i-j,j)
        P=Matrix(3,3,lambda s,t:int(s==p[t]))
        X.append(K(dual[i],ID[:,j]))
        Y.append(K(dual[i],P*Matrix([a,b,c])))
    L=Matrix.hstack(*Y)*Matrix.hstack(*X).inv()
    v0,v1,p0,p1=symbols('v0 v1 p0 p1')
    wa=Matrix([v0,v1,v0]); wb=Matrix([p0,p1,p1])
    outA=(L.T*K(I[:,0],wa)).applyfunc(expand)
    outB=(L.T*K(I[:,1],wb)).applyfunc(expand)
    assert outA[3:,:]==zeros(3,1) and outB[:3,:]==zeros(3,1)
    assert outA[0]==outA[2] and outB[4]==outB[5]
    assert (L.T*K(I,Matrix([1,1,1]))-(a+b+c)*K(I,Matrix([1,1,1]))).applyfunc(expand)==zeros(6,2)
    return 1


def xp(p,q,e):
    return Matrix(q,q,lambda i,j:p**((j+e)//q) if i==(j+e)%q else 0)


def phase_sector(p,d,a,b):
    es=[0,b,a,(a+b)%d]
    ps=(0,2),(1,3)
    I=eye(d);Z=zeros(d)
    source=[]
    marg=[[],[]]
    count=[0,0]
    for j in range(d):
        r=[(j+e)%d for e in es]
        D=[xp(p,d,u) for u in r]
        # True native signed hyperplane, old coordinates before choosing branch.
        row=Sp.hstack(D[0],-D[1],-D[2],D[3])
        for k in (0,1):
            ids=ps[k]
            single=Sp.vstack(*(Sp.hstack(*(D[q] if q==w else Z for q in range(4)))
                               for w in ids))
            L=koutput(single,row)
            sat=diag(hnf(L[:d,:]),hnf(L[d:,:]))
            w=max(0,min(r[x] for x in ps[1-k])-max(r[x] for x in ids))
            assert smith(sat.inv()*L)==[1]*(2*d-w)+[p]*w
            count[k]+=w
            marg[k].append(L)
        # Exact pre-branch folded q-section, retaining true old source.
        C=Sp.vstack(Sp.hstack(D[0],-D[1],Z,Z),Sp.hstack(Z,Z,D[2],-D[3]))
        P=Sp.vstack(Sp.hstack(D[0],Z,Z,Z),Sp.hstack(Z,Z,D[2],Z))
        source.append(koutput(P,C))
    assert count[0]==count[1]
    short=min(b,d-b)
    assert hnf(Sp.hstack(*source))==hnf(diag(xp(p,d,short),xp(p,d,short)))
    marg=[hnf(Sp.hstack(*v)) for v in marg]
    if (d,a,b)==(7,3,3):
        assert count==[0,0]
        assert marg==[hnf(diag(xp(p,d,1),eye(d))),hnf(diag(eye(d),xp(p,d,1)))]
    if (d,a,b)==(9,3,4):
        assert count==[2,2]
        assert marg==[hnf(diag(xp(p,d,2),xp(p,d,1))),hnf(diag(xp(p,d,1),xp(p,d,2)))]
    return d


def source_lifts(p,d,a,b):
    es=[0,b,a,(a+b)%d]
    out=[]
    for j in range(d):
        ell=0
        for t in range(d):
            r=(t+j)%d
            old=diag(*(xp(p,d,(r+e)%d) for e in es))
            V=Sp.vstack(*(s*xp(p,d,t+1) for s in (1,1,-1,-1)))
            new=hnf(Sp.hstack(old,V))
            vals=smith(new.inv()*old)
            assert all(x in (1,p) for x in vals)
            ell+=vals.count(p)
        out.append(ell)
    assert out==[11,9,11,12,11,11,12]
    return len(out)


if __name__=="__main__":
    print(rotors(),"actual equivariant routing schemes including rank-six bipolar")
    print(rank_three_dual_limit(),"parametric bipolar obstruction in the actual permutation type")
    print(sum(phase_sector(p,d,a,b) for p,(d,a,b) in
              product((2,3),((5,1,2),(7,3,3),(7,1,3),(9,3,4)))),
          "actual old q marginal and section HNF in Cartesian sectors")
    print(sum(source_lifts(p,7,3,3) for p in (2,3)),"economical homogeneous source lift checks")
