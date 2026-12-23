#!/usr/bin/env python3
"""Exact controls on deterministic original (4,9) word pieces.

Finite rational score controls, not a Gaussian rank simulation. Tests
ordinary scalar gcd/minimum, same-piece lcm/maximum, clipping, and one
hostile reversal. The manuscript proves the continuous physical rank
passage and large-N asymptotic separately.
"""
from itertools import combinations_with_replacement, product
from math import gcd, lcm
from fractions import Fraction as F

def literal_gcd(sample, t, threshold):
    result = 0
    n = len(sample)
    for signs in product((1, -1), repeat=n):
        if sum(z*(s+t) for s,z in zip(sample,signs)) >= threshold:
            k = signs.count(1)
            result = gcd(result,4**k * 9**(n-k))
    return result

def valuation(a,p):
    if a==0:
        return None
    i=0
    while not a%p:
        a//=p
        i+=1
    return i

def trim_exp(sample,t,threshold,p):
    x=tuple(s+t for s in sample)
    gap=sum(map(abs,x))-threshold
    if gap<0:
        return None
    paid=sorted(abs(y) for y in x if (y>=0 if p==2 else y<0))
    total=0
    k=0
    for v in paid:
        if 2*(total+v)>gap:
            break
        total+=v
        k+=1
    return 2*(len(paid)-k)

def cap(v,h):
    return h if v is None else min(v,h)

def main():
    words, caps, absent=0,0,0
    for n in range(1,6):
        for sample in combinations_with_replacement((-3,-1,0,1,3),n):
            for threshold in (-10,-2,0,1,2,4,10,20):
                A,B=(literal_gcd(sample,t,threshold) for t in (-1,1))
                if not A or not B:
                    absent+=1
                words+=2
                J=lcm(A,B)
                for p in (2,3):
                    a,b=(trim_exp(sample,t,threshold,p) for t in (-1,1))
                    assert (a,b)==(valuation(A,p),valuation(B,p))
                    for h in range(2*n+3):
                        assert cap(valuation(J,p),h)==max(cap(a,h),cap(b,h))
                        caps+=1
    # True ordinary scalar reversal of the strict 2-direction, away from
    # score boundaries. The theorem supplies an open native counterpart.
    sample=(F(5,2),)*4+(F(0),)
    threshold=F(5)
    strict=tuple(2*sum(s+t>=0 for s in sample) for t in (-1,1))
    actual=tuple(valuation(literal_gcd(sample,t,threshold),2) for t in (-1,1))
    assert strict==(8,10) and actual==(8,6)
    assert 6**18>97**5
    # Check the paid-side Taylor inversion by exact coefficient identities.
    for d,l in product((F(1,5),F(2,7)),(F(-2,9),F(0),F(1,11))):
        c=-l/(3*d)
        assert d*c+l/3==0
        assert d*c+l/2==l/6
    print(words,"literal original score/gcd cases; paired empty pieces",absent)
    print(caps,"ordinary crossed lcm/valuation/cap comparisons")
    print("Strict ordering (8,10) reverses to (8,6) after actual admission.")
    print("Taylor coefficient identities and exact 6^18 > 97^5 verified.")

if __name__=="__main__":
    main()
