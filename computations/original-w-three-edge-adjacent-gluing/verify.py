#!/usr/bin/env python3
"""Exact FZ geometry/column/capacity controls. No synthetic native rank."""
from fractions import Fraction as Q
from itertools import product

r=Q(1,192000000)
a0=Q(43,100); t0=Q(24,25)
# Variations of the exact DC balance, all in original normalized units.
d_a=Q(2,15);d_t=Q(23,60);d_u=Q(17,30)
assert 3*d_a+d_t<3*d_u
assert 2*d_a/d_u<Q(23,34)
assert d_t/d_u==Q(23,34)
assert 3*d_a/d_u==Q(12,17)
assert Q(23,34)+Q(12,17)==Q(47,34)<2-Q(1,8192)
print("Exact root-bracket, one-sided monotone bounds and positive full middle-overlap margin.")

def interval(xs,tau):
    return min(xs)-tau, max(xs)+tau
def geom(pts,tau):
    return (interval([x[0] for x in pts],tau),
            (max(x[1] for x in pts)+tau,min(x[1] for x in pts)-tau))
count=0
for ds,ls,ts in product(range(5,25),range(8,20),(-1,0,1)):
    delta=r/2**ds
    lam=min(r/129,delta/9)/ls
    eta=lam/32
    theta=eta*ts/8
    tau=-r+theta
    l0=(a0-2*r,t0); r0=(a0+2*r,t0)
    l1=(a0-delta,t0+r-lam/2)
    r1=(a0+3*r,t0-r+lam/2)
    h0=(a0-r-theta,a0+r+theta)
    h1=(a0+r-delta-theta,a0+r+theta)
    h2=(a0+r-delta-theta,a0+2*r+theta)
    t_A=(t0-r+theta,t0+r-theta)
    t_B=(t0-lam/2+theta,t0+r-theta)
    t_C=(t0-lam/2+theta,t0+lam/2-theta)
    assert geom((l0,r0),tau)==(h0,t_A)
    assert geom((r0,l1),tau)==(h1,t_B)
    assert geom((l1,r1),tau)==(h2,t_C)
    assert geom((l0,r0,l1),tau)==(h0,t_B)
    assert geom((r0,l1,r1),tau)==(h2,t_C)
    assert geom((l0,r0,l1,r1),tau)==((h0[0],h2[1]),t_C)
    assert h1==(max(h0[0],h2[0]),min(h0[1],h2[1])) and h1[0]<h1[1]
    assert h1[1]-h1[0]==delta+2*theta>0 and t_C[1]-t_C[0]==lam-2*theta>0
    d1=(a0-r-delta/8,a0-r+delta/8);d2=(a0+r-2*delta,a0+r+delta/8)
    assert d1[0]<h0[0]<d1[1] and d2[0]<h1[0]<h1[1]<d2[1]
    J=(a0-r/8,a0+r/8);I=(t0+11*r/16,t0+13*r/16)
    assert h0[0]<J[0]<J[1]<h2[0]
    assert t_B[0]<I[0]<I[1]<t_B[1] and J[1]<I[0]
    assert t0-lam<t_C[0]<t_C[1]<t0+lam<I[0]
    assert (d1[1]-d1[0])+(d2[1]-d2[0])<3*delta
    count+=1
print(f"{count} exact actual endpoint controls; all three heads and both adjacent overlaps positive.")

B=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
n=0
for mod in (2,3,7,9,27):
    for x,z,d in product(range(mod),repeat=3):
        p=(z-d+1)%mod; w=(2*x-z+1)%mod
        lift=(3*d,x-z+d,-6*d,p,z+2*d,w-3*z)
        assert tuple(sum(c[j]*v for c,v in zip(B,lift))%mod for j in range(3))==(x,p,w)
        n+=1
print(f"{n} exact full original-column row substitutions; no native projection rank simulated.")
assert 1-Q(6,5)*Q(1,10)-Q(4,5)*Q(1,100)==Q(109,125)>0
assert {(3*i)%9 for i in range(3)}=={0,3,6}
print("Strict residual-capacity budget and injective first-to-paid-third layer passed.")
