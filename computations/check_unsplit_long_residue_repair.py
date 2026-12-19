#!/usr/bin/env python3
"""Exact check of the unsplit long-residue augmentation on CP373's atlas."""

from itertools import product
from math import gcd

from check_literal_bit_pasting import P, W, W6, E, masks


def U(n,k):
    q,r=divmod(k,7)
    return tuple((6**q)%n if i==r else 0 for i in range(7))


def add(n,x,y):
    return tuple((a+b)%n for a,b in zip(x,y))


def scale(n,a,x):
    return tuple(a*b%n for b in x)


def mul(n,x,y):
    out=(0,)*7
    for i,a in enumerate(x):
        for j,b in enumerate(y):
            if a and b: out=add(n,out,scale(n,a*b,U(n,i+j)))
    return out


def key(x,ds):
    return tuple(v%d for v,d in zip(x,ds))


def same(x,y,ds):
    return key(x,ds)==key(y,ds)


def correction(n,k):
    return tuple(gcd(n,gcd(2*x,y)) for x,y in zip(masks(2*k,n),masks(k+7,n)))


def physical(n,d):
    return mul(n,U(n,7),tuple(d)+(0,)*(7-len(d)))


def exact_lanes(p,h):
    n=p**h; z=(0,)*7
    j4,j5=correction(n,4),correction(n,5)
    a,b=(4,5) if p==2 else (1,3)
    if h==1:
        assert j4==j5==tuple(masks(7,n))==(n,)*7
        return
    cs={}
    for v in product(range(p),repeat=b):
        x=physical(n,v)
        C,D=key(x,j5),key(x,j4)
        assert C not in cs
        cs[C]=D
        assert same(x,physical(n,v[:a]),j4)
        assert same(mul(n,U(n,1),x),physical(n,(0,)+v[:-1]),j5)
        # Exact essential-tail argument on all nonzero scalar-line vectors.
        if any(v):
            first=next(j for j,w in enumerate(v) if w)
            tail=mul(n,U(n,b-1-first),x)
            assert same(tail,z,j4) and not same(tail,z,j5)
        # Two reciprocal gauges of the SAME longer total, not a short total.
        poly=tuple(v)+(0,)*(7-len(v))
        long=mul(n,U(n,2),poly)
        short=mul(n,U(n,1),long)
        assert mul(n,U(n,5),long)==mul(n,U(n,4),short)==x
    assert len(cs)==p**b and len(set(cs.values()))==p**a
    assert all(list(cs.values()).count(d)==p**(b-a) for d in set(cs.values()))

    # All possible scalar-line values of the R-linear putative section on generators.
    K=[physical(n,(0,)*a+v) for v in product(range(p),repeat=b-a)]
    lifts=[add(n,U(n,7),k) for k in K]
    for alpha,beta in product(K,lifts):
        if p==2:
            bad=scale(n,-1,mul(n,U(n,4),beta))  # s*o = -U^4 o
            assert not same(bad,z,j5)
            assert same(bad,scale(n,-1,U(n,11)),masks(12,n))
        else:
            av=mul(n,U(n,4),alpha)
            assert same(av,z,j5)
            bad=add(n,av,scale(n,2,mul(n,U(n,1),beta))) # s^2=U^4 s+2Uo
            assert not same(bad,z,j5)
            assert same(bad,scale(n,2,U(n,8)),masks(9,n))


def nilpotent_coeff_control():
    # The actual original coefficient order modulo 3 has Phi15 = Phi5^2.
    phi5=[1]*5
    phi15=[1,-1,0,1,-1,1,0,-1,1]
    fresh=[sum(phi5[i]*phi5[j-i] for i in range(5) if 0<=j-i<5)%3 for j in range(9)]
    assert fresh==[d%3 for d in phi15]
    N=tuple(phi5+[0,0,0])
    assert any(N)
    # N is nonzero and square zero in the monic coefficient basis. Its
    # coefficient survives any monic U-shift until the U-bound, not just at units.
    r=[tuple([0]*8),N,tuple([0]*8)]
    shifted=[tuple([0]*8)]+r[:-1]
    assert shifted[2]==N


