#!/usr/bin/env python3
"""Exact finite controls for AP27CD. Physical support/no-spill is the proof."""
from fractions import Fraction as Q
from itertools import product
from math import gcd

e1, e2, e3 = (1, 0, 0), (0, 1, 0), (0, 0, 1)
b1, b2, b3 = (1, 2, 0), (1, 1, 1), (1, 0, 3)
m = (1, 3, 3)
lam = (3, -2, -1)

def axpy(coeffs, cols):
    return tuple(sum(a * v[j] for a, v in zip(coeffs, cols)) for j in range(3))

def dot(u, v):
    return sum(a * b for a, b in zip(u, v))

assert axpy((-3, 6, -2), (b1, b2, b3)) == e1
assert axpy((-2, 3), (e1, b2)) == axpy((1, 3), (b3, e2)) == m
assert [dot(lam, v) for v in (b1, e1, b2, e2, b3, e3)] == [-1, 3, 0, -2, 0, -1]
assert [dot(e2, v) for v in (b1, b2, e2, e1, b3, e3)] == [2, 1, 1, 0, 0, 0]

def tensor(left, right):
    return [a*b for a in left for b in right]

def signed_corners(k):
    return [
        (x, y, (x0*x + y0*sum(y) - c for x0,y0,c in readings(k)))
        for x in (-1, 1) for y in product((-1, 1), repeat=k)
    ]

def readings(k):
    return [(1, 0, Q(1,2)), (0, 1, k-Q(1,2)), (-1, -1, -k-Q(1,2))]

tau = Q(1,64)
count_corners = count_mod = count_pairs = 0
for k in range(1, 13):
    N = 10*(k+3)
    d = Q(1,48000000*(k+2))
    K = 4*(k+8)
    # Uncertainty of the four independent, inherited residual terms.
    assert 4*tau < Q(1,2)
    assert (Q(351,100)+3*(k+Q(3,2))/N) < 6*Q(65,100)
    assert K*d < Q(1,100) and (2*k+8)*d < Q(5,24)
    assert K-(k+Q(3,2))-(k+12)-2*tau > 10
    assert tau < Q(1,2)-2*tau
    assert k-2+2*tau < k-Q(1,2)-2*tau
    assert -k-1+2*tau < -k-Q(1,2)-2*tau

    masks = [set(), set(), set()]
    for x in (-1,1):
        for ys in product((-1,1), repeat=k):
            s = (x,ys)
            slacks = [x0*x+y0*sum(ys)-c for x0,y0,c in readings(k)]
            assert min(map(abs,slacks)) >= Q(1,2)
            assert tuple(v>0 for v in slacks) == (x==1, all(y==1 for y in ys), s!=(1,(1,)*k))
            for i,v in enumerate(slacks):
                if v>0: masks[i].add(s)
            count_corners += 1
    assert [len(z) for z in masks] == [2**k, 2, 2**(k+1)-1]
    assert [len(masks[i]&masks[j]) for i,j in [(0,1),(0,2),(1,2)]] == [1,2**k-1,1]
    assert not set.intersection(*masks)

    c = 3**(k+1)
    if k <= 5:
        target = [1]
        left_selector = [1]
        for v,r in [(e1,lam)] + [(m,e2)]*k:
            target = tensor(target,v)
            left_selector = tensor(left_selector,r)
        assert target[0] == 1 and dot(left_selector,target) == c
        # Expand the whole target in each pair's original corner and literal nuisance combinations.
        for x,ys in [(1,(1,)*k), (1,(-1,)+(1,)*(k-1)), (-1,(1,)*k)]:
            x_terms = [(1,e1,False)] if x==-1 else [(-3,b1,False),(6,b2,True),(-2,b3,True)]
            y_terms = [[(3,b2,False),(-2,e1,True)] if y==1 else [(3,e2,False),(1,b3,True)] for y in ys]
            result = [0]*len(target)
            only_corner = 0
            for tags in product(x_terms,*y_terms):
                coef,v = 1,[1]
                for a,w,_ in tags:
                    coef *= a
                    v = tensor(v,w)
                result = [a+coef*b for a,b in zip(result,v)]
                if not any(nu for _,_,nu in tags): only_corner += 1
            assert only_corner==1 and result==target
            count_pairs += 1

    # Check the elementary scalar annihilator length by enumeration, independent of the identities.
    for p,maxh in ((2,8),(3,7),(7,4)):
        for h in range(1,maxh+1):
            mod=p**h
            n_ann=sum(c*a % mod == 0 for a in range(mod))
            assert n_ann==gcd(c,mod)==(p**min(h,k+1) if p==3 else 1)
            count_mod += mod

print(f'Actual-mask arithmetic: {count_corners} vertices (k=1..12); all three pairs anchored, no triple corner.')
print(f'Whole coefficient synthesis: {count_pairs} original-word pair expansions (k=1..5); primitive line and scalar exact.')
print(f'Finite scalar controls: {count_mod} residues enumerated at 2, 3, 7; exact 3^(k+1)-annihilator.')
print('Rational terminal-bracket, margins, active high-input threshold, and three no-spill inequalities checked.')
