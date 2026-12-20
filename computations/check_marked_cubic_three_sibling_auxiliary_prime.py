"""Exact same-point replay of the three-place auxiliary marking (not a cutoff test)."""
from fractions import Fraction as Q
from math import isqrt

A = (2330388775062835994980804746, 6529604247944573199755401920,
     2905947271235488714623539128)

def f(x):
    return x**3 + x*x - 2*x - 1

def u(x):
    return A[0] + A[1]*x + A[2]*x*x

assert tuple(a % 4 for a in A) == (2, 0, 0)
for p, roots, marked in ((29, (409, 511, 761), (0, -1, -1)),
                         (13, (34, 140, 163), (0, 1, 2))):
    assert len({x % p for x in roots}) == 3
    for x, leg in zip(roots, marked):
        assert f(x) % (p*p) == 0 and (3*x*x + 2*x - 2) % p
        a = u(x)
        for i, b in enumerate((a, a+1, 2*a+1)):
            assert (b % p == 0) == (i == leg) and b % (p*p)

for (l, h), (lo, hi) in [
    ((1, 2), (10**28, 2*10**28)),
    ((-1, 0), (Q(2, 5), Q(11, 25))),
    ((-2, -1), (Q(3, 5), Q(16, 25))),
]:
    l, h = Q(l), Q(h)
    assert f(l)*f(h) < 0
    for _ in range(340):
        m = (l+h)/2
        if f(l)*f(m) < 0:
            h = m
        else:
            l = m
    assert (A[1]+2*A[2]*l)*(A[1]+2*A[2]*h) > 0
    x, y = sorted((u(l), u(h)))
    assert lo < x < y < hi

for p in (8000000051, 8000000149):
    assert p % 7 == 1 and all(p % d for d in range(2, isqrt(p)+1))
print("Verified 18 finite orders, three real isolation brackets, and two progression primes.")
