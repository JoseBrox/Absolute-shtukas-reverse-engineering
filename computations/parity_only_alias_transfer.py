#!/usr/bin/env python3
"""Check exact parity-only alias transfers with actual occupancy Smith forms."""
from cyclotomic_bit_atlas import smith
from two_row_parity import manual_smith
from four_edge_parity_torsion import relation_columns
from triangle_particle_torsion import partitions,double,recur
from triangle_mahler_tail import build
from triangle_depth_blocks import rows,PROGRAMS
from k4_pinned_transfer import E


def check(records):
    old=list(records);new=list(old)
    for i in range(3):
        x=max(c[0] for c in new)+1;z=max(c[2] for c in new)+1
        new.extend(((1,0,z),(x,0,z)))
    oldpart=partitions(old);newpart=partitions(new)
    wholepart=[a[:] for a in newpart];n=len(new)
    for i in range(3):
        j=n-6+2*i
        wholepart[E.index((i,3))]=[(j,j+1)]+[(s,) for s in range(n) if s not in (j,j+1)]
    for k in range(5):
        S=[relation_columns(len(old),oldpart,k),relation_columns(n,newpart,k),relation_columns(n,wholepart,k)]
        lists=[]
        for M in S:
            d=smith(M);assert d==manual_smith(M);lists.append([x for x in d if x!=1])
        assert lists[0]==lists[1]==lists[2],(k,lists)


if __name__=='__main__':
    for m in (3,4,5,6):
        for cyclic in (False,True):check(double(m,cyclic)[0])
    check(recur(19)[0]);check(build(21,8))
    check(rows(PROGRAMS[2][0],1));check(rows(PROGRAMS[3][0],2))
    print('180 complete integral occupancy Smith checks agree for 12 parity-only six-edge alias transfers.')
