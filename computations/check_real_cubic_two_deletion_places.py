#!/usr/bin/env python3
"""Certify a finite cubic fixture. The sieve is proved in the note."""
from fractions import Fraction as Q
from math import factorial, isqrt

def f(x):
    return x**3+x*x-2*x-1

def mul(A, B):
    z = [a*b for a in A for b in B]
    return min(z), max(z)

def add(A, B):
    return A[0]+B[0], A[1]+B[1]

def fixed(t):
    return Q(t), Q(t)

def norm(a, b, c):
    return (a**3-a*a*b+5*a*a*c-2*a*b*b-a*b*c+6*a*c*c
            +b**3-b*b*c-2*b*c*c+c**3)

lo = [Q(n, 10**18) for n in (1246979603717467061, -445041867912628809,
                             -1801937735804838253)]
hi = [x+Q(1, 10**18) for x in lo]
assert all(f(x)*f(y) < 0 for x, y in zip(lo, hi))
a, b, c = 259534834, 727200444, 323634644
v, s, t = [add(fixed(a), mul(X, add(fixed(b), mul(fixed(c), X))))
           for X in zip(lo, hi)]
assert 10**9 < v[0] < v[1] < 2*10**9
assert Q(417,1000) < s[0] < s[1] < Q(419,1000)
assert Q(586,1000) < t[0] < t[1] < Q(588,1000)
long = mul(fixed(2), mul(v, add(v, fixed(1))))
tail = [add(s, fixed(1)), mul(fixed(2), mul(t, add(t, fixed(1))))]
Hy = mul(long, mul(*tail))
Hz = mul(long, mul(add(fixed(1), mul(fixed(2), s)),
                   add(fixed(1), mul(fixed(2), t))))

N = [norm(a,b,c), norm(a+1,b,c), norm(2*a+1,2*b,2*c)]
assert N == [8*13**2*43*7043, 13**2*29*766471, 13**2*78843493]
odd_primes = (13,43,7043,29,766471,78843493)
assert len(set(odd_primes)) == 6 and all(
    p > 1 and all(p%d for d in range(2, isqrt(p)+1)) for p in odd_primes)
assert (a%4,b%4,c%4) == (2,0,0) and all(f(j)%2 for j in (0,1))
roots = (1515,1555,1323)
assert tuple(r%13 for r in roots) == (7,8,10)
for j,r in enumerate(roots):
    assert f(r)%(13**3) == 0 and (3*r*r+2*r-2)%13
    z = a+b*r+c*r*r
    vals = (z,z+1,2*z+1)
    assert vals[j]%(13**2) == 0 and vals[j]%(13**3) != 0
    assert all(x%13 for k,x in enumerate(vals) if j != k)
D = N[0]*N[1]*N[2]
E = Q(8*D*D,13**3)
# M_F=(3 log(Hy) + log(Hz) - log(E))/3; h_y=log(Hy)/3.
assert Hy[0]**37 * Hz[0]**20 > E**20
assert Hy[1]**9 * Hz[1]**5 < E**5
elo = sum(Q(1,factorial(i)) for i in range(8))
# Bound the omitted tail using a geometric series with ratio 1/9.
ehi = elo+Q(9,64*factorial(7))
assert (49*ehi)**9 < Hy[0] < Hy[1] < (49*elo)**12
print("Cubic interval, prime valuations, 23/20 < M_F/h_y < 6/5, and integer A gate: exact.")
