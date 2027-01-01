"""Finite checks for The local lattice pairing and a prime sum inequality.

AP-007.34x8j23. Requires Python 3.10+ and the standard library only.
Run without -O. These are checks of specific identities in the arguments,
not a verification of the limiting constructions or of any zero theorem.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod
from random import Random


def prefixes(heights):
    """Repeated copies of one height mean successive digits."""
    used = Counter()
    seen = set()
    ans = []
    for h in heights:
        used[h] += 1
        seen.add((h, used[h]))
        ans.append(frozenset(seen))
    return ans


def move(targets, gaps):
    n, d = len(gaps), len(targets)
    high = max(targets) + 1
    w = [sum(gaps[i:]) for i in range(n)]
    now = [high] * n
    for j, h in enumerate(targets):
        v = w[:j] + [sum(min(g, h) for g in gaps[i:]) for i in range(j, n)]
        assert all(y <= x for x, y in zip(w, v))
        assert v == sorted(v, reverse=True)
        diff = [a-b for a, b in zip(v, v[1:] + [0])]
        before = prefixes(now)
        now[j] = h
        after = prefixes(now)
        chain = before.copy()
        for ell in reversed(range(j, n)):
            assert diff[ell] <= min(k for k, _ in before[ell] | after[ell])
            for cand in (before[ell], after[ell]):
                if ell:
                    assert chain[ell-1] < cand
                if ell + 1 < n:
                    assert cand < chain[ell+1]
            chain[ell] = after[ell]
        assert chain == after
        assert [sum(diff[i:]) for i in range(n)] == v
        w = v
    direct = sum(min(g, h) for j, h in enumerate(targets) for g in gaps[j:])
    assert sum(w[:d]) == direct
    # The same expression as a count integrated over u.
    by_counts = sum(min(l, sum(h >= u for h in targets))
                    for l, g in enumerate(gaps, 1) for u in range(1, g+1))
    assert by_counts == direct


def check_moves():
    count = 0
    for n in range(1, 5):
        for d in range(1, n+1):
            for hs in combinations_with_replacement((1, 2, 4, 8), d):
                for gaps in product((0, 1, 3, 7), repeat=n):
                    move(hs[::-1], gaps)
                    count += 1
    # Taking prefixes from the short end instead would fail here.
    assert not prefixes([4])[0] <= prefixes([8, 8])[1]
    return count


def check_costs():
    count = 0
    for n in range(1, 8):
        for a in combinations_with_replacement(range(n+1), 5):
            direct = sum(max(0, sum(min(k, x) for x in a)-k)
                         for k in range(1, n+1))
            pairs = sum(x*y for x, y in combinations(a, 2))
            loss = comb(max(sum(a)-n, 0), 2)
            assert direct == pairs - loss
            for x in a:
                assert sum(min(k, x) for k in range(1, n+1)) == n*x - comb(x, 2)
            count += 1
    return count


def orbit_energy(heights, n, p, bound):
    """Here heights are physical heights divided by lambda."""
    items = sorted(heights.elements(), reverse=True)
    total = sum(items)
    second = sorted(list(heights) + [0, 0], reverse=True)[1]
    padded = items + [0]*(n+1)
    gaps = [min(second, padded[i]) for i in range(1, n+1)]
    direct = 0
    for ell, g in enumerate(gaps, 1):
        def net(u):
            return sum(min(ell, m)*min(h, u) for h, m in heights.items()) - ell*u
        assert net(g) == max(net(c) for c in [0] + list(heights))
        direct += net(g)
    pair_cost = sum(min(a, b) for a, b in combinations(items, 2) if a != b)
    left = comb(max(len(items)-n, 0), 2)
    loss = 0
    prev = 0
    for h in sorted(heights):
        loss += (h-prev)*left
        left = comb(max(sum(m for u, m in heights.items() if u > h)-n, 0), 2)
        prev = h
    assert direct == pair_cost-loss
    assert sum(gaps) <= n*second
    assert sum(gaps) <= 3*bound*second
    assert sum(gaps) <= total
    return pair_cost


def check_orbits():
    """Compare direct Lebesgue lengths to integrals on twisted sheet orbits."""
    rng = Random(6043)
    count = 0
    for p in (2, 3, 5, 11):
        for size in (1, 2, 3, 4):
            for _ in range(32):
                shift = rng.randrange(size)
                nwin = rng.randint(2, 10)
                # Ratio two. Include repetitions at the same sheet and height.
                pool = [(rng.randrange(size), rng.choice((1, 2, 5, 11, 17, 24)))
                        for _ in range(nwin)]
                windows = [rng.choice(pool) for _ in range(nwin)]
                top = max(2*a for _, a in windows)
                powers = [1]
                while powers[-1]*p <= top:
                    powers.append(powers[-1]*p)
                direct = F(0)
                for e, h in enumerate(powers[1:], 1):
                    for (j, a), (k, b) in product(windows, repeat=2):
                        if (j+e*shift) % size == k:
                            direct += max(F(0), min(F(2*a, h), 2*b) - max(F(a, h), b))
                cuts = {F(1), F(p)}
                for _, a in windows:
                    for h in powers:
                        for x in (a, 2*a):
                            if h < x < p*h:
                                cuts.add(F(x, h))
                cuts = sorted(cuts)
                answer = F(0)
                for k, (low, high) in product(range(size), zip(cuts, cuts[1:])):
                    lam = (low+high)/2
                    occupied = Counter()
                    for c, h in enumerate(powers):
                        for j, a in windows:
                            if (k-c*shift) % size == j and a < h*lam <= 2*a:
                                occupied[h] += 1
                    if not occupied:
                        continue
                    assert sum(occupied.values()) <= nwin
                    H = max(occupied.values())
                    for n in {H, max(H, sum(occupied.values())-1)}:
                        result = orbit_energy(occupied, n, p, H)
                    answer += result*(high-low)
                assert direct == answer
                count += 1
    return count


def check_moduli():
    """Simultaneous uniformity of a scalar, including the zero shift."""
    count = 0
    for M, a, b in product((1, 2, 4, 8, 16), (3, 9, 27), (5, 25)):
        mods = (M, a, b)
        span = sum(x-1 for x in mods)
        U = Counter(sum(t)-span//2 for t in product(*(range(x) for x in mods)))
        assert max(U)-min(U) == span
        assert max(map(abs, U)) == (span+1)//2
        for W in (-5, -1, 0, 3):
            for m in mods:
                freqs = Counter()
                for u, weight in U.items():
                    v = u + M*W
                    assert v % M == u % M
                    freqs[v % m] += weight
                assert len(freqs) == m and set(freqs.values()) == {prod(mods)//m}
                count += 1
    return count


def check_precision():
    count = 0
    primes = (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)
    for total in range(2, 15):
        for H in range(1, total):
            for top in (5, 7, 13, 24, 25, 29, 49, 121, 126):
                k = min(total, 2*H)
                spent = 0
                for p in primes:
                    if p > top:
                        break
                    layers = 1
                    while p**layers <= top:
                        layers += 1
                    capacity = min(total, H*layers)
                    precision = max(H, capacity-1)
                    assert p**precision <= min(top**(total-1), p**(H-1)*top**H)
                    assert p**precision <= top**(k-1)
                    spent += p**precision
                assert spent <= top**k
                count += 1
    return count


def check_sampling():
    """Exact expectations of all entries of the second moment matrix."""
    count = 0
    for n in range(1, 11):
        moments = Counter()
        for bits in product(range(2), repeat=n+1):
            active = [b for b in range(n) if bits[b] and not bits[b+1]]
            assert all(j-i >= 2 for i, j in zip(active, active[1:]))
            moments.update(product(active, repeat=2))
        for i, j in product(range(n), repeat=2):
            expected = 4 if i == j else 0 if abs(i-j) == 1 else 1
            assert 16*moments[i, j] == (1 << (n+1))*expected
            count += 1
    return count


def check_phases():
    """Signed permutation matrices and characters with values in {1,i,-1,-i}.

    Products and sums have small integral real and imaginary parts exactly
    representable by Python's complex type.
    """
    units = (1, 1j, -1, -1j)
    groups = [
        [((x,),) for x in units],
        [((x, 0), (0, y)) if diag else ((0, x), (y, 0))
         for x, y, diag in product((-1, 1), (-1, 1), range(2))],
    ]
    count = 0
    for group in groups:
        d = len(group[0])
        for a, b, delta in product(group, group, units):
            trace = sum(b[i][j]*a[i][j].conjugate() for i, j in product(range(d), repeat=2))
            total = 0
            for i, j, phase in product(range(d), range(d), units):
                x = 1 + (phase*delta*a[i][j]).real
                y = 1 + (phase*b[i][j]).real
                assert min(x, y) >= 0
                total += x*y
            assert total == 4*d*d + 2*(delta.conjugate()*trace).real
            count += 1
    return count


def check_exponential_mixtures():
    count = 0
    for k in range(1, 10):
        rates = [F(1, 1+i**3) for i in range(1, k+1)]
        law = [F(i, k*(k+1)//2) for i in range(1, k+1)]
        assert sum(law) == 1
        mass = 0
        for (a, u), (b, v) in product(zip(rates, law), repeat=2):
            mass += u*v*b/(a+b)
            # Exact Laplace transform for test kernel exp(-c u).
            for c in (0, 1, 2, 5):
                triangle = a*b/(a+c)/(a+b)
                assert triangle == b/(a+b)*(a/(a+c))
                if c == 0:
                    assert triangle + a/(a+b) == 1
                count += 1
        assert mass == F(1, 2)
    return count


if __name__ == "__main__":
    checks = [
        ("ordered moves", check_moves),
        ("residue costs", check_costs),
        ("orbit integrals", check_orbits),
        ("simultaneous congruences", check_moduli),
        ("precision budgets", check_precision),
        ("sampling moments", check_sampling),
        ("phase averages", check_phases),
        ("exponential mixtures", check_exponential_mixtures),
    ]
    total = 0
    for label, check in checks:
        n = check()
        print(f"{n} {label}")
        total += n
    print(f"{total} finite cases passed")
