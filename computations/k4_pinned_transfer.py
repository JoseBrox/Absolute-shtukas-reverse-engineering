#!/usr/bin/env python3
"""Independent exact controls for opposite K4 and pinned/attached transfer."""
from itertools import combinations
from random import Random
from sympy import Matrix,ZZ,eye,zeros
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp
from cyclotomic_bit_atlas import smith
from two_row_parity import manual_smith
from four_edge_parity_torsion import parity_upper,relation_columns
from triangle_particle_torsion import double,partitions
from triangle_mahler_tail import build,polynomial_form

E=list(combinations(range(4),2))


def layer(n,P,k,pins=None):
    W=[i for i in range(16) if i.bit_count()==k];cols=[]
    for e,p in zip(E,P):
        V=parity_upper(*e,k)
        for mask in (pins or {}).get(e,[]):
            if mask in W:
                v=zeros(len(W),1);v[W.index(mask)]=1;V.append(v)
        for block in p:
            for a,b in zip(block,block[1:]):
                d=[int(j==a)-int(j==b) for j in range(1,n)]
                cols.extend(Matrix.vstack(*(x*v for x in d)) for v in V)
    return Matrix.hstack(*cols) if cols else zeros((n-1)*len(W),0)


def nonunits(M,dual=True):
    s=smith(M)
    if dual:assert s==manual_smith(M)
    return [i for i in s if i!=1]


def pins():
    return {f:[1<<i,(1<<i)|(1<<3)] for i in range(3)
            for f in [tuple(j for j in range(3) if j!=i)]}


def columns2(p):
    for block in p:
        for i,j in zip(block,block[1:]):
            yield (1<<i)^(1<<j)


def rank2(columns):
    piv={}
    for v in columns:
        while v:
            i=v.bit_length()
            if i not in piv:piv[i]=v;break
            v^=piv[i]
    return len(piv)


def pmap(rows,q):
    p=partitions(rows)
    A,B,C=p[0],p[1],p[3]
    sym=[A,B,C,C,B,A]
    h=nonunits(relation_columns(len(rows),p,1));g=[q] if q>1 else []
    expect=[[],h,g,[],[]]
    for k in range(5):assert nonunits(layer(len(rows),sym,k))==expect[k]
    expect=[[],g,g+g,g,[]]
    for k in range(5):assert nonunits(layer(len(rows),p,k,pins()))==expect[k]


