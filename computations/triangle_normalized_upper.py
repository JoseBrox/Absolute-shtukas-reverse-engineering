#!/usr/bin/env python3
"""Exact checks for the three-color Laplace bound and triangle total cost."""
from random import Random
from math import prod
from cyclotomic_bit_atlas import smith
from two_row_parity import manual_smith
from four_edge_parity_torsion import relation_columns
from triangle_particle_torsion import partitions


def mark(rows):
    P=partitions(rows)
    r=len(rows)-1
    # Ensure full scalar row rank by collecting every partition block's edge.
    hist=[set() for _ in rows]
    for p in P:
        for cs in p:
            for a,b in zip(cs,cs[1:]):hist[a].add(b);hist[b].add(a)
    got={0};u=[0]
    while u:
        for v in hist[u.pop()]:
            if v not in got:got.add(v);u.append(v)
    if len(got)!=len(rows):return False
    # Read the triangle sectors without duplicating the outside bit.
    Q=relation_columns(len(rows),P,3)
    g=smith(Q)
    assert g==manual_smith(Q)
    U=relation_columns(len(rows),P,1)
    h=smith(U)
    assert h==manual_smith(U)
    # Triangle vacancy contributes its three-particle matrix plus only upper singleton pins on the triangle.
    # Those extra pins have only units; remove them using the number of tag variables.
    n=sum(len({R[i] for R in rows})-1 for i in range(3))
    from sympy import Matrix
    alph=[sorted({R[i] for R in rows if R[i]}) for i in range(3)]
    def markvec(R):return [int(R[i]==a) for i in range(3) for a in alph[i]]
    V=Matrix.hstack(*(Matrix(markvec(R)) for R in rows[1:]))
    v=smith(V);assert v==manual_smith(V)
    assert [a for a in v if a!=1]==[a for a in g if a!=1]
    t=sum(z%2==0 for z in v)
    assert [a for a in h if a!=1]==[2]*(r-len(v)+t)
    assert prod(v)**3<=3**len(v)
    assert (prod(v)*prod(h))**3<=3**(2*r)
    return True


if __name__=='__main__':
    from triangle_particle_torsion import double,recur
    from triangle_mahler_tail import build
    rng=Random(170177);cnt=0
    for _ in range(60):
        k=rng.randrange(5,14)
        rows=[(0,0,0),*(tuple(rng.randrange(4) for _ in range(3)) for _ in range(k))]
        # Add just enough singleton connectors to join the entire support.
        rows=list(dict.fromkeys(rows))
        while True:
            reached={0}
            while True:
                tags=[{rows[j][i] for j in reached} for i in range(3)]
                u={j for j,R in enumerate(rows) if any(R[i] in tags[i] for i in range(3))}
                if u==reached:break
                reached=u
            if len(reached)==len(rows):break
            j=next(j for j in range(len(rows)) if j not in reached)
            i=next(i for i in range(3) if rows[j][i]);R=[0,0,0];R[i]=rows[j][i]
            assert tuple(R) not in rows
            rows.append(tuple(R))
        cnt+=mark(rows)
    for m in (3,4,5,6):
        for cyclic in (False,True):cnt+=mark(double(m,cyclic)[0])
    for N in (10,16,24):cnt+=mark(recur(N)[0])
    for d,N in ((5,33),(8,21),(11,33),(17,39)):cnt+=mark(build(N,d))
    print(cnt,'connected triangle tables checked; all exact vacancy and one-particle Smith bounds passed.')
