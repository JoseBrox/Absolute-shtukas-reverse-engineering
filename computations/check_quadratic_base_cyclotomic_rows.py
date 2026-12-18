#!/usr/bin/env python3
"""Exact independent controls on shared cyclotomic sign capacities."""
from itertools import product
from math import comb
from fractions import Fraction as F

def sign(x,p):
    return int(pow(x%p,(p-1)//2,p)!=1)

def ordp(x,p):
    assert x
    a=0
    while x%p==0:
        a+=1
        x//=p
    return a

def det_order(seq,p):
    return sum(ordp(a-b,p) for i,a in enumerate(seq) for b in seq[:i])

def population_range(q,p):
    a,r=divmod(q,p-1)
    h=(p-1)//2
    return a*h+max(0,r-h),a*h+min(r,h)

def complete_order(prefix_count,p,k):
    h=(p-1)//2
    a,r=divmod(prefix_count,p-1)
    j=k-a*h
    assert 0<=j<=r and j<=h and r-j<=h
    squares=[v for v in range(1,p) if not sign(v,p)]
    nonsq=[v for v in range(1,p) if sign(v,p)]
    perm=squares[:r-j]+nonsq[:j]+squares[r-j:]+nonsq[j:]
    return [perm[i%(p-1)]+p*(i//(p-1)) for i in range(prefix_count)]

def lower_order(q,p):
    a=0
    n=p-1
    while n<q:
        d,r=divmod(q,n)
        a+=(n-r)*comb(d,2)+r*comb(d+1,2)
        n*=p
    return a

def feasible(patterns,lower,upper,q):
    """Exhaust sign populations, with exact pruning; no use of classification."""
    last={tuple(0 for _ in lower)}
    for i in range(1,q+1):
        u=set()
        for pos in last:
            for v in patterns:
                a=tuple(x+y for x,y in zip(pos,v))
                if all(x<=hi and x+q-i>=lo for x,lo,hi in zip(a,lower,upper)):
                    u.add(a)
        last=u
    return bool(last)

def limits(primes,q,m):
    bounds=[population_range(q,p) for p in primes]
    return tuple(a for a,b in bounds),tuple(b+m-q for a,b in bounds)

if __name__=="__main__":
    unit=0
    for p in (3,5,7,11,13,19):
        for q in range(1,41):
            a,b=population_range(q,p)
            for k in range(a,b+1):
                seq=complete_order(q,p,k)
                assert sum(sign(x,p) for x in seq)==k
                assert det_order(seq,p)==lower_order(q,p)
                unit+=1
    support=(
        (3,7),(3,5,7),(3,7,11),
        (3,5,7,11),(3,7,11,19),(3,5,7,11,13),
    )
    count=0
    for primes in support:
        pats=[x for x in product((0,1),repeat=len(primes)) if sum(x)%2==0]
        ns=list(range(1,9)) if len(primes)>3 else list(range(1,15))
        if primes==(3,7,11):
            ns+=[29,30,31,60,90]
        for q in ns:
            lower,upper=limits(primes,q,q)
            checked=feasible(pats,lower,upper,q)
            expected=not (len(primes)%2 and q%4==2 and
                          all(q%(p-1)==0 for p in primes))
            assert checked==expected
            if not checked:
                lo,hi=limits(primes,q,q+1)
                assert feasible(pats,lo,hi,q+1)
            count+=1
    primes=(3,7,11)
    pats=[v for bits,n in [((0,0,0),8),((1,1,0),8),((1,0,1),8),((0,1,1),7)]
          for v in [bits]*n]
    assert len(pats)==31 and all(sum(row)%2==0 for row in pats)
    for i,p in enumerate(primes):
        keep=[j for j in range(31) if not pats[j][i]][:15]+[j for j in range(31) if pats[j][i]][:15]
        values=complete_order(30,p,15)
        for bit in (0,1):
            rows=[j for j in keep if pats[j][i]==bit]
            vv=[v for v in values if sign(v,p)==bit]
            assert len(rows)==len(vv)==15
        assert det_order(values,p)==lower_order(30,p)
    print(f"{unit} exact Vandermonde/population checks; {count} independent sign-capacity classifications; 31-row extremal witness")
