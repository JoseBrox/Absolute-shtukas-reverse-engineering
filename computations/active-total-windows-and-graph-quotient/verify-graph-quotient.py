#!/usr/bin/env python3
"""Finite exact interval, buffer, and same-form quadratic controls; no W rank inferred."""
from fractions import Fraction as Q
from itertools import product

lam,mu=Q(9999,10001),Q(200,10001)
assert lam*lam+mu*mu==1
tests=0
for t,r,n in product((Q(-31),Q(0),Q(19)),(Q(1,100),Q(1),Q(5)),(4,8,16)):
    tl,tu=t-r,t+r
    left=-r/2
    for j in range(n):
        a,b=left+r*Q(j,n),left+r*Q(j+1,n)
        wl,wu=(tl-lam*a)/mu,(tu-lam*b)/mu
        assert wu>wl
        for x,y in product((a,(a+b)/2,b),(wl,(wl+wu)/2,wu)):
            assert tl<=lam*x+mu*y<=tu
        tests+=1
# Buffer needed only at finite endpoints of an unbounded half-tail.
eps,L=Q(3,10),Q(4)
for l in (-15,-7,0,9,22):
    assert lam*(l-eps)+mu*L<l
    assert lam*(l+eps)-mu*L>l
# Same fixed forms; compare coupled graph quotient with independent minimizers.
metric=0
zeros=0
for a,b,g,h,k,d,x in product((Q(2),Q(4)),(Q(3),Q(5)),(-1,0,1),(-1,0,1),(-2,1),(-1,0,2),(1,3)):
    y=k*x
    aa=Q(5); bb=Q(7)
    assert a*aa>g*g and b*bb>h*h
    d0=-Q(g)*x/a
    e0=-Q(h)*y/b
    err=e0-d*d0
    q_ind=aa*x*x+2*g*x*d0+a*d0*d0+9*(bb*y*y+2*h*y*e0+b*e0*e0)
    coupled=-(Q(g)*x+9*h*y*d)/(a+9*b*d*d)
    q_graph=aa*x*x+2*g*x*coupled+a*coupled*coupled+9*(bb*y*y+2*h*y*d*coupled+b*d*d*coupled*coupled)
    penalty=9*err*err/(1/b+9*d*d/a)
    assert q_graph-q_ind==penalty
    assert (q_graph==q_ind)==(err==0)
    metric+=1
    zeros+=int(err==0)
print(f"{tests} exact synchronized common-total window bins and primitive-tail endpoint controls.")
print(f"{metric} exact coupled-vs-independent inherited real norm controls ({zeros} equality cases).")
