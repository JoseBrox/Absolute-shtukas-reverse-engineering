#!/usr/bin/env python3
"""Exact finite controls for the four genuine W score cuts and primitive line."""
from fractions import Fraction as Q
from itertools import product
from math import gcd


def add(a,b,l=1):
    return tuple(x+l*y for x,y in zip(a,b))


def tm(a,b):
    return tuple(x*y for x in a for y in b)


def combo(terms):
    v=(0,)*len(terms[0][1])
    for c,w in terms:
        v=add(v,w,c)
    return v


E1,E2,E3=(1,0,0),(0,1,0),(0,0,1)
B1,B2,B3=(1,2,0),(1,1,1),(1,0,3)
M=(1,3,3)
l=lambda b: 3*b[0]-2*b[1]-b[2]
assert tuple(map(l,(B1,E1,B2,E2,B3,E3)))==(-1,3,0,-2,0,-1)
assert l(E1)*M[1]==9
assert combo([(-3,B1),(6,B2),(-2,B3)])==E1
assert combo([(3,E2),(1,B3)])==M
assert combo([(3,B2),(-2,E1)])==M

params=list(product((-1,1),repeat=2))
corners=params[:]
tau=Q(1,64)
count_checks=0
for N in list(range(54,1801,18))+[18000018]:
    m,n,j=N//9-1,N//6,13*N//18-2
    assert min(m,n,j)>0 and m+n+j==N-3
    assert Q(N,9)-(m+1)==0 and Q(N,6)-n==0
    d=Q(1,48_000_000*N)
    drift=Q(4*N,15)*d*d
    assert 0<drift<d/1000
    assert Q(2,5)*d<Q(1,48000)
    K=40*d
    bound=Q(39,50)*N-Q(7,10)*(m+n)-Q(j,2)-K+d/2
    assert bound>Q(2,25)*(m+n)
    assert K-(Q(7,2)+3*tau)*d>10*d
    assert Q(5,24)-2*(1+tau)*d>0
    count_checks+=1

literal_checks=0
masks=[]
for x,y in params:
    allowed=[]
    for e,f in corners:
        mid=e*x+f*y+Q(1,2)
        assert abs(mid)>4*tau+Q(1,1000)
        if mid>0:
            allowed.append((e,f))
        else:
            assert (e,f)==(-x,-y)
        literal_checks+=1
    assert len(allowed)==3
    masks.append(set(allowed))
assert -(1-tau)<-(Q(1,2)+2*tau) and -(2-2*tau)<-(Q(1,2)+2*tau)
assert not set.intersection(*masks)

proper=0
whole_syntheses=0
for mask in range(1,16):
    common=set.intersection(*(masks[i] for i in range(4) if mask>>i&1))
    assert len(common)==4-mask.bit_count()
    if not common:
        assert mask==15
        continue
    proper+=1
    for e,f in common:
        terms_x=[(1,E1)] if e==-1 else [(-3,B1),(6,B2),(-2,B3)]
        terms_v=[(3,E2),(1,B3)] if f==-1 else [(3,B2),(-2,E1)]
        corners_in_expansion=0
        for (_,a),(_,b) in product(terms_x,terms_v):
            if a in (B1,E1) and b in (B2,E2):
                actual=(1 if a==B1 else -1,1 if b==B2 else -1)
                assert actual==(e,f) and actual in common
                corners_in_expansion+=1
            else:
                assert a in (B2,B3) or b in (E1,B3)
        assert corners_in_expansion==1
        assert combo([(c*d,tm(a,b)) for (c,a),(d,b) in product(terms_x,terms_v)])==tm(E1,M)
        whole_syntheses+=1

raw=[(1,tm(E1,B3)),(18,tm(B2,E2)),(-6,tm(B3,E2))]
omitted=(-9,tm(B1,E2))
assert combo(raw+[omitted])==tm(E1,M)
coefficient=tm(E1,M)
control_depths=0
for p in (2,3,5,7,13):
    for h in range(1,5):
        mod=p**h
        for a in range(mod):
            lower=all((x-y)*a%mod==0 for x,y in zip(combo(raw),coefficient))
            assert lower==(9*a%mod==0)
        assert gcd(mod,9)==(3**min(h,2) if p==3 else 1)
        control_depths+=1

print("CF: %d true integer spectator and overlap bounds; %d pure score headroom controls"%(count_checks,literal_checks))
print("CF: %d proper common families, %d full coefficient expansions; all four have no pure anchor"%(proper,whole_syntheses))
print("CF: exact omitted primitive multiple 9, %d independent prime/depth annihilator controls"%control_depths)