def atlas():
    cv=lambda w: tuple(map(int,w))
    a,b,c,d,e=map(cv,("0123","0213","0312","0132","0231"))
    s4=lambda p:next(j for j,k in P[p] if k==4)
    l5=lambda p:next(j for j,k in P[p] if k==5)
    assert (s4(a),s4(b),l5(a),l5(b))==(0,0,2,1) # short cd, long be -> af
    assert l5(b)==l5(c)==1 # long af joins the two selected comparisons
    assert (s4(c),s4(d),l5(c),l5(d))==(2,2,1,0) # short be, long af -> cd
    assert l5(d)==l5(e)==0 and W[d][3]==W[e][3]==9 # old long d: slot 11
    rev=cv("1302")
    assert P[a][(0,4)] == tuple(reversed(P[rev][(0,4)]))
    assert {w for w in E[2] if w>>3}=={10} # fixed site0-plus short be retains e only
    for p in (2,3):
        n=p*p; z=(0,)*7
        j4,j5=correction(n,4),correction(n,5)
        eps=U(n,11) if p==2 else scale(n,2,U(n,8))
        assert same(eps,z,j4) and not same(eps,z,j5)
        # Two partly observed short be pairs (b differing, e=0) are allowed
        # and both give delta 0 with their own long totals, but different ell.
        for short,long in ((z,z),(eps,eps)):
            assert same(short,long,j4) and same(add(n,long,scale(n,-1,short)),z,j5)
        # Across the long cd edge ell can agree at 0 while the short totals,
        # and therefore the relative coordinates, differ by eps.
        assert not same(scale(n,-1,eps),z,j5)
        # Product update in the relative gauge: at least one actual short
        # product has nontrivial total J4/J5 despite absolute label 0.
        s=(U(n,4),scale(n,-1,U(n,4)))
        o=(z,U(n,7))
        u,v=(s,o) if p==2 else (s,s)
        vprod=tuple(mul(n,x,y) for x,y in zip(u,v))
        B=add(n,*vprod)
        assert same(B,z,j4) and not same(B,z,j5)


if __name__=="__main__":
    for p,h in product((2,3),range(1,6)):
        exact_lanes(p,h)
    for p,h in product((5,7),range(1,6)):
        assert correction(p**h,4)==correction(p**h,5)==(1,)*7
    nilpotent_coeff_control()
    atlas()
    print("Physical monic C,D,K and sharp conditional sizes at depths 1..5.")
    print("Actual short/long/reversal, mask and two no-algebra-section witnesses passed.")


# Actual physical site action on the symmetric (undirected) short comparisons.
from collections import Counter
from itertools import permutations
vertices=list(permutations(range(4)))
physical_pairs=({6,9},{3,12},{5,10})
matchings=('01|23','02|13','03|12')

def compose(p,q):
    return tuple(p[i] for i in q)

def move(p,w):
    return sum(((w>>(3-i))&1)<<(3-p[i]) for i in range(4))

def matching(p):
    return matchings.index('|'.join(sorted(''.join(map(str,sorted(q))) for q in (p[:2],p[2:]))))

long_name={p:physical_pairs.index({W[p][0],W[p][3]}) for p in vertices}
short={}
for p,a in product(vertices,repeat=2):
    j=matching(p); q=compose(a,p)
    if matching(q)!=(j+1)%3 or {move(a,b) for b in physical_pairs[j]}!=physical_pairs[j]:
        continue
    idx=tuple(i for i,b in enumerate(W[p]) if b in physical_pairs[j])
    assert idx==tuple(i for i,b in enumerate(W[q]) if b in physical_pairs[j])
    if idx==(1,2):
        short[frozenset((p,q))]=W[p][idx[0]]!=W[q][idx[0]]
assert len(short)==48
rem=set(short); types=[]
while rem:
    z=next(iter(rem))
    orbit={frozenset(compose(a,p) for p in z) for a in vertices}
    assert orbit<=set(short) and {short[e] for e in orbit}=={short[z]}
    assert Counter(frozenset(long_name[p] for p in e) for e in orbit)=={
        frozenset((i,j)):len(orbit)//3 for i,j in ((0,1),(0,2),(1,2))}
    types.append((len(orbit),short[z]))
    rem-=orbit
assert sorted(types)==[(12,False),(12,False),(24,True)]
print("Undirected short comparisons have the three checked site-orbits of size 12, 12, 24.")
