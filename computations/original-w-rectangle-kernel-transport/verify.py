#!/usr/bin/env python3
"""BK exact W rectangle margins and native marked finite controls."""
from fractions import Fraction as Q
from itertools import product
from math import gcd

b=Q(1,48000)
d=b
e=d/1000
assert (Q(1,3)-2*b)/(Q(5,2)+2*b)>Q(1,8)
assert (Q(1,3)+2*b)/(Q(5,2)-2*b)<Q(1,6)
assert (Q(2,3)-2*b)/(Q(5,2)+2*b)>Q(1,4)
assert (Q(2,3)+2*b)/(Q(5,2)-2*b)<Q(1,3)
assert (e+d/2)/3 < Q(2,3)*(d/3)
assert (e+d/2)*Q(2,5)<b
assert Q(11,200)+Q(1,3)+Q(1,3000)<Q(389,1000)
assert 2*e<9*d/200 and 3*d/100<9*d/200 and 12*d/25>Q(389,1000)*d
assert Q(27,100)>Q(389,1000)*d
assert 2*Q(22,7)*3<25
for N in (2,3,7,100,10_000):
    rad=d/(200*(N-1))
    flo=(N*Q(78,100)+d/20)/(N-1)-Q(7,10)-rad
    assert flo>0
rc=0
for pa,pt,a,t,r in product((Q(1,8),Q(1,7),Q(1,6)),(Q(1,4),Q(4,15),Q(1,3)),
                           (-e,0,e),(-d/2,-d/100,0,d/100,d/2),(-11*d/200,-9*d/200)):
    tau=r+pa*(a-e)+pt*(t-d/2)
    assert -Q(389,1000)*d<tau<=-9*d/200
    assert -2*e>tau
    if t<=0: assert -d/50-t>tau
    if t>=0: assert t-d/50>tau
    if abs(t)<=d/100: assert -abs(t)-d/50>tau
    if t==d/2: assert d/50-t<tau
    rc+=1
print(f"{rc} exact two-parameter compensation and actual relay/exclusion margin controls passed")

R=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
assert sum(x*x for c in R for x in c)==21
dim=5
zero=(0,)*(2*dim)
def add(x,y):
    return tuple(a+b for a,b in zip(x,y))
def sc(k,x):
    return tuple(k*a for a in x)
def dot(x):
    return sum(a*a for a in x)
def flat(x):
    return sum(x,())
def plus(x,y):
    return tuple(add(a,b) for a,b in zip(x,y))
def m(x,k):
    return tuple(sc(k,a) for a in x)
def out(v):
    return tuple(tuple(sum(R[k][i]*v[k][j] for k in range(6))
                 for j in range(2*dim)) for i in range(3))
# Coordinates below are in original U1⊕U3 counting, not a simultaneous
# orthogonal assignment to U2/terminal carriers. Native U2 graph is (-u,u).
def pi(v,upper):
    y=v[dim:]
    return v[:dim]+(y[0],y[1] if upper else 0,0,0,0)
def direct(v):
    return zero,zero,zero,zero,v,zero
def early(v):
    return sc(-3,v),sc(-1,v),sc(6,v),zero,sc(-2,v),zero
def corr(z,upper):
    p=pi(z,upper)
    return sc(-3,p),add(z,sc(-1,p)),sc(6,p),zero,sc(-2,p),sc(3,z)
def kernel(z,upper):
    return plus(corr(z,upper),m(direct(z),-1))
def late(z):
    return zero,zero,zero,zero,zero,z
checked=0
for a,c,tail,earlyv,k,l,m0,n in product((-1,0,1),repeat=8):
    if not(a or c or earlyv):continue
    u=(k*a+l*c,m0*a+n*c,a,c,0)
    z=sc(-1,u)+u
    h=(0,)*dim+(0,earlyv,0,0,0)
    rr=(0,0,0,0,-tail)+(0,0,0,0,tail)
    w=add(h,add(pi(z,True),sc(-1,pi(z,False))))
    cross=plus(kernel(z,True),m(kernel(z,False),-1))
    assert cross==early(add(pi(z,True),sc(-1,pi(z,False))))
    before0=plus(plus(direct(h),early(pi(h,False))),plus(corr(z,False),late(rr)))
    before1=plus(plus(direct(h),early(pi(h,True))),plus(corr(z,True),late(rr)))
    after0=plus(plus(direct(h),early(pi(h,False))),plus(direct(z),late(rr)))
    after1=plus(plus(direct(h),early(pi(h,True))),plus(direct(z),late(rr)))
    tgt=(add(h,z),zero,add(sc(3,add(h,z)),rr))
    assert all(out(v)==tgt for v in (before0,before1,after0,after1))
    assert plus(before1,m(before0,-1))==early(w)
    assert plus(after1,m(after0,-1))==early(h)
    assert plus(after1,m(before1,-1))==m(kernel(z,True),-1)
    assert plus(after0,m(before0,-1))==m(kernel(z,False),-1)
    assert plus(early(w),m(kernel(z,True),-1))==plus(m(kernel(z,False),-1),early(h))
    # Optional calibrated phase puts the original early correction off after relay.
    calibr0=plus(kernel(z,False),early(pi(h,False)))
    calibr1=plus(kernel(z,True),early(pi(h,True)))
    assert plus(calibr1,m(calibr0,-1))==early(w)
    if a==c==0 and earlyv: assert any(flat(early(w)))
    # Unit recovery through original 1- late R_ell coordinates and early band.
    v=plus(early(h),kernel(z,True))
    assert v[1][-3:]==(a,c,0) and v[-1]==sc(3,z)
    own=plus(v,m(kernel(z,False),-1))
    assert own==early(w) and own[1][-4]==-w[-4]
    p=pi(z,True)
    assert dot(flat(kernel(z,True)))==52*dot(p)+11*dot(z)<=63*dot(z)
    assert dot(flat(early(w)))==50*dot(w)
    checked+=1
print(f"{checked} exact full original faces, primitive transported recovery and inherited kernel-norm controls passed")

ncaps=0
for prime,hdep in product((2,3,7),range(1,4)):
    level=prime**hdep
    paid={3*i%level for i in range(level)}
    assert len(paid)==level//gcd(3,level)
    assert level*len(paid)==prime**(2*hdep-(prime==3))
    assert level*len(paid)*level==prime**(3*hdep-(prime==3))
    ncaps+=1
print(f"{ncaps} exact unit/3 transport and unit/3/unit output conductor depth controls passed")
