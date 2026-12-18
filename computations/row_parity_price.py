#!/usr/bin/env python3
"""Independent occupancy checks for the row bounds and finite-group encoders."""
from itertools import combinations
from random import Random
from math import prod
from sympy import Matrix,eye,zeros
from check_parity_weighted import smith
from check_parity_two_row import manual_smith
from four_edge_parity_torsion import relation_columns,parity_upper

E=list(combinations(range(4),2))


def partition(names,graph,side):
    classes={}
    for i,x in enumerate(names):
        y=('used',graph[x][side]) if x in graph else ('unused',i)
        classes.setdefault(y,[]).append(i)
    return list(map(tuple,classes.values()))


def fan(m,cyclic):
    nx=lambda i:f'x{i}'
    nu=lambda i:f'u{i}'
    nv=lambda i:f'v{i}'
    nw=lambda i:f'w{i}'
    names=['a']+[nx(i) for i in range(m+1)]+[f'{g}{i}' for g in 'uvw' for i in range(m)]
    g1={'a':(0,-1)};g2={'a':(0,-1)};g3={}
    for i in range(m):
        g1.update({nx(i):(0,i),nv(i):(i+1,i),nu(i):(i+1,-1)})
        g2.update({nx(i):(0,i),nu(i):(i+1,i),nw(i):(i+1,-1)})
        g3.update({nx(i):(0,i),nw(i):(i+1,i),nv(i):(i+1,i+1)})
    g3[nx(m)]=(0,m);g1[nx(m)]=g1['x0' if cyclic else 'a']
    pairs=[[partition(names,g,t) for t in (0,1)] for g in (g1,g2,g3)]
    p=[pairs[0][0],pairs[1][0],pairs[2][0],pairs[2][1],pairs[1][1],pairs[0][1]]
    assert len(names)==4*m+2
    return len(names),p


def parallel(m,cyclic,total=False):
    a=0
    names=[a];c=['a'];g={a:(-1,-1)}
    for i in range(m):
        p=len(names);names.extend(range(p,p+3))
        c.extend([f'x{i}', 'a' if total else f'x{(i+1)%m if cyclic else i+1}', f'x{i}'])
        g.update({p:(-1,i),p+1:(i,i),p+2:(i,-1)})
    if not cyclic and not total:
        x=len(names);names.append(x);c.append(f'x{m}');g[x]=g[a]
    A,B=[partition(names,g,t) for t in (0,1)]
    groups={}
    for x,g in enumerate(c):groups.setdefault(g,[]).append(x)
    M=list(map(tuple,groups.values()))
    zero=[(i,) for i in names]
    return len(names),[A,M,zero,zero,M,B]


def odd(z):
    while z%2==0:z//=2
    return z


def fan_check():
    for m in (1,2,3,4,5,7,9,13):
        for cyclic in (False,True):
            n,p=fan(m,cyclic);T=relation_columns(n,p,1);z=smith(T)
            assert z==manual_smith(T)
            assert prod(map(odd,z))==odd(3**m-int(cyclic)),(m,cyclic,z)
    print('16 square-fan Smith forms: actual odd one-particle torsion agrees in two integer algorithms.')


def parallel_check():
    for m in range(1,7):
        for cyclic,total in ((True,False),(False,False),(True,True)):
            n,p=parallel(m,cyclic,total);dds=[]
            for k in range(5):
                T=relation_columns(n,p,k);d=smith(T);assert d==manual_smith(T);dds.extend(d)
            mass=4**m if total else (2**m-1 if cyclic else 2**(m+1))
            assert prod(dds)==mass,(m,cyclic,total,dds)
    print('90 occupancy Smith checks agree for 18 common-anchor coefficient presentations.')


def cographic():
    G=list(product_parts(3))
    # K_{3,3}, delete one vertex row. Choose a standard spanning tree.
    M=Matrix([[int(j==a)-int(j==b) for a,b in G] for j in range(1,6)])
    pivot=[0,1,2,3,6];rest=[i for i in range(9) if i not in pivot]
    P=M[:,pivot];assert abs(P.det())==1
    D=P.inv()*M[:,rest]
    C=Matrix.hstack(-D.T,eye(4))
    return [tuple(map(int,C[:,j])) for j in range(9)]


def product_parts(m):
    return [(u,v) for u in range(m) for v in range(m,2*m)]


def controls():
    rng=Random(153154)
    for r in (2,3,4,5,6):
        graphic=[tuple(int(i==a)-int(i==b) for i in range(1,r+1)) for a,b in combinations(range(r+1),2)]
        choices=[graphic]+([cographic()] if r==4 else [])
        for dirs in choices:
            for _ in range(8):
                assigned=[rng.sample(dirs,rng.randrange(1,len(dirs)+1)) for e in E]
                val=1
                for k in range(5):
                    cols=[Matrix.vstack(*(b*v for b in a)) for e,ds in zip(E,assigned)
                          for a in ds for v in parity_upper(*e,k)]
                    M=Matrix.hstack(*cols) if cols else zeros(sum(i.bit_count()==k for i in range(16))*r,0)
                    ds=smith(M);val*=prod(ds)
                actual=Matrix.hstack(*(Matrix(a) for ds in assigned for a in ds)).rank()
                assert val<=2**(7*actual)
    print('48 graphic/cographic TU profile controls obey the analytic row-normalized bound.')


if __name__=='__main__':
    fan_check();parallel_check();controls()
