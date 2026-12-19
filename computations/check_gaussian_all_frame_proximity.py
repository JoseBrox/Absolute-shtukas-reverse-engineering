"""Reproduce CP380's all-frame cost, exact extrema, and translated Gaussian fixture."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt, prod

from check_gaussian_same_fibre_height import (
    N, add, congr, div_exact, factors, good, i, ink, lam, mul, parts,
    pi, pib, pw, vp, w, x,
)


def profile(u):
    xx = x(u)
    place_set = set().union(*(factors(z) for z in xx))
    return {p: tuple(vp(z, p) for z in xx) for p in place_set}


def data(u):
    obs = profile(u)
    s = {p: sum(es) for p, es in obs.items()}
    height2 = max(map(N, x(u)))
    cap2 = prod(N(p)**min(3, e) for p, e in s.items())
    overflow2 = prod(N(p)**max(0, e-3) for p, e in s.items())
    return obs, s, height2, cap2, overflow2


count = 0
for u in good.values():
    obs, s, h2, r2, overflow2 = data(u)
    assert all(min(es) == 0 for es in obs.values())
    arch2 = max(Q(h2**3, prod(N(z) for j, z in enumerate(x(u)) if j != k))
                for k in range(4))
    placed = sorted(obs)
    maxima = {}
    for flags in product((False, True), repeat=len(placed)):
        sites = tuple(p for p, on in zip(placed, flags) if on)
        frame2 = arch2 * prod(max(N(p)**(s[p]-e) for e in obs[p]) for p in sites)
        maxima[sites] = frame2 / prod(N(p)**3 for p in sites)
        assert frame2 == Q(h2**4, prod(N(p)**s[p] for p in placed if p not in sites))
        count += 1
    T = tuple(p for p in placed if s[p] > 3)
    assert max(maxima, key=maxima.get) == T
    assert maxima[T] == Q(h2**4, r2)
    assert r2*overflow2 == prod(map(N, x(u)))

# A fixed bounded-translation fixture. The proof supplies all j, not this test.
u0, delta = (15806, 9205), (260000, 0)
u1 = add(u0, delta)
marked = (w, pi, pib)
assert any(ink(u0, k) and ink(u1, k) for k in range(3))
assert vp(u0, lam) == 0 and vp(u1, lam) == 2
assert all(vp(z, lam) == 0 for z in parts(u0))
assert all(e == 1 for z in parts(u0) for p, e in factors(z).items() if p != pi)
for p in marked:
    for z, zz in zip(x(u0), x(u1)):
        order = vp(z, p)
        assert vp(zz, p) == order
        assert congr(div_exact(z, pw(p, order)), div_exact(zz, pw(p, order)), pw(p, 2))
assert data(u1)[4] == 17*data(u0)[4]

# Each squarefree-leg witness has the stated additive margin. All squared
# exponentials are rational, so no numerical logarithms enter the checks.
checked_legs = set()
for m in range(2, 25, 2):
    for n in range(1, 25, 2):
        u=(m, n)
        assert congr(u, i, pw(w, 2))
        legs = [j for j, z in enumerate(parts(u))
                if all(p == w or e == 1 for p, e in factors(z).items())]
        if legs:
            checked_legs.update(legs)
            _, _, h2, r2, _ = data(u)
            assert 2*r2 >= 625*h2
assert checked_legs == {0, 1, 2}

# Same k=2 masks but two independently squareful legs.
u = (13508, 4469)
assert ink(u, 2)
aa, bb, cc = parts(u)
assert aa == mul(i, mul(pw((1, -2), 2), (1625, 2336)))
assert bb == mul(w, mul(pw((2, -3), 2), (55, 772)))
assert cc == mul((2, 7), (2200, -3231))
assert vp(aa, pi) == vp(bb, (2, -3)) == 2
assert all(e == 1 for e in factors(cc).values())

# On the original jointly controlled branches, sharp additive guard.
def a2(u):
    aa, bb, cc = parts(u)
    return Q(N(cc)**2, 16*N(aa)*N(bb))


bound = 1/(2*(1-a2((18, 149))))
radius = isqrt(bound.numerator//bound.denominator)
rows = [(a2((m,n)), (m,n)) for m in range(1, radius+1)
        for n in range(1, radius+1) if m*m+n*n <= bound and ink((m,n),2)]
assert len(rows) == 8
winner = (28,79)
assert min(rows) == (Q(795973369,796016800), winner)
assert all(p == pi or e == 1 for z in parts(winner) for p,e in factors(z).items())
assert data(winner)[2] == 199004200
nearest = sorted(u for _, u in rows if N(u) <= 7082)
assert nearest == [(28, 79), (38, 9), (68, 49)]
assert parts((38, 9))[2] == mul(pw((3, -2), 2), (1, 6))
assert N(parts((68, 49))[1]) > N(parts(winner)[1])
assert Q(5, 2)**10 < 18056
assert 10 < Q(7960168000,795973369) and data(winner)[2] < 10**10
assert Q(data(winner)[2]**3, data(winner)[3]) == Q(7960168000,795973369)
print(f"{count} exact frame/subset comparisons; translated CRT and margin checks passed.")
print("Sharp original all-frame additive comparison attained at u = 28+79i.")
