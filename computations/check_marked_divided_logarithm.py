"""Exact scalar-link ideals, Bell recurrence and marked curve corrections."""
from functools import lru_cache
from itertools import product, combinations
from math import comb, factorial, gcd
from fractions import Fraction


def weight(a, lo):
    return sum(i * t for i, t in enumerate(a, lo))


def valuation(x, p):
    if not x:
        return 99
    n = 0
    while x % p == 0:
        n += 1
        x //= p
    return n


def coefficient(a, lo):
    k = sum(a)
    c = Fraction((-1)**(k-1) * factorial(k-1) * factorial(weight(a, lo)))
    for i, t in enumerate(a, lo):
        c /= factorial(i)**t * factorial(t)
    assert c.denominator == 1
    return int(c)


@lru_cache(None)
def metadata(lo):
    terms = sorted((x for x in product(*(range(1+6//i) for i in range(lo, 7)))
                    if 0 < weight(x, lo) <= 6), key=sum)
    exists = set(terms)
    splits = {x: [(y, z) for y in product(*(range(t+1) for t in x))
                  if y in exists and (z := tuple(a-b for a,b in zip(x,y))) in exists]
              for x in terms}
    return terms, splits


def failures(lo, links, p):
    terms, splits = metadata(lo)
    ideals = [{} for _ in range(7)]
    for n in range(lo, 7):
        for x in terms:
            g = int(sum(x) == 1 and x[n-lo] == 1)
            for i in range(lo, n):
                g = gcd(g, ideals[i][x]*(1 if (i,n) in links else comb(n,i)))
            for y,z in splits[x]:
                g = gcd(g, ideals[n][y]*ideals[n][z])
            ideals[n][x] = g
    return {(weight(x,lo), x, coefficient(x,lo), ideals[weight(x,lo)][x])
            for x in terms
            if valuation(ideals[weight(x,lo)][x],p) > valuation(coefficient(x,lo),p)}


def log(w):
    a = [0]
    for n in range(1,7):
        a.append(w[n] - sum(comb(n-1,j)*w[j]*a[n-j] for j in range(1,n)))
    return tuple(a)


def exp(w):
    a = [1]
    for n in range(1,7):
        a.append(sum(comb(n-1,j)*a[j]*w[n-j] for j in range(n)))
    return tuple(a)


assert failures(1,(),2)=={(2,(2,0,0,0,0,0),-1,2),(4,(0,2,0,0,0,0),-3,6),
                         (4,(4,0,0,0,0,0),-6,4),(6,(0,0,2,0,0,0),-10,20)}
assert failures(1,(),3)=={(3,(3,0,0,0,0,0),2,3)}
for lo, ps, want in [(1,(2,),{((1,2),(3,4))}), (1,(3,),{((1,3),),((2,3),)}),
                     (1,(2,3),{((1,2),(1,3),(3,4)),((1,2),(2,3),(3,4))}),
                     (2,(2,3),{((3,4),)}), (2,(3,),{()})]:
    edges = list(combinations(range(lo,7),2))
    for k in range(4):
        got = {t for t in combinations(edges,k) if all(not failures(lo,t,p) for p in ps)}
        if got:
            break
    assert got == want

for digits in product(range(-1,2),repeat=6):
    w = (0,) + digits
    lw = log(w)
    assert log((0,)+exp(lw)[1:]) == lw
    for n in range(1,7):
        value = 0
        for a in metadata(1)[0]:
            if weight(a,1) != n:
                continue
            term = coefficient(a,1)
            for j,k in enumerate(a,1):
                term *= w[j]**k
            value += term
        assert value == lw[n]

def h(b,k,x):
    return comb(b+k-1,k)*x**k

for x in range(-9,10):
    assert h(2,2,x)-h(2,1,x)**2==-x*x
    assert 6*h(3,1,x)**3-16*h(3,3,x)==2*x**3
    assert -3*h(6,1,x)**2+5*h(6,2,x)==-3*x*x
    assert -10*h(20,1,x)**2+19*h(20,2,x)==-10*x*x
    assert -6*(h(2,2,x)-h(2,1,x)**2)**2==-6*x**4
    assert all(h(3,k,x)%3==0 for k in (1,2))

for p,n,k in [(2,6,4),(3,5,3)]:
    a = tuple(int(i==2) for i in range(7))
    b = tuple(int(i==k) for i in range(7))
    for x,y,tx,ty in [(a,b,1,1),(a,b,-1,1)]:
        z = tuple(tx*c+ty*d for c,d in zip(x,y))
        zl = tuple(tx*c+ty*d for c,d in zip(log(x),log(y)))
        assert all((c-d)%p==0 for c,d in zip(log(z)[:n],zl[:n]))
        assert (log(z)[n]-zl[n])%p != 0
        assert log((0,)+exp(zl)[1:])==zl
print("Exact Bell/recurrence, five scalar deficits and minimal unit links, Witt widths and old word failures.")
