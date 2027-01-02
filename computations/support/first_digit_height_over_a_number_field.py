#!/usr/bin/env python3
"""Finite checks for The arithmetic height of a first digit over a number field.

No external packages. Integer Taylor rows and characteristic-two multiplicities
are exact. These tests do not compute any generic or factorial limit.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, gcd


def rank(rows, mod_two=False):
    """Integer row elimination, over Q or by reduction to F_2."""
    basis = {}
    for original in rows:
        v = list(original)
        if mod_two:
            v = [x % 2 for x in v]
        while any(v):
            i = next(j for j, a in enumerate(v) if a)
            if i not in basis:
                basis[i] = v
                break
            b = basis[i]
            w = [b[i] * x - v[i] * y for x, y in zip(v, b)]
            if mod_two:
                v = [x % 2 for x in w]
            else:
                factor = gcd(*w) or 1
                v = [x // factor for x in w]
    return len(basis)


def conditions(degree, constraints):
    """Columns are x_0,y_0,...,x_d,y_d. None denotes infinity.

    An entry (s,(a,b),m) means ord_s(ax+by) >= m in homogeneous degree d.
    Include all rows, even when some are identically zero.
    """
    for s, form, order in constraints:
        for i in range(order):
            row = []
            for j in range(degree + 1):
                if s is None:
                    coeff = int(degree - j == i)
                else:
                    coeff = comb(j, i) * s ** (j-i) if i <= j else 0
                row.extend(coeff * x for x in form)
            yield row


def compare_sections(degree, first, second, m, n, other):
    horizontal = [(1, first, m), (-1, second, n)] + other
    if all((x-y) % 2 == 0 for x, y in zip(first, second)):
        merged = [(1, first, m+n)] + other
    else:
        merged = [(1, first, m), (1, second, n)] + other
    dim = 2 * (degree + 1)
    return (dim - rank(conditions(degree, horizontal)),
            dim - rank(conditions(degree, merged), True))


def collisions():
    forms = [(1, 0), (0, 1), (1, 1), (1, 2), (3, 1)]
    count = strict = 0
    for first, second in product(forms, repeat=2):
        det = first[0] * second[1] - first[1] * second[0]
        if det and det % 2 == 0:
            continue  # These pairs gain an intersection in the residue field.
        for m, n in product(range(1, 4), repeat=2):
            for i, j in product(range(3), repeat=2):
                other = [(0, (1, 1), i), (None, (0, 1), j)]
                for d in range(7):
                    a, b = compare_sections(d, first, second, m, n, other)
                    assert a <= b
                    count += 1
                    strict += a < b
    assert strict
    # Without the preservation hypothesis the proposed dominance can reverse.
    # In characteristic zero (x,y)=(T-1,1) survives. A double zero of x
    # in degree one would kill x, then the mark at 0 kills y as well.
    bad = compare_sections(1, (1, 0), (1, 2), 1, 1,
                           [(0, (1, 1), 1), (None, (0, 1), 1)])
    assert bad == (1, 0)
    print(f"section comparisons {count}, strict {strict}, hostile dimensions {bad}")


def power_of_one_plus_t(exponent):
    """Coefficient support of (1+T)^exponent over F_2."""
    support = {0}
    for _ in range(exponent):
        support ^= {i+1 for i in support}
    return support


def at_one(polynomial):
    """Coefficient support after T -> T + 1."""
    result = set()
    for i in polynomial:
        result ^= power_of_one_plus_t(i)
    return result


def at_cube_root(polynomial, root):
    """The two roots are w^root, w^2=w+1. Return coefficients on 1,w."""
    values = [(1, 0), (0, 1), (1, 1)]
    result = [0, 0]
    for i in polynomial:
        a, b = values[root * i % 3]
        result[0] ^= a
        result[1] ^= b
    return tuple(result)


def pullbacks():
    count = 0
    for k in range(1, 9):
        q = 2**k
        for n in range(1, k+1):
            delta_q = 2**(k-n)
            d = q - delta_q
            # First complement in the table.
            poly = {q} ^ {q+i for i in power_of_one_plus_t(d)}
            assert (min(poly), max(poly), min(at_one(poly) ^ {0})) == (
                q+delta_q, 2*q-delta_q, d)
            assert min(at_one({q}) ^ {0}) == q
            assert min(at_one({q//2}) ^ {0}) == q//2
            for root in (1, 2):
                p = at_cube_root({q}, root)
                assert p != at_cube_root(poly, root)
                assert p != at_cube_root({q//2}, root)
                assert p == at_cube_root({q//2}, 3-root)
                count += 1
    print(f"dyadic pullbacks at the two labelled roots {count}")

def parabola_box():
    count = 0
    v = (Q(1),)*3
    for n in range(1, 10):
        delta = Q(1, 2**n)
        r, s = 1+delta, 2-delta
        for j in range(1, 1025):
            z = 1 + Q(j, 1024)
            if z <= r:
                other, charge = (r, s, 1-delta), 2
            elif z <= s:
                other, charge = (0, s, 0), s
            else:
                other, charge = (Q(1, 2),)*3, 1
            g = min(z-1, delta, 2-z)
            w = (r/z, s/z, 1/z)
            assert all(min(a, b) <= c <= max(a, b)
                       for a, b, c in zip(v, other, w))
            steps = []
            for i in range(4):
                point = w[:i] + v[i:]
                p = 2 - sum(max(0, x-y) for x, y in zip(v, point))
                b = charge - sum(max(0, x-y) for x, y in zip(other, point))
                assert min(p, b) >= 0 and p+b == sum(point)
                steps.append((p, b))
            assert steps[0] == (2, 1)
            for i, t in enumerate(w):
                p0, b0 = steps[i]
                p1, b1 = steps[i+1]
                assert (p1-p0, b1-b0) == (min(0, t-1), max(0, t-1))
            assert steps[-1] == ((2+g)/z, (2-g)/z)
            assert min(r, z) + min(s, z) + 2 - z == 3 + g
            # Equality of the HN upper and lower bounds on the supplementary row.
            for a in (Q(0), Q(1), 1/delta):
                assert a*g <= z
                assert 2 + 4*a + 4*(Q(1, 2) + a + a*a) == 4*(1+a)**2
            count += 1
    print(f"coefficient boxes, endpoint moves and contacts {count}")


def variation_and_cuts():
    count = 0
    r, s = Q(5, 4), Q(7, 4)
    for j in range(1, 1025):
        mu = 1 + Q(j, 1024)
        g = min(mu-1, Q(1, 4), 2-mu)
        for t in (r, s):
            # Put the endpoint in the lower interval, up to a null set.
            a = g if mu > t else 0
            b = g - a
            for power in range(1, 9):
                eps = Q(1, 2**power)
                perturbed = t + 2*eps*(a-b)
                assert perturbed >= 0
                gain = g*(min(perturbed, mu) - min(t, mu)) + 2*eps*g*b
                loss = 2*eps*g*g - gain
                assert 0 <= loss <= 2*eps*g*g
                if abs(mu-t) >= 2*eps*g:
                    assert loss == 0
                count += 1
        chi = int(r < mu <= s)
        f = (g*int(mu > r) + g*int(mu <= s))/2
        assert f == (g + Q(1, 4)*chi)/2
        assert f <= mu-1 and max(0, f-Q(1, 8)) == Q(1, 8)*chi
    intervals = 0
    for a in range(1, 60):
        for b in range(a+1, 2*a+1):
            # Piecewise constant identities tested at every right endpoint.
            for t in {Q(a), Q(b), Q(2*a), Q(b, 2)}:
                f = int(a < t <= 2*a) + int(Q(b, 2) < t <= b)
                assert max(0, f-1) == int(a < t <= b)
            if 5*b <= 7*a:
                left, right = Q(5*b, 7), Q(7*a, 5)
                assert right/left <= Q(49, 25) < 2
                for t in {Q(a), Q(b), left, right}:
                    f = int(a < t <= right) + int(left < t <= b)
                    assert max(0, f-1) == int(a < t <= b)
            intervals += 1
    print(f"variation tests {count}, sharp interval cuts {intervals}")


def profile_count():
    checked = 0
    for n in range(1, 38):
        total = 0
        for l in range(34*n):
            row = [max(0, 34*n-l-2*k) for k in range(1, n+1)] + [0]
            diffs = [a-b for a, b in zip(row, row[1:])]
            assert min(diffs) >= 0 and sum(diffs) == row[0]
            total += sum(diffs)
        assert Q(total, 16*n) == Q((34*n-2)*(34*n-1), 32*n)
        for k in range(1, n+1):
            periods = [(Q(2*k, j), Q(10*k, j)) for j in range(2*k, k, -1)]
            assert periods[0][0] == 1 and periods[-1][1] == Q(10*k, k+1)
            assert all(x < u < y < v for (x, y), (u, v) in zip(periods, periods[1:]))
            checked += 1
    print(f"CP397 first-digit support tests {checked}")

def neg(a):
    return tuple(-x for x in a)


def subtract(x, a):
    return tuple(y-z for y, z in zip(x, a))


def one_coupling(histogram):
    """Check all atoms including leftover fixed points, before conditioning."""
    d = len(next(iter(histogram)))
    bound = max(1, max(abs(t) for a in histogram for t in a))
    required = 2*d*bound*(2*bound+1)**d
    side = 2**(required-1).bit_length()
    box = set(product(range(side), repeat=d))
    mass = sum(histogram.values())
    pi = Counter()
    for x, u in histogram.items():
        for y, v in histogram.items():
            pi[subtract(x, y)] += Q(u*v, mass**2)
    zero = (0,)*d
    assert pi[zero] >= Q(1, (2*bound+1)**d)
    used = Q(0)
    actual = Counter()
    for a in pi:
        if a <= zero:
            continue
        back = neg(a)
        assert pi[a] == pi[back]
        perm = {}
        for b in box:
            if subtract(b, a) in box:
                continue
            x = b
            while x in box:
                y = subtract(x, back)
                if y not in box:
                    perm[x] = x
                    break
                perm[x], perm[y] = y, x
                x = subtract(y, back)
        assert set(perm) == set(perm.values()) == box
        assert all(perm[perm[x]] == x for x in box)
        counts = Counter(subtract(x, y) for x, y in perm.items())
        moved = 1 - Q(counts[zero], len(box))
        assert counts[a] == counts[back]
        assert moved >= 1 - Q(2*d*bound, side)
        weight = (pi[a] + pi[back])/moved
        used += weight
        for atom, count in counts.items():
            actual[atom] += weight*count/len(box)
    assert used <= 1
    actual[zero] += 1-used
    assert actual == pi
    return len(box)


def couplings():
    letters = [
        {(0,): 1},
        {(-3,): 1, (0,): 2, (2,): 3},
        {(-1, -1): 3, (0, 0): 2, (1, 0): 5, (-1, 1): 1},
        {(i, j): 1 for i, j in product(range(-1, 2), repeat=2)},
    ]
    for weights in product((1, 2, 4), repeat=3):
        letters.append({(i-1,): w for i, w in enumerate(weights)})
    size = sum(one_coupling(hist) for hist in letters)
    print(f"exact couplings {len(letters)}, total box sizes {size}")


def incidences():
    tests = 0
    for a, b in product(range(-8, 9), repeat=2):
        u = [(1, a, 0), (0, 1, b)]
        v = [(1, 0, 0), (0, 0, 1)]
        line = [(1, 0, -a*b)]
        assert rank(u+v) == 3 and rank(u+line) == rank(v+line) == 2
        tests += 1
        for n in range(1, 7):
            basis = [tuple(int(i == j) for j in range(n+1)) for i in range(n+1)]
            old = (0, 1) + tuple(b**j for j in range(1, n))
            u = [basis[0], old]
            v = [(1, a)+(0,)*(n-1)] + basis[2:]
            line = [(1,) + tuple(a*x for x in old[1:])]
            assert rank(u+v) == n+1 and rank(u+line) == 2 and rank(v+line) == n
            tests += 1
    print(f"coefficient incidences {tests}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so that all exact checks are enabled.")
    collisions()
    pullbacks()
    parabola_box()
    variation_and_cuts()
    profile_count()
    couplings()
    incidences()
