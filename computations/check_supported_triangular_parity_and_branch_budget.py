#!/usr/bin/env python3
"""Exact finite check of supported CP-276 folds, carry, and marked global branch."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd

from sympy import Matrix, ZZ, eye, kronecker_product, zeros
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form


def smith(a):
    d = smith_normal_form(a, domain=ZZ)
    return [abs(int(d[i, i])) for i in range(min(d.shape)) if d[i, i]]


def vp(value, prime):
    out = 0
    while value % prime == 0:
        value //= prime
        out += 1
    return out


def depth(smith_vector, prime, h):
    return sum(max(h - vp(e, prime), 0) for e in smith_vector)


# Genuine CP-276 high on one pair: ++ and the two-word folded middle.
epp, epm, emp, emm = [eye(4)[:, j] for j in range(4)]
fold = Matrix.hstack(epp, epm + emp, emm, emp)
assert abs(fold.det()) == 1
high = fold[:, :2]
assert smith(high) == [1, 1]
assert abs(kronecker_product(fold, fold).det()) == 1
assert smith(kronecker_product(high, high)) == [1] * 4
assert (epm + emp)[1:3, :] == Matrix([1, 1])

# True middle two-port source into the private w=1 receivers.
graph = Matrix.vstack(eye(2), eye(2))
private_swap = Matrix([[0, 1], [1, 0]])
phase = eye(4)
phase[2:4, 2:4] = private_swap
recv = eye(4)[[1, 3], :]
off = recv * graph
on = recv * phase * graph
assert off == Matrix([[0, 1], [0, 1]])
assert on == Matrix([[0, 1], [1, 0]])
assert smith(off) == [1] and smith(on) == [1, 1] and smith(on - off) == [1]
assert smith(kronecker_product(off, high)) == [1, 1]
assert smith(kronecker_product(on, high)) == [1] * 4


def stage(n, sheets, test_carry):
    fast = Counter()
    slow = Counter()
    for i, j, s in product(range(1, n + 1), range(1, n + 1), range(2)):
        carry = i + j >= n + 2
        for a, b in ((0, 1), (1, 0)):
            na, nb = n * a + i - 1, n * b + j - 1
            assert ((na + nb) // n) % 2 == (a + b + carry) % 2 == int(not carry)
        if not test_carry or carry:
            tau = i + j < n + 1 or (i + j == n + 1 and i <= n // 2)
            fast[int(tau)] += len(sheets)
            slow[s] += len(sheets)
    return fast, slow


words = list(product(range(2), repeat=2))
sheet_checks = 0
for n in (2, 4, 6, 10, 20, 34):
    for subset in range(1, 16):
        sheets = [w for j, w in enumerate(words) if (subset >> j) & 1]
        fast, slow = stage(n, sheets, False)
        assert fast == slow == {0: n * n * len(sheets), 1: n * n * len(sheets)}
        fast, slow = stage(n, sheets, True)
        block = n * (n - 1) // 2 * len(sheets)
        assert fast == {0: 2 * block} and slow == {0: block, 1: block}
        assert Fraction(sum(k * (slow[k] - fast[k]) for k in (0, 1)), 4 * 2 * block) == Fraction(1, 8)
        sheet_checks += 1
for first, second in words:
    assert [w for w in words if w[0] == first and w[1] == second] == [
        w for w in [v for v in words if v[0] == first] if w[1] == second
    ] == [
        w for w in [v for v in words if v[1] == second] if w[0] == first
    ] == [(first, second)]


def actual_branch(m):
    """Wrap x^4=y^6=m, build literal (y^3,-x^2) kernel, evaluate x=w^3,y=w^2."""
    powers = list(product(range(4), range(6)))
    idx = {v: k for k, v in enumerate(powers)}
    n = len(powers)
    A = zeros(n, 2 * n)
    for j, (a, b) in enumerate(powers):
        for port, (aa, bb, sgn) in enumerate(((a, b + 3, 1), (a + 2, b, -1))):
            A[idx[(aa % 4, bb % 6)], port * n + j] = sgn * m ** (aa // 4 + bb // 6)
    kernel = zeros(2 * n, n)
    for row in range(n):
        left, right = [j for j in range(2 * n) if A[row, j]]
        ll, rr = int(A[row, left]), -int(A[row, right])
        d = gcd(ll, rr)
        kernel[left, row], kernel[right, row] = rr // d, ll // d
    assert A * kernel == zeros(n, n)
    assert smith(kernel) == [1] * n

    lifts = [0, 13, *range(2, 12)]
    E = zeros(12, n)
    for col, (a, b) in enumerate(powers):
        u = 3 * a + 2 * b
        dst = u % 12
        assert u >= lifts[dst] and (u - lifts[dst]) % 12 == 0
        E[dst, col] = m ** ((u - lifts[dst]) // 12)
    assert smith(E) == [1] * 12
    constrained = E * kernel[:n, :]
    assert constrained == E * kernel[n:, :]

    by_monomial = zeros(12)
    for j, a in enumerate(lifts):
        target = (a + 6) % 12
        by_monomial[target, j] = m ** ((a + 6 - lifts[target]) // 12)
    assert hermite_normal_form(constrained) == hermite_normal_form(by_monomial)
    raw = smith(by_monomial)
    assert raw == [1] * 6 + [m] * 6
    return by_monomial, raw


modulus_checks = 0
for m in (6, 12, 24, 48):
    ideal, raw = actual_branch(m)
    fs = [smith(kronecker_product(f, ideal)) for f in (off, on, on - off)]
    assert fs[0] == fs[2] == raw and fs[1] == sorted(raw * 2)
    primitive0 = smith(kronecker_product(off, eye(12)))
    primitive1 = smith(kronecker_product(on, eye(12)))
    assert primitive0 == [1] * 12 and primitive1 == [1] * 24
    for p, h in product((2, 3, 5, 7), range(1, 7)):
        inherited_delta = depth(fs[1], p, h) - depth(fs[0], p, h)
        primitive_delta = depth(primitive1, p, h) - depth(primitive0, p, h)
        d = min(h, vp(m, p))
        assert inherited_delta == depth(fs[2], p, h) == 12 * h - 6 * d
        assert primitive_delta - inherited_delta == 6 * d
        assert Fraction(inherited_delta, 8 * 12) == Fraction(2*h - d, 16)
        assert Fraction(primitive_delta - inherited_delta, 8 * 12) == Fraction(d, 16)
        modulus_checks += 1

print(f"supported folds and {sheet_checks} exact sheet/carry tests; four actual branch HNF/Smith checks and {modulus_checks} prime/depth tests passed")
