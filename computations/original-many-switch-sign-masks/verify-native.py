#!/usr/bin/env python3
"""Exact finite checks of the physical margins for the original CA fixtures.

The proof supplies the actual Gaussian marks, ordinary true-frame input
projections and the absolute depth rule. This checks rational margin bounds,
joint sign masks from the single cutoff, and the sample line clocks.
"""
from fractions import Fraction as Q
from itertools import product
from math import comb, prod

tau = Q(1,64)
count = 0
Kstress = (*range(2,13),64,127,1000,10_000)

def bounds(k):
    # All quantities in physical units sigma=1 unless written in units d.
    N = 10*(k+2)
    d = Q(1,48_000_000*(k+1))
    K = 2*(k+6)*d
    beta_max = Q(1,2)
    tprime_lo = (3-Q(3,10)-Q(51,100))/(Q(68,100)+Q(3,N))
    tprime_hi = (3-Q(49,100))/Q(65,100)
    assert 2 < tprime_lo < tprime_hi < 4
    assert 4*d*Q(2,5) < Q(1,48_000)
    assert K < Q(1,100)
    assert Q(78,100)*(k+2) > Q(1,2)+K
    assert Q(5,48) > Q(1,4)*d+(tau/k)*d+4*d
    cap = (Q(5,4)+tau/k)*d
    active_upper = K+(1+tau)*d
    active_scalar_lower = K-(tau+beta_max)*d-k*cap
    assert active_scalar_lower > 10*d
    low = -Q(5,48)+4*d
    assert active_upper+(k-1)*cap+low < K-(tau+beta_max)*d
    nuisance = Q(5,24)-(4+Q(1,4)+tau/k)*d
    assert K-(1+tau)*d+nuisance-(k-1)*cap > K+(tau+beta_max)*d

for k in Kstress:
    bounds(k)

def F(k,A,beta,gamma,classical):
    masks = {-1:set(),1:set()}
    by_sign = []
    for bits in range(1<<k):
        e = tuple(1 if (bits>>i)&1 else -1 for i in range(k))
        lo_xi = tuple(c-v*tau/k for c,v in zip(gamma,e))
        hi_xi = tuple(c+v*tau/k for c,v in zip(gamma,e))
        scores = []
        for x in (-1,1):
            # Directly subtract the original spectator-centered residual.
            options = []
            for s,omega,xis in product((A-tau,A+tau),(-tau,tau),(lo_xi,hi_xi)):
                options.append(s+sum(v*(xi+x) for v,xi in zip(e,xis))+omega-beta*x)
            expected = A+sum(v*c for v,c in zip(e,gamma))+x*(sum(e)-beta)
            assert min(options)==expected-3*tau and max(options)==expected+3*tau
            assert min(options)>0 or max(options)<0
            if min(options)>0:
                masks[x].add(bits)
            if classical:
                assert (bits in masks[x])==(x*sum(e)>=0)
            scores.append(expected)
        by_sign.append(tuple(scores))
    return masks,by_sign

for k in range(2,13):
    ms,_ = F(k,Q(1,2),Q(1,4),(Q(0),)*k,True)
    overlap=ms[-1]&ms[1]
    expected=comb(k,k//2) if k%2==0 else 0
    assert len(overlap)==expected
    for x in (-1,1):
        assert len(ms[x])==(2**k+expected)//2
    for x in (-1,0,1):
        # Uniform all-plus or all-minus true word pays the whole box.
        b = k if x>=0 else -k
        assert Q(1,2)+x*(b-Q(1,4))-3*tau>=Q(29,64)
    count+=2*(2**k)

ms,points = F(3,Q(3,4),Q(1,4),(Q(1,4),-Q(1,4),Q(1,8)),False)
assert [tuple(64*q for q in x) for x in points]==[
    (248,-168),(152,-8),(88,-72),(-8,88),
    (136,-24),(40,136),(-24,72),(-120,232)]
assert (len(ms[-1]),len(ms[1]),ms[-1]&ms[1])==(5,4,{5})
count+=16
assert count==16392

checks=0
for k in (3,5,7,9,11):
    for cs in ((3,)*k,(6,)+(1,)*(k-1),(5,)+(1,)*(k-2)+(9,)):
        C=prod(cs)
        assert C%3==0 # global only; many individual c_i need not be multiples.
        for p,h in product((2,3,5),range(1,7)):
            q=p**h
            n=sum(C*u%q==0 for u in range(q))
            v,t=0,C
            while t%p==0:
                u,t=v+1,t//p
                v=u
            assert n==p**min(v,h)
            if cs==(3,)*k:
                assert n==(3**min(h,k) if p==3 else 1)
            checks+=1
assert checks==270
print("exact physical cutoff and no-spill margin bounds: 15 arities, k up to 10000")
print("literal joint endpoint sign tests:",count)
print("centered common mask: balanced at even k, empty at odd k")
print("noncentered k=3 masks: 5 minus / 4 plus / one common (+,-,+)")
print("direct primitive-line residue clock checks:",checks)
print("exact original many-switch masks: PASS")
