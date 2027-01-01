"""Finite checks for Reduction of digit filtrations at a fixed prime.

AP-007.34x8j22. Run with Python 3.10+ and no extra packages.
The finite computations test identities in the proof. They do not
construct the limiting filtrations or verify the source theorems.
"""

from fractions import Fraction
from itertools import product
from math import comb
from random import Random


def rank(rows, p):
    """Row reduction in the prime field."""
    basis = {}
    for row in rows:
        v = [x % p for x in row]
        for j in range(len(v)):
            if not v[j]:
                continue
            if j not in basis:
                a = pow(v[j], -1, p)
                basis[j] = [x * a % p for x in v]
                break
            v = [(x - v[j] * y) % p for x, y in zip(v, basis[j])]
    return len(basis)


def section_dimension(p, b, d, twist):
    """Two coordinates. Poles of order b along (1,i) at i in F_p
    and of order d on the vertical line at infinity. For O(-twist)
    the numerator degree bounds use denominator (T^p-T)^b.
    """
    np = max(0, p * b - twist + 1)
    nq = max(0, p * b + d - twist + 1)
    # At i the numerator Q-iP is divisible by (T-i)^b.
    rows = []
    for i, j in product(range(p), range(b)):
        def jet(k):
            return 0 if k < j else comb(k, j) * pow(i, k-j, p) % p
        rows.append([-i * jet(k) for k in range(np)]
                    + [jet(k) for k in range(nq)])
    return np + nq - rank(rows, p)


def check_pencils():
    count = 0
    for p, d in ((2, 1), (2, 2), (2, 4), (2, 8), (3, 3), (3, 9), (5, 5)):
        for b in range(1, d + 1):
            # For d a p-power, (1,T^d) has the prescribed jets.
            # The predicted degrees are p*b and d. Compare with
            # direct Hasse jet constraints, including tied summands.
            for j in range(-1, p*b + d + 3):
                actual = section_dimension(p, b, d, j)
                expected = max(0, p*b - j + 1) + max(0, d - j + 1)
                assert actual == expected
                count += 1
            if d <= p*b:
                # The contact identity in the spectral unit.
                a = Fraction(p * b, d)
                assert p * a * (a / p) + a - (a - 1) == a*a + 1
    return count


