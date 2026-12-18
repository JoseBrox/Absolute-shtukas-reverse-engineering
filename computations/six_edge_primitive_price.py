#!/usr/bin/env python3
"""Actual old+tree alias decomposition and primitive simultaneous control."""
from itertools import product,combinations
from math import gcd
from sympy import Matrix,eye,zeros,diag
from cyclotomic_bit_atlas import high_columns,smith
from two_row_parity import manual_smith
from four_edge_parity_torsion import parity_upper
from triangle_particle_torsion import double,partitions
from triangle_depth_blocks import rows,PROGRAMS
from triangle_mahler_tail import build,polynomial_form
from primitive_parity_minor_bound import saturation

E=list(combinations(range(4),2)); S=14


def cat(cols,n):
    return Matrix.hstack(*cols) if cols else zeros(n,0)


def joins(n,P,k,states=None):
    W=[i for i in range(16) if i.bit_count()==k]
    I=[];J=[]
    for h,(e,p) in enumerate(zip(E,P)):
        state=states[h] if states else 1
        H=parity_upper(*e,k) if state==1 else (list(eye(len(W)).columnspace()) if state==2 else [])
        C=[]
        for block in p:
            for a,b in zip(block,block[1:]):
                d=[int(j==a)-int(j==b) for j in range(1,n)]
                C.extend(Matrix.vstack(*(x*v for x in d)) for v in H)
        (J if 3 in e else I).extend(C)
    T=[]
    if S in W:
        for i in range(n-1):
            t=zeros(len(W)*(n-1),1);t[i*len(W)+W.index(S)]=1;T.append(t)
    return tuple(cat(xs,len(W)*(n-1)) for xs in (I,J,T))


def split_coeff(old):
    new=list(old);a=len(old);x,y,z=old[0]
    for i in range(3):
        q=max(t[2] for t in new)+1;p=max(t[0] for t in new)+1
        new.extend(((x,y,q),(p,y,q)))
    n=len(new);T=eye(n-1)
    for i in range(3):
        # Column h_i stays r_i - prototype, column a_i is r'_i - r_i.
        T[a-1+2*i,a+2*i]=-1
    assert T.det()==1
    P=partitions(new)
    for i in range(3):
        b=a+2*i
        P[E.index((i,3))]=[(b,b+1)]+[(s,) for s in range(n) if s not in (b,b+1)]
    # Independently inspect exact integral coefficient spaces in the new basis.
    Pold=partitions(old)
    for k,e in enumerate(E):
        actual=[];expected=[]
        for block in P[k]:
            for j,l in zip(block,block[1:]):actual.append(Matrix([int(i==j)-int(i==l) for i in range(1,n)]))
        if 3 not in e:
            for block in Pold[k]:
                for j,l in zip(block,block[1:]):expected.append(Matrix([int(i==j)-int(i==l) for i in range(1,n)]))
        for i in range(3):
            if e in ((0,1),(0,2),(i,3)):expected.append(T[:,a+2*i])
            if e in ((0,2),(1,2)):expected.append(T[:,a-1+2*i])
        A=cat(actual,n-1);B=cat(expected,n-1)
        assert A.rank()==B.rank()==Matrix.hstack(A,B).rank()
        assert all(s==1 for s in smith(A)) and all(s==1 for s in smith(B))
    return new,P


def output(I,J,T,c,dual=False):
    a,b,w=I.cols,J.cols,T.cols;N=I.rows
    A=Matrix.hstack(I,J,-c*T)
    P=Matrix.vstack(Matrix.hstack(zeros(N,a),J,zeros(N,w)),
                    Matrix.hstack(zeros(w,a+b),eye(w)))
    # Apply the asserted single row subtraction (here on the shown actual lattice).
    reduced=Matrix.vstack(A-P[:N,:]+c*T*P[N:,:],P)
    assert reduced==diag(I,J,eye(w))
    Y=P*saturation(A)[1]
    d=smith(Y)
    if dual:assert d==manual_smith(Y)
    return d


def check(old,g,which=(0,1,2)):
    new,P=split_coeff(old);n=len(new);r=n-1
    for k in range(5):
        I,J,T=joins(n,P,k)
        for c in which:
            if k!=3 and c!=0:continue
            d=output(I,J,T,c,dual=True)
            expected=([a//gcd(a,c) for a in g if a//gcd(a,c)>1] if k==3 else [])
            assert [v for v in d if v!=1]==expected,(n,k,c,d,expected)
            assert len(d)==[0,0,6,r+9,3][k],(n,k,c,len(d))
    # Pure spectator overlap (no T) is also checked with its actual kernel.
    total=0
    for k in range(5):
        I,J,T=joins(n,P,k)
        d=smith(Matrix.hstack(zeros(I.rows,I.cols),J)*saturation(Matrix.hstack(I,J))[1])
        assert all(v==1 for v in d)
        total+=len(d)
    assert total==18


def channels():
    # One scalar coordinate, two original triangle edges and at most one attachment.
    # Check every half/full/empty pattern for every actual alias channel.
    for i in range(4):
        for s in product(range(3),repeat=(3 if i<3 else 2)):
            for k in range(5):
                N=sum(x.bit_count()==k for x in range(16));W=[x for x in range(16) if x.bit_count()==k]
                eta=[(0,1),(0,2),(i,3)] if i<3 else [(0,2),(1,2)]
                def cut(e,t):
                    return parity_upper(*e,k) if t==1 else list(eye(N).columnspace()) if t==2 else []
                I=cat(cut(eta[0],s[0])+cut(eta[1],s[1]),N)
                J=cat(cut(eta[2],s[2]) if i<3 else [],N)
                T=eye(N)[:,W.index(S)] if S in W else zeros(N,0)
                assert all(d==1 for d in smith(Matrix.hstack(I,J)))
                if k==3:
                    for c in (0,1,2):assert all(d==1 for d in output(I,J,T,c))


if __name__=='__main__':
    for m,cyc in ((3,True),(4,False)):
        old,q=double(m,cyc);check(old,[q])
    old=rows(PROGRAMS[2][0],1);check(old,[47])
    # A finite instance in the eventual Mahler regime where slot-zero indeed surjects.
    d,N=8,21;old=build(N,d);g=polynomial_form(N,d)
    check(old,g,(0,1))
    channels()
    print('Four full six-edge primitive controls and 90 tree status patterns passed; same raw stacks and distinct exact output charges.')
