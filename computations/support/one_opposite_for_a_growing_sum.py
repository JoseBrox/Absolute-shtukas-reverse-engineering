#!/usr/bin/env python3
"""Finite checks for AP-007.34x8j40. Uses only the standard library.

These check the combinatorics in the proof. Lengths in a limiting lattice,
conditional normal laws and asymptotic height estimates are separate inputs.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import chain, product
from math import isqrt, prod


def windows(h):
    for k in range(h + 1, 2 * h + 1):
        yield F(2 * h, k), F(10 * h, k)


def count(h, x):
    return sum(a < x <= b for a, b in windows(h))


def primality(p):
    return p > 1 and all(p % s for s in range(2, isqrt(p) + 1))


def check_prefixes(steps):
    """Steps are (period below the top, digit, frequency) in decreasing order."""
    c = len(steps)
    current = [set((0, i) for i in range(l)) for l in range(c + 1)]
    tail = [sum(nu for _, _, nu in steps[j:]) for j in range(c)]
    assert all(tail[j] <= (c - j) * steps[j][2] for j in range(c))
    moved = 0
    for k in range(1, c + 1):
        for l in range(c, k - 1, -1):
            after = set((r, i) for r, i, _ in steps[:k])
            after.update((0, i) for i in range(l - k))
            before = current[l]
            assert len(before | after) == l + 1 and len(after) == l
            assert current[l - 1] <= (after & before)
            assert l == c or (after | before) <= current[l + 1]
            for r, i in after | before:
                assert not i or (r, i - 1) in after | before
            assert steps[k - 1][2] >= steps[l - 1][2]
            current[l] = after
            moved += 1
    for j, (r, i, _) in enumerate(steps):
        actual = sum(steps[l - 1][2] for l in range(1, c + 1)
                     if (r, i) in current[l])
        assert actual == tail[j]
    return moved


def check_orbits(S, p, n):
    t = 10 * S**2
    assert primality(S) and S % 4 == 3 and primality(p) and 10 < p <= t
    cuts = {F(t), F(p * t)}
    for scale, endpoint in product((1, S, S**2), chain(*windows(n))):
        x = scale * endpoint
        while x <= t:
            x *= p
        cuts.add(x)
    cuts = sorted(cuts)
    # Right endpoints and interiors of every cell, on each sheet.
    probes = cuts[1:] + [(a + b) / 2 for a, b in zip(cuts, cuts[1:])]
    ntests = nmoves = cross = peak = 0
    for high, alpha in product(probes, (1, -1)):
        positions, nu, sheet, r = [], high, alpha, 0
        while nu > 1:
            for scale, sign in ((1, 1), (S, -1), (S**2, 1)):
                if sheet == sign and scale < nu <= 10 * scale:
                    positions.extend((r, j, nu)
                                     for j in range(count(n, nu / scale)))
            nu /= p
            r += 1
            if p % 4 == 3:
                sheet = -sheet
        c = len(positions)
        peak = max(peak, c)
        assert all(r > 0 and j < n for r, j, _ in positions)
        assert all(u[2] >= v[2] for u, v in zip(positions, positions[1:]))
        if c:
            nmoves += check_prefixes(positions)
            ntests += 1
            assert c <= 3 * n
            # The two signed tests use the same upper part of this list.
            upper = sum(nu > S**2 for _, _, nu in positions)
            for j, (_, _, mu) in enumerate(positions):
                full = sum(v[2] for v in positions[j:])
                top = max(upper - j, 0) * mu
                loss = full - top
                assert 0 <= loss <= 20 * n * S
                if j < upper:
                    assert (n - j) * mu >= top
                if j:
                    assert prev >= loss
                prev = loss
            if p == S:
                x = positions[0][2] / S**2
                f = count(n, x)
                assert c == 3 * f
                for j in range(f):
                    actual = [sum(u[2] for u in positions[l * f + j:])
                              for l in range(3)]
                    expected = [x * ((f - j) * S**2 + f * S + f),
                                x * ((f - j) * S + f), x * (f - j)]
                    assert actual == expected
                    assert actual[0] > x * (f - j) * S**2
                    cross += 1
    assert n <= peak <= 3 * n
    assert p != S or peak == 3 * n
    return ntests, nmoves, cross


def orbit_tests():
    tests = [check_orbits(S, p, n)
             for S in (43, 47)
             for p in (13, 19, 43, 47, 83, 137, 401, 607, 809, 1601, 1999)
             for n in range(1, 6)]
    # Replacing the shortest prefix first fails the inclusion already at two.
    assert not {(1, 0)} <= {(0, 0), (0, 1)}
    print("Occupied orbit tests, single moves, inert cross terms:",
          *map(sum, zip(*tests)))

def add(*args):
    return tuple(map(sum, zip(*args)))


def scale(q, a):
    return tuple(q * x for x in a)


def mod(a, q):
    return tuple(x % q for x in a)


def lift(e):
    # e = (long word, short word) at n = 1. Extend the short word by zero.
    x, y = e
    return ((x + y) * pow(2, -1, 25) % 25,
            (x - y) * pow(14, -1, 25) % 25)


def read(a):
    assert (7**2 + 1) % 25 == 0
    return ((a[0] + 7 * a[1]) % 25, (a[0] - 7 * a[1]) % 5)


def verify_W(R, factors, a, U, Ustar, Y, E):
    def L(t):
        return scale(5**a, mod(scale(pow(5**a, -1, R), t), R))
    WD = add(scale(R, lift(E) if a == 2 else (E[1], 0)), L(Y))
    W = add(WD, L(U))
    Wstar = add(WD, L(Ustar))
    assert add(W, scale(-1, Wstar)) == add(L(U), scale(-1, L(Ustar)))
    for q in factors:
        assert mod(W, q) == mod(add(U, Y), q)
    for letter in (W, Wstar, WD):
        if a == 2:
            assert read(letter) == (R * E[0] % 25, R * E[1] % 5)
        else:
            assert read(letter)[0] % 5 == R * E[1] % 5
    assert max(map(abs, W)) < 3 * R * 5**a


def word_tests():
    # Test the grouping step separately from the input uniformity theorem.
    # All labels are distinct even if the associated U values are identical.
    M, ncases = 7, 0
    words = list(product(range(25), range(5)))
    assert all(read(lift(w)) == w for w in words)
    for counts in ((250, 375, 125), (101, 255, 394)):
        triples = Counter()
        nfibres = mixed = total = 0
        for A in product(range(M), repeat=2):
            orig, boxes, leftover = Counter(), [], []
            for j, count_j in enumerate(counts):
                U = add(A, scale(M, (j - 1, 1 - 2 * j)))
                orig[U] += count_j
                boxes.extend([[U] * 125 for _ in range(count_j // 125)])
                leftover.extend([U] * (count_j % 125))
            assert len(leftover) % 125 == 0
            boxes.extend(leftover[j:j + 125]
                         for j in range(0, len(leftover), 125))
            assert Counter(chain(*boxes)) == orig
            assert len(boxes) * 125 == sum(counts)
            for box in boxes:
                Ustar = box[0]
                mixed += int(len(set(box)) > 1)
                total += 1
                for E, U in zip(words, box):
                    triples[A, E] += 1
                    assert mod(U, M) == A
                    # The second row can depend on its own short word.
                    Y = scale(M, add(lift(E), (3, -9)))
                    for a, factors in ((2, (13**2, 43**4, 137**3)),
                                       (1, (13, 43, 137))):
                        Y0 = scale(M, (-3, 10)) if a == 2 else Y
                        verify_W(prod(factors), factors, a, U,
                                 Ustar if a == 2 else U, Y0, E)
                        ncases += 1
            nfibres += 1
        assert set(triples.values()) == {sum(counts) // 125}
        assert len(triples) == nfibres * 125
        assert mixed <= 3 * nfibres and (mixed == 0) == (counts[0] == 250)
    print("Both coefficient constructions, including mixed boxes:", ncases)


def transfer_tests():
    small = large = 0
    q = 13
    # z = log(4 q^a), H_0 = log(q^d). Verify the coefficient estimate
    # multiplicatively, without floating point comparisons.
    for n in range(1, 8):
        for a in range(2 * n, 8 * n + 1):
            for d in range(a - n + 1):
                b0, b = a - n, min(a - n, a - d)
                assert n <= b <= b0
                assert (4 * q**a)**2 <= 16 * q**(b + b0 + d + 2 * n)
                for x in (-q**d, -1, 0, q**d):
                    G = q**a - 1 + q**b * x
                    assert (G + 1) % q**b == 0 and abs(G) <= 2 * q**a
                    small += 1
    for radix, k in product((3, 5, 11), (3, 4, 6)):
        for w in range(-radix**k + 1, radix**k, max(1, radix**k // 51)):
            digits = [(1 if w >= 0 else -1) * (abs(w) // radix**i % radix)
                      for i in range(k)]
            for mid in product((0, q - 1), repeat=k - 1):
                B = (0,) + mid + (0,)
                terms = [v - B[i] + radix * B[i + 1] for i, v in enumerate(digits)]
                assert sum(f * radix**i for i, f in enumerate(terms)) == w
                assert max(map(abs, terms)) <= radix * (q + 1)
                nxt = 0
                for i in range(k - 1, 0, -1):
                    nxt = digits[i] + radix * nxt - terms[i]
                    assert nxt == B[i]
                large += 1
    print("Small and large house transfers:", small, large)

def moments():
    # r(x) = a + b/x. Integrals are recorded as constant + c*log(2).
    # All the pieces with b != 0 have endpoint ratio two.
    c, l, c2, l2 = 0, 0, 0, 0
    for u, v, a, b in ((1, 2, 2, -2), (2, 5, 1, 0), (5, 10, -1, 10)):
        assert not b or v == 2 * u
        c += a * (v - u)
        l += b
        c2 += a**2 * (v - u) + b**2 * (F(1, u) - F(1, v))
        l2 += 2 * a * b
    assert (c, l, c2, l2) == (0, 8, 24, -28)

    def integral_D(power):
        return sum(F(a, 32 * (power + j + 1))
                   for j, a in enumerate((34**2, -136, 4)))

    D, D1 = integral_D(0), integral_D(1)
    assert (D, D1, D - D1) == (F(817, 24), F(1601, 96), F(1667, 96))
    # log 2 = 2 atanh(1/3). Bound the omitted tail by a geometric series.
    lo = 2 * sum(F(1, j * 3**j) for j in range(1, 16, 2))
    hi = lo + 2 * F(1, 17 * 3**17) / (1 - F(1, 9))
    for L in (lo, hi):
        A0, A1 = D * l * L, D1 * (c2 + l2 * L)
        C0, C1 = (D - D1) * (c2 + l2 * L), 289 * L
        assert 79 < C0 < 80 and 112 < A0 - A1 < 113 and 200 < C1 < 201

    nchecks = 0
    for n in range(1, 15):
        cuts = sorted({F(1), F(2), F(5), F(10)}
                      | {x for h in range(1, n + 1) for w in windows(h) for x in w})
        weight = 0
        for left, x in zip(cuts, cuts[1:]):
            f = [count(h, x) for h in range(n + 1)]
            r = min(2 - 2 / x, 1, 10 / x - 1)
            assert all(abs(v - h * r) <= 1 for h, v in enumerate(f))
            assert all(b - a in (0, 1) for a, b in zip(f, f[1:]))
            weight += (x - left) * f[n]
            for j in range(f[n]):
                h = next(i for i, t in enumerate(f) if t > j)
                assert abs(j - h * r) <= 2
                d = 34 * n - 2 * h
                assert sum(max(34 * n - t - 2 * h, 0)
                           for t in range(34 * n)) == d * (d + 1) // 2
                nchecks += 1
        assert weight == sum(F(8 * n, k) for k in range(n + 1, 2 * n + 1))
    print("All rational moments and first digit occurrences:", nchecks)


if __name__ == "__main__":
    orbit_tests()
    word_tests()
    transfer_tests()
    moments()