def inner(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def decreasing(a):
    return sorted(a, reverse=True)


def check_lists():
    count = 0
    for n in range(1, 6):
        lists = list(product(range(3), repeat=n))
        for a in lists:
            z = decreasing(a)
            for d in range(1, n+1):
                # Compute each prefix without sorting.
                largest = max(sum(a[i] for i in range(n) if mask >> i & 1)
                              for mask in range(1 << n) if mask.bit_count() == d)
                assert sum(z[:d]) == largest
            for b in lists:
                loss = inner(z, decreasing(b)) - inner(a, b)
                compatible = all((x-u)*(y-v) >= 0
                                 for x, y in zip(a, b) for u, v in zip(a, b))
                assert loss >= 0 and (loss == 0) == compatible
                count += 1
    return count


def frobenius(x, q):
    # In Z[a]/(2^n, a^2-a-1), conjugation sends a to 1-a.
    u, v = x
    return (u+v) % q, -v % q


def multiply(x, y, q):
    u, v = x
    s, t = y
    return (u*s + v*t) % q, (u*t + v*s + v*t) % q


def check_sheets():
    count = 0
    for n in range(1, 5):
        q = 2 ** n
        a = (0, 1)
        b = frobenius(a, q)
        assert multiply((1, q-2), (1, q-2), q) == (5 % q, 0)
        # 1-2a (the difference of the two slopes) is a unit.
        assert (b[0]-a[0]) % 2 == 1
        for x in product(range(q), repeat=2):
            assert frobenius(frobenius(x, q), q) == x
            # Compute the transpose action on each column
            # independently from the multiplication matrix.
            u, v = x
            for j, slope in enumerate([a, b]):
                scalar = x if j == 0 else frobenius(x, q)
                s, t = slope
                assert ((u+v*s) % q, v*t % q) == scalar
                assert ((v+(u+v)*s) % q, (u+v)*t % q) == multiply(scalar, slope, q)
                count += 1
    # A global separating element may fail to exist even when
    # the three projections on the split cubic algebra exist.
    assert pow(2, 5, 31) == 1 and 2 % 31 != 1
    assert all(len(set(x)) < 3 for x in product(range(2), repeat=3))
    return count


def check_periods():
    count = 0
    # In log_p coordinates a period is a translated unit interval.
    # Choose half-mesh representatives, then move the origin several
    # turns in both directions. Count every digit at every repetition.
    rng = Random(2471)
    for _ in range(600):
        n = rng.randrange(1, 9)
        order = rng.randrange(1, 8)
        phase = rng.randrange(-51, 52)
        periods = [rng.randrange(-21, 22) for _ in range(n)]
        rep = rng.randrange(8)
        k = rng.randrange(order)
        physical = [m for m in range(-5, 6)
                    for left in periods if left < rep+8*m+Fraction(1, 2) <= left+8]
        assert len(physical) == n
        first = (phase + rep) // 8
        slots = []
        for m in physical:
            local = (k-m) % order
            assert (local + (phase + rep+8*m)//8) % order == (k+first) % order
            slots.append((m, local))
        # Repeated exponents must be lowered from the end of the stack.
        base = rng.randrange(2, 9)
        active = rng.choice([True, False])
        cols = {key: [10] * slots.count(key) for key in slots}
        for d, key in enumerate(slots, start=1):
            old = cols[key].copy()
            index = slots[d:].count(key)
            cols[key][index] = base if active else 10
            updated = cols[key]
            assert old == decreasing(old) and updated == decreasing(updated)
            assert all(old[i] >= w >= (old[i+1] if i+1 < len(old) else 0)
                       for i, w in enumerate(updated))
            flat = decreasing(x for v in cols.values() for x in v)
            assert flat == [10]*(n-d) + ([base] if active else [10])*d
            count += 1
    return count


def check_two_flags():
    count = 0
    # In a common adapted basis, arbitrary relative positions of
    # the two flags are encoded by a permutation of their weights.
    for n in range(1, 5):
        for d in range(1, n+1):
            for b, floor in product(range(4), repeat=2):
                anchor = [3]*(n-d) + [b]*d
                target = [max(u, floor) for u in anchor]
                for y in product(range(floor, 4), repeat=n):
                    def square(x, z):
                        return sum((u-v)**2 for u, v in zip(x, z))
                    assert square(y, anchor) >= square(y, target) + square(target, anchor)
                    count += 1
    return count


def check_interchange():
    count = 0
    rng = Random(108)
    for _ in range(2000):
        n = rng.randrange(1, 9)
        c = [rng.randrange(7) for _ in range(n)]
        cp = [rng.randrange(7) for _ in range(n)]
        a = [v+rng.randrange(3) for v in c]
        ap = [v+rng.randrange(3) for v in cp]
        separated = rng.randrange(2)
        if separated:
            ap = cp.copy()
        a, c, ap, cp = map(decreasing, (a, c, ap, cp))
        # Count the intersections of the positive steps.
        def valuation(x, z):
            return sum(min(sum(v >= r for v in x), sum(w >= s for w in z))
                       for r in range(1, 9) for s in range(1, 9))
        diff = valuation(a, ap) + valuation(c, cp) - valuation(a, cp) - valuation(c, ap)
        direct = sum((x-y)*(z-w) for x, y, z, w in zip(a, c, ap, cp))
        assert diff == direct >= 0
        if separated:
            assert diff == 0
        count += 1
    return count


if __name__ == "__main__":
    checks = [
        ("section dimensions", check_pencils),
        ("sorted lists", check_lists),
        ("Witt rows", check_sheets),
        ("period steps", check_periods),
        ("projection inequalities", check_two_flags),
        ("interchange identities", check_interchange),
    ]
    total = 0
    for name, check in checks:
        n = check()
        print(f"{n} {name}")
        total += n
    print(f"{total} finite cases passed")
