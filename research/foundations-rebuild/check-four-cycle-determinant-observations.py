"""Exact controls for the fixed word chart; does not test unrestricted flags."""
from fractions import Fraction
from itertools import combinations
from math import gcd


def determinant(a):
    if not a:
        return 1
    return sum((-1)**j * x * determinant(
        [row[:j] + row[j+1:] for row in a[1:]]
    ) for j, x in enumerate(a[0]))


def columns(b, x):
    return [
        (1,-1,0,0,0), (0,1,-1,0,0), (0,0,1,-1,0),
        tuple(14*t for t in (b+x,b,b,-4*b,b-x)), (0,-14,0,0,14),
    ]


def divisors(cols):
    return [
        gcd(*(determinant([[cols[j][i] for j in c] for i in r])
              for r in combinations(range(5), k)
              for c in combinations(range(len(cols)), k)))
        for k in range(1, min(4,len(cols))+1)
    ]


def gram(cols):
    return [[sum(x*y for x,y in zip(u,v)) for v in cols] for u in cols]


def valuation(n,p):
    if not n:
        return None
    d=0
    while n%p == 0:
        n//=p
        d+=1
    return d


tests = [[(2,6),(7,3)], [(2,4),(3,2),(5,2),(7,1),(11,1)],
         [(2,1),(13,2),(17,1),(19,1)]]
checks = 0
for moduli in tests:
    x=6
    for p,h in moduli:
        x*=p**h
    b=2*x+1
    U,V=columns(b,x),columns(b,-x)
    u=Fraction(b-x,b+x)
    assert u>0 and u<1
    for p,h in moduli:
        for i,j in zip(U,V):
            assert all((a-c)%(p**h)==0 for a,c in zip(i,j))
        for t in (u,1/u):
            assert (t.numerator-t.denominator)%(p**h)==0
    for k in range(1,6):
        for ix in combinations(range(5),k):
            A=[U[i] for i in ix]; B=[V[i] for i in ix]
            if k<=3:
                assert determinant(gram(A))==determinant(gram(B))
            d,e=divisors(A),divisors(B)
            if k<=3 or k==5:
                assert d==e
            for n,m in zip(d,e):
                assert all(valuation(n,p)==valuation(m,p) for p,_ in moduli)
                checks+=1
    assert u.numerator*19 <= u.denominator*7
print(f'{checks} paired determinantal divisors checked.')