def full_opposite():
    rng=Random(178179)
    for n in range(3,9):
        for _ in range(6):
            def part():
                d={}
                for x in range(n):d.setdefault(rng.randrange(n//2+1),[]).append(x)
                return list(d.values())
            P=[[list(range(n))]]+[part() for _ in range(4)]+[[list(range(n))]]
            B=list(columns2(P[1]))+list(columns2(P[4]));C=list(columns2(P[2]))+list(columns2(P[3]))
            t=rank2(B)+rank2(C)-rank2(B+C)
            for k,q in enumerate([[],[2]*t,[],[],[]]):assert nonunits(layer(n,P,k))==q
    print('36 full-opposite-edge profiles: all exact integer Smith controls passed.')


def transfer(m,cyclic,loss_j=None):
    rows,q=double(m,cyclic);rows=list(rows);extras={}
    if loss_j is not None:
        # Difference between the (X_j,0,Z_j) record and baseline.
        extras[(1,3)]=(0,1+3*loss_j)
    for i in range(3):
        if (i,3) in extras:continue
        u=max(R[0] for R in rows)+1;z=max(R[2] for R in rows)+1
        a=len(rows);rows.extend(((1,0,z),(u,0,z)))
        extras[(i,3)]=(a,a+1)
    n=len(rows);p=partitions(rows)
    for f,pair in extras.items():p[E.index(f)]=[pair]+[(j,) for j in range(n) if j not in pair]
    if loss_j is None:expect=[[],[q],[q,q],[q],[]]
    else:
        g=2**loss_j;expect=[[],[q],[x for x in [g,q] if x>1],[g] if g>1 else [],[]]
    for k in range(5):
        d=nonunits(layer(n,p,k,pins()))
        assert d==expect[k],(m,k,d,expect[k])


def member(M,N):
    D,U,T=smith_normal_decomp(DomainMatrix.from_Matrix(M).convert_to(ZZ))
    d=D.diagonal();r=sum(bool(x) for x in d)
    U=U.to_Matrix();C=U*N
    assert all(int(C[i,j])%int(d[i])==0 for i in range(r) for j in range(C.cols))
    assert all(C[i,j]==0 for i in range(r,C.rows) for j in range(C.cols))


def split_maps():
    for m in (3,4,5):
        rows,_=double(m,False);n=len(rows);P=partitions(rows)
        # Add all three spectator supports as alias roots (full combined rank is unchanged).
        for i in range(3):
            u=max(R[0] for R in rows)+1;z=max(R[2] for R in rows)+1
            rows.extend(((1,0,z),(u,0,z)))
        n=len(rows);P=partitions(rows)
        for i in range(3):
            a=n-6+2*i
            P[E.index((i,3))]=[(a,a+1)]+[(j,) for j in range(n) if j not in (a,a+1)]
        pin={e:[15^((1<<e[0])|(1<<e[1]))] for e in E}
        C2,C3=layer(n,P,2,pin),layer(n,P,3)
        W2=[x for x in range(16) if x.bit_count()==2];W3=[x for x in range(16) if x.bit_count()==3]
        r=n-1;F=zeros(4*r,6*r)
        for j,w in enumerate(W2):
            for i,z in enumerate(W3):
                if z|w==z: # vacancy site belongs to the absent pair of w
                    for a in range(r):F[4*a+i,6*a+j]=1
        S=F.T
        member(C3,F*C2);member(C2,S*C3);member(C3,F*S-2*eye(4*r))
    print('Nine exact lattice containments for F,S and FS−2I passed.')


def aliases():
    def pair(rows,h,x,k):
        y=max(r[k] for r in rows)+1;a=[0,0,0];a[h]=x;a[k]=y;rows.append(tuple(a))
        return y
    def target(rows,h,x,j,k):
        if h==j:
            pair(rows,h,x,k);return len(rows)-1
        ell=next(t for t in range(3) if t not in (h,j))
        z=pair(rows,h,x,ell)
        xx=pair(rows,ell,z,j)
        if ell!=k:pair(rows,j,xx,k)
        return len(rows)-1
    m=3;g=2;q=2**m
    for h in range(3):
        for j in range(3):
            for k in range(3):
                if j==k:continue
                rows,_=double(m,False);rows=list(rows)
                a=target(rows,h,2,j,k);i=next(t for t in range(3) if t not in (j,k))
                P=partitions(rows);n=len(rows)
                P[E.index((i,3))]=[(0,a)]+[(s,) for s in range(n) if s not in (0,a)]
                for b,T in enumerate(([],[q],[g,q],[g],[])):
                    assert nonunits(layer(n,P,b,pins()))==T,(h,j,k,b)
    print('18 cross-slot unit-alias depth-transfer profiles passed.')

if __name__=='__main__':
    for m in (3,4,5,6):
        for cyclic in (False,True):
            rows,q=double(m,cyclic);pmap(rows,q)
        transfer(m,True);transfer(m,False);transfer(m,False,m//2)
    for d,N in ((5,33),(8,21),(11,33)):
        rows=build(N,d);p=partitions(rows);g=polynomial_form(N,d)
        A,B,C=p[0],p[1],p[3];P=[A,B,C,C,B,A]
        assert nonunits(layer(len(rows),P,2))==g
        for k in (3,4):assert nonunits(layer(len(rows),P,k))==[]
    print('Eight symmetric and pinned families, twelve full-K4 attachments, three periodic controls passed.')
    full_opposite();split_maps();aliases()
