#!/usr/bin/env python3
"""Actual scalar repair lattices, lattice-transition graphs and dual controls."""
from itertools import product, combinations
from math import gcd
from sympy import (
    Matrix, SparseMatrix as Sp, Poly, Symbol, cyclotomic_poly, rem, eye, zeros,
)
from sympy.matrices.normalforms import hermite_normal_form as hnf
from cp222_noncoprime_branch_marked_budget import Chart, smith, koutput


def root_matrix(p,Q,s):
    return Matrix(Q,Q,lambda i,j:p**((j+s)//Q) if i==(j+s)%Q else 0)


def plus(a,b,d):
    return tuple((x+y)%d for x,y in zip(a,b))


def subgroup(d,generators,k):
    orbit=[(0,)*k]
    seen=set(orbit)
    for a in orbit:
        for b in generators:
            c=plus(a,b,d)
            if c not in seen:
                orbit.append(c)
                seen.add(c)
    return orbit


def included(old,new):
    a,b=hnf(old),hnf(new)
    xs=b.inv()*a
    assert b*xs==a and all(x.q==1 for x in xs)
    return xs


def repair(p,N,d,k,generators):
    """Generate E as the actual sum of translates of S, then HNF sectors."""
    q=d*N
    h=subgroup(d,generators,k)
    G=list(product(range(d),repeat=k))
    sectors={j:[] for j in G}
    orig={j:root_matrix(p,q,sum(j)) for j in G}
    for v in G:
        for a in h:
            sectors[plus(v,a,d)].append(orig[v])
    old_profile=[]
    price=0
    for j in G:
        old=orig[j]
        actual=hnf(Matrix.hstack(*sectors[j]))
        mn=min(sum(plus(j,b,d)) for b in h)
        pred=hnf(root_matrix(p,q,mn))
        assert actual==pred
        s=smith(included(old,actual))
        assert s==smith(root_matrix(p,q,sum(j)-mn))
        price+=sum(sum(x%(p**r)==0 for r in range(1,k+3)) for x in s)
        old_profile.extend(s)
    if k==1:
        g=gcd(d,*(x[0] for x in generators))
        assert sorted(old_profile)==[1]*(d*q-d*(d-g)//2)+[p]*(d*(d-g)//2)
    if N==1 and d==4 and k==3 and len(h)==64:
        assert max(old_profile)==p**3 and price==288
    return len(G)


def factor_multiplication(p,N,d,M,L,u,v):
    A=Chart(p,N,d*M,d*L,0)
    ex=smith(A.mult(u*M,v*L))
    count2=M*L*u*v if N==1 else 0
    count1=M*L*d*(u+v)-2*count2
    assert ex==[1]*(A.r-count1-count2)+[p]*count1+[p*p]*count2
    return 1


def transition(p,N,d,M,L,a):
    A=Chart(p,N,d*M,d*L,a)
    b=min(a,d-a)
    X,Y=A.mult(M,0),A.mult(0,L)
    # True graph kernel, in the old coordinates.  F/X^a is either Y^a
    # or X^(d-a); certify the resulting ideal inside the enlarged row.
    row=Sp.hstack(Y**a,-X**a)
    src_factor=Y**a if 2*a<=d else X**(d-a)
    old=koutput(Sp.hstack(src_factor,zeros(A.r,A.r)),row)
    guess=Sp.hstack(X**d,(X*Y)**b)
    assert hnf(old)==hnf(guess)
    C=M*L*(2*d*b-b*b)
    assert smith(old)==[1]*(A.r-C)+[p]*C
    beta=A.branch()
    assert hnf(beta*old)==hnf(A.branchpower(2*b*M*L))
    assert smith(beta*old)==[1]*(A.Q-2*b*M*L)+[p]*(2*b*M*L)
    return 1


def shares(p,N,d,triples):
    """Anisotropic strict re-refinement, verify actual ratio and grade columns."""
    k=len(triples[0])
    x=triples[0]
    for y in triples[1:]:
        assert all(b%a==0 for a,b in zip(x,y))
        # All relative orders extend the common first one; the ratios are
        # along each other root against the first root after factoring gcd.
        e=gcd(*x)
        f=gcd(*y)
        assert f%e==0 and e%d==0
        delta=f//e
        for j in range(k):
            # Equality of literal monomial exponents before inverting roots.
            assert (x[j]//e)*(y[j]//x[j])==(y[j]//f)*delta
        z1=subgroup(e,[(1,0),(0,1)],2)
        z2=subgroup(f,[(delta,0),(0,delta)],2)
        assert set(tuple((delta*q)%f for q in v) for v in z1)==set(z2)
        x=y
    return 1


def dual():
    t=Symbol("t")
    phi=Poly(cyclotomic_poly(30,t),t)
    palette=(0,1,t,t**2,t**3,t**4)
    def mul(c):
        return Matrix(8,8,lambda i,j:rem(Poly(c*t**j,t),phi).nth(i))
    Z,I=zeros(8),eye(8)
    tested=0
    for a,b in product(palette,repeat=2):
        c,d=mul(a),mul(b)
        for opposite in (0,1):
            if not opposite and a==b:
                continue
            if opposite:
                m=Matrix.vstack(Matrix.hstack(I,Z,Z),Matrix.hstack(c,I,Z),
                               Matrix.hstack(d,Z,I))
            else:
                m=Matrix.vstack(Matrix.hstack(I,I,Z),Matrix.hstack(c,d,Z),
                               Matrix.hstack(Z,Z,I))
            assert abs(m.det())==1
            q=m.inv().T
            assert all(x.q==1 for x in q)
            assert m.T*q==eye(24)
            first=slice(0,8)
            assert m[:,first].T*q[:,8:]==zeros(8,16)
            assert m[:,first].T*q[:,first]==eye(8)
            tested+=1
    return tested


def coarsening():
    tested=0
    for d,marks in product(range(2,12),product(range(5), repeat=3)):
        A=sum(marks)
        if A>=d:
            continue
        ts=sorted(set(sum(a*b for a,b in zip(marks,v)) for v in product((0,1), repeat=3)))
        G=max((b-a for a,b in zip(ts,ts[1:])),default=0)
        def belongs(h,r,s,t):
            return h+(r-(A-t))//d+(s-t)//d>=0
        vals=[h*d+r+s-A for h,r,s in product(range(3),range(d),range(d))
              if all(belongs(h,r,s,t) for t in ts)]
        assert min(vals)==min(A,d-G)
        tested+=1
    return tested


def selected_transition_depth():
    A=Chart(2,1,10,15,2)
    U=A.M*A.L
    assert A.Q==5*U
    assert smith(A.branchpower(6*U))==[2]*(A.Q-U)+[4]*U
    return 1


if __name__=="__main__":
    print(sum(repair(p,N,d,1,[(a,),(b,)]) for p,N,d,a,b in
              product((2,3,5),(1,2),(2,3,4,6),(0,1,2),(0,2))),
          "actual two-root repair sector HNF and Smith checks")
    multi=[(2,1,4,3,[(1,0,0),(0,1,0),(0,0,1)]),
           (3,1,4,3,[(1,0,0),(0,1,0),(0,0,1)]),
           (2,1,4,3,[(2,0,0),(1,1,0),(0,0,2)]),
           (5,2,3,2,[(1,1),(0,2)]),
           (2,1,6,2,[(2,0),(0,2)])]
    print(sum(repair(*t) for t in multi),"actual mixed-root repair sectors")
    print(sum(factor_multiplication(p,N,d,M,L,u,v) for p,N,(d,M,L),u,v in
              product((2,3,5),(1,2),((3,1,1),(4,1,1),(4,2,3),(5,1,2)),range(3),range(3))
              if u+v<d),"actual factorwise ambient Smith checks")
    print(sum(transition(p,N,d,M,L,a) for p,N,(d,M,L) in
              product((2,3,5),(1,2),((2,1,1),(3,1,1),(4,1,2),(4,2,3)))
              for a in range(1,d) if M==1 or (p,N)==(2,1)),"true moved-site marked transition checks")
    print(sum(shares(p,1,2,c) for p,c in product((2,3,5),(
          ((2,2),(4,6),(12,12)),
          ((4,6),(12,12),(12,24)),
          ((2,2),(4,4),(12,20)),
    ))),"strict mixed root-power checks")
    print(dual(),"exact cyclotomic primal and dual block pivots")
    print(coarsening(),"optimal whole-word coarsening membership censuses")
    print(selected_transition_depth(),"selected-branch marked transition depth controls")
