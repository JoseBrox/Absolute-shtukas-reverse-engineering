#!/usr/bin/env python3
"""Finite packet sizes, marking-independent kernels and Smith/state contrast."""
from math import prod
from itertools import product
from check_elliptic_kummer_compressed_marking import group,mul,inv
from check_elliptic_picard_kummer_smith import simplex,alternating_node

def crt(values,mods):
    n=prod(mods)
    return sum(v*(n//m)*pow(n//m,-1,m) for v,m in zip(values,mods))%n

def row(n,g):
    a,b,u=g
    return (1,u,a,b)

def coherent_rows(mods,D):
    n=prod(mods)
    for i,j,k in simplex(3,D):
        local=[]
        for m in mods:
            p=next(p for p in range(2,m+1) if m%p==0)
            if p==2:
                local.append((j%m,(i+k-j)%m,(1+2*k)%m))
            else:
                local.append((j%m,(k-j)%m,alternating_node(i,p)%m))
        joint=tuple(crt(vals,mods) for vals in zip(*local))
        yield joint,local

def packet_tests():
    widths=((4,3),(8,3),(4,9),(4,3,5),(2,3,5),(9,5))
    singles=blocks=coherent=0
    for mods in widths:
        n=prod(mods)
        g=group(n)
        gset=set(g)
        counts={}
        for m,t in ((m,{}) for m in [*mods,n]):
            for x in g:
                u=tuple(a%m for a in x)
                t[u]=t.get(u,0)+1
            assert set(t)==set(group(m))
            assert set(t.values())=={len(g)//len(group(m))}
            counts[m]=t
        for x,local in coherent_rows(mods,2):
            assert x in gset
            assert x in counts[n] and counts[n][x]==1
            for m,target in zip(mods,local):
                assert counts[m][target]*len(group(m))==len(g)
                for candidate in (s for s in g if tuple(a%m for a in s)==target):
                    actual=mul(m,target,inv(m,tuple(a%m for a in candidate)))
                    assert row(m,actual)==(1,1,0,0)
                singles+=1
            blocks+=1
            coherent+=1
    return singles,blocks,coherent

def exact_kernels():
    count=0
    for m,gis in ((4,((0,0,1),(0,0,3),(1,0,1),(0,1,1))),
                   (3,((0,0,1),(0,0,2),(1,0,1),(0,1,1)))):
        group_m=group(m)
        vectors=list(product(range(m),repeat=4))
        def ksize(rr):
            return sum(all(sum(x*y for x,y in zip(r,t))%m==0 for r in rr)
                       for t in vectors)
        original=ksize([row(m,gi) for gi in gis])
        assert original==(2 if m==4 else 1)
        for source in group_m:
            rows=[row(m,mul(m,gi,inv(m,source))) for gi in gis]
            assert ksize(rows)==original
            count+=1
    return count

def same_smith_different_images():
    a=((1,0,0),(1,1,0),(1,0,1))
    b=((1,0,0),(1,1,0),(1,1,1))
    def vol(r):
        return ((r[1][1]-r[0][1])*(r[2][2]-r[0][2])-
                (r[2][1]-r[0][1])*(r[1][2]-r[0][2]))
    assert vol(a)==vol(b)==1
    m=16
    images=lambda r:[len({(row[1]*t)%m for t in range(m)}) for row in r]
    assert images(a)==[1,16,1] and images(b)==[1,16,16]

if __name__=="__main__":
    print("prime packets, full packets, coherent row controls:",packet_tests())
    print("arbitrary-source joint-kernel controls:",exact_kernels())
    same_smith_different_images()
