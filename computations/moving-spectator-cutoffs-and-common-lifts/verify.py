#!/usr/bin/env python3
"""Exact AP27BS bounds and finite named-source controls (no Gaussian simulation)."""
from fractions import Fraction as Q
from itertools import product

B = Q(1, 48000)
d = B / 1000
density = Q(2, 5)
gu = Q(1, 2) - 2*d*density, Q(1, 2) + 2*d*density
gt = Q(2, 3) - 8*d*density, Q(2, 3) + 8*d*density
assert Q(49, 100) < gu[0] < gu[1] < Q(51, 100)
assert Q(65, 100) < gt[0] < gt[1] < Q(68, 100)
assert (3-Q(15, 40)-gu[1])/(gt[1]+Q(3, 20)) > 2
assert (3-gu[0])/gt[0] < 4
assert 4*d*density < B
assert Q(78,100)*3-Q(1,2)-10*d > 0
assert Q(78,100)-Q(7,10) == Q(8,100)
assert Q(1,2)-5*d > 0
assert 10-Q(1,2)-Q(65,32)-2 > 5
assert 10+Q(1,2)+Q(65,32)+2 < 15
assert Q(3,2)+1+Q(1,32)+1+Q(1,2) < 5
assert -Q(8,100)+d/64 < -5*d
assert 10+Q(1,16)+Q(1,32) < 10+Q(1,4)
assert 10-Q(1,16)+Q(1,2)-Q(1,16) == 10+Q(3,8)
assert Q(5,16) < Q(3,8)
print("exact true-cut derivative, positive-reference, spectator and separated-projector margins passed")

# Finite coefficient/same-frame cells only: slope 3+x/8 represents a
# rational ordered control, not a discretization of the implicit true arc.
xs = tuple(Q(i,2) for i in range(-2,3))
sgns = (1,-1)
def shifts(x):
    t = x*(3+x/8)
    return 0,0,x,-x,t,-t
def signed_value(x,r,sign):
    return x/2-sign*x-shifts(x)[r]
def chosen(allowed):
    vals = {(r,s): max(signed_value(x,r,s) for x in allowed)
            for r in range(6) for s in sgns}
    reads = {next(x for x in allowed if signed_value(x,r,s)==v)
             for (r,s),v in vals.items()}
    assert len(reads)<=12
    return vals,reads
total=0
for mask in range(1,1<<len(xs)):
    fam=tuple(x for j,x in enumerate(xs) if mask>>j&1)
    vals, reads=chosen(fam)
    assert chosen(reads)[0]==vals
    for xi,omega in product((Q(-1),Q(-1,2),Q(0),Q(1,2),Q(1)),repeat=2):
        for r in range(6):
            limits=[10-omega-s*xi+vals[r,s] for s in sgns]
            eff=min(limits)
            assert (limits[0]<=limits[1]) == (xi>=(vals[r,1]-vals[r,-1])/2)
            for z in (eff-Q(1,16),eff,eff+Q(1,16),10-omega):
                brute=any(all(z >= 10-omega-s*xi+signed_value(x,r,s)
                              for x in fam) for s in sgns)
                assert brute==(z>=eff)
                total+=1
print(total, "exact finite common-literal sign-envelope tests passed")

cell_count=0
saw=set()
for xi,y,z in product((Q(-3,4),Q(-1,8),Q(0),Q(1,8),Q(3,4)),repeat=3):
    U=xi+y>=-Q(1,2)
    V=-xi+z>=-Q(1,2)
    saw.add((U,V))
    for f,g in [(xs[:3],xs[2:]),(xs[::2],xs[1::2]),(xs[-1:],xs[:1])]:
        if not (U or V):
            continue
        fv,fr=chosen(f); gv,gr=chosen(g)
        required=set(f if U else ())|set(g if V else ())
        selected=set(fr if U else ())|set(gr if V else ())
        assert len(selected)<=24 and chosen(required)[0]==chosen(selected)[0]
        if U and V:
            for tag in fv:
                assert chosen(required)[0][tag]==max(fv[tag],gv[tag])
        cell_count+=1
assert {(True,True),(True,False),(False,True)}<=saw
print(cell_count, "exact coupled two-restriction family/overlap controls passed")

gap=0
mid=Q(10)+Q(9,32)
for xi,omega in product(tuple(Q(i,128) for i in range(-8,9)),repeat=2):
    indiv=[10-omega+x/2-abs(xi+x) for x in xs]
    common=min(10-omega-s*xi+max(x/2-s*x for x in xs) for s in sgns)
    assert max(indiv)<mid<common
    gap+=1
print(gap, "exact same-target individual-versus-common score-gap cells passed")

# Native ordered three-row coefficients on a small integral marked control:
# early/middle P,R coordinate splits and a genuinely oblique terminal Q.
def add(*v):return tuple(map(sum,zip(*v)))
def mul(c,v):return tuple(c*x for x in v)
Q3=(1,-2,1,1)
strict=0
for a,b,c,i,j,k,l in product(range(-1,2),repeat=7):
    A=(a,0,0,0); Bv=(0,b,i,j); C=(c,k,0,0)
    D=(0,0,l,i); E=(i,j,k,0); F=mul(l,Q3)
    y1=add(A,Bv,C,E); y2=add(mul(2,A),C,D); y3=add(C,mul(3,E),F)
    W=add(y3,mul(-y3[-1],Q3))
    assert W==add(C,mul(3,E))
    z=add(mul(-3,y1),mul(2,y2),W)
    assert z[0]==a
    for p,h in ((2,1),(2,3),(3,1),(3,2),(7,1),(7,3)):
        mod=p**h
        assert (z[0]-a)%mod==0
        # The b1 target with first coordinate a cannot be supplied by
        # any source in the A=0 grade unless it vanishes in this sort.
        assert ((-3*a+4*a)%mod==0)==(a%mod==0)
        strict+=1
print(strict, "exact division-free original full-row and raw depth controls passed")

# One-slot native complement algebra control, not the AV density proof.
R=(0,1); q=(1,1)
projected=add(R,mul(-1,q))
assert projected==(-1,0)
for p,h in ((2,1),(3,1),(3,2),(7,3)):
    assert projected[0]%(p**h)!=0
print("exact opposite-complement separation and first-3 digit control passed")
