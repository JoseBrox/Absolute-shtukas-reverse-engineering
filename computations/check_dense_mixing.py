#!/usr/bin/env python3
"""Exact local floors and finite matching tests for A6; standard library."""
from fractions import Fraction as Q
from itertools import product
from random import Random


def frac(x):
    return x - x.__floor__()


def check_floors():
    n = 0
    for ell in (3, 5, 7, 11):
        for k in range(1, 21):
            e = 1 if k % ell == 0 else ell
            delta = e - 1
            for A, B, C in ((k,0,0), (0,k,0), (0,0,k)):
                for i,j in product(range(ell), repeat=2):
                    s = Q(i*(A-C)+j*(B-C),ell)
                    d = (s+Q(delta,e)).__floor__()-s
                    t_minus_base = (s+Q(delta+1,e)).__floor__()-s-1
                    assert d == frac(-s)
                    assert t_minus_base == -frac(s)
                    assert e*k >= ell
                    n += 1
    print('tame character degree checks:',n)


def max_matching(a,b,T):
    # Match source costs a to target penalties b, with a_i+b_j <= T.
    # General augmenting-path algorithm, not the sorted formula under test.
    match = [-1]*len(b)
    def dfs(i, seen):
        for j,y in enumerate(b):
            if j in seen or a[i]+y>T:
                continue
            seen.add(j)
            if match[j]<0 or dfs(match[j], seen):
                match[j]=i
                return True
        return False
    return sum(dfs(i,set()) for i in range(len(a)))


def check_matchings():
    rng=Random(601)
    count=0
    for ell in (3,5,7):
        chars=list(product(range(ell),repeat=2))
        for _ in range(12):
            primes=[(rng.randrange(3),rng.randrange(1,ell),rng.randrange(1,30))
                    for _ in range(rng.randrange(1,10))]
            B=[]
            for i,j in chars:
                # Integral multiples of ell times the tame degree penalty.
                B.append(sum(w*((i,j,-i-j)[d]*k%ell) for d,k,w in primes))
            A=[B[chars.index((-i%ell,-j%ell))] for i,j in chars]
            assert sorted(A)==sorted(B)
            a,b=sorted(A),sorted(B)
            for k in range(1,len(a)+1):
                T=max(a[i]+b[k-1-i] for i in range(k))
                assert max_matching(A,B,T)>=k
                assert max_matching(A,B,T-1)<k
                count+=1
    print('optimal bottleneck matching checks:',count)


def check_rank_budget():
    n=0
    for ell in (3,5,7,11,13,17,19):
        values=sorted([Q(i,ell) for i in range(ell) for _ in range(ell)])
        total=Q(0)
        for k in range(1,ell*ell+1):
            total+=values[k-1]
            q,r=divmod(k,ell)
            assert total==Q(q*(q-1),2)+Q(q*r,ell)
            alpha=2*total/k
            assert alpha>=Q(k,ell*ell)-Q(1,ell)
            n+=1
    print('rank/fractional budget checks:',n)


if __name__=='__main__':
    check_floors();check_matchings();check_rank_budget()
