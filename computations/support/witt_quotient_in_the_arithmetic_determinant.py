#!/usr/bin/env python3
"""Finite checks for AP-007.34x8j27. Use Python 3.11+ with assertions enabled.

All finite vector spaces and bounds below use exact arithmetic. The tests
concern the proofs in the indicated sections. No sampled model of the
limiting height or of the conditional spectral law is used.
"""

from fractions import Fraction as Q
from itertools import combinations, product
from math import prod


def vectors(p, n):
    return product(range(p), repeat=n)


def subspaces(p, n):
    """Enumerate all subspaces by unique reduced row echelon matrices."""
    for r in range(n + 1):
        for pivots in combinations(range(n), r):
            free = [(i, j) for i in range(r) for j in range(pivots[i] + 1, n)
                    if j not in pivots]
            for entries in vectors(p, len(free)):
                rows = [[int(j == k) for j in range(n)] for k in pivots]
                for (i, j), a in zip(free, entries):
                    rows[i][j] = a
                cols = list(zip(*rows))
                yield frozenset(tuple(sum(x * y for x, y in zip(v, col)) % p
                                      for col in cols) if r else (0,) * n
                                for v in vectors(p, r))


def dim(p, space):
    d, q = 0, len(space)
    while q > 1:
        assert q % p == 0
        q //= p
        d += 1
    assert q == 1
    return d


def loss(p, L, K):
    return dim(p, L) - dim(p, L & K)


def relation(p, n, pairs):
    """Section 4. Check the iterates and all scalar kernels on a relation."""
    zero = (0,) * n
    cols = {b for a, b in pairs}
    horizontal = {a for a, b in pairs if b == zero}
    k = dim(p, horizontal)
    W = {zero}
    approximations = []
    for j in range(n + 1):
        next_W = {a for a, b in pairs if b in W}
        b_j = loss(p, W, cols)
        nu_j = dim(p, {b for a, b in pairs if a == zero and b in W})
        delta = dim(p, next_W) - dim(p, W)
        assert W <= next_W and delta == k - b_j - nu_j
        assert (j + 1) * delta <= n
        approximations.append(b_j)
        if W == next_W:
            break
        W = next_W
    else:
        raise AssertionError("iteration did not stabilize")
    local = {(a, b) for a, b in pairs if a in W and b in W}
    assert {a for a, b in local} == W
    assert {b for a, b in local} == W & cols
    B = loss(p, W, {b for a, b in local})
    for j, b_j in enumerate(approximations):
        assert 0 <= (j + 1) * (B - b_j) <= n

    total = 0
    for i in range(1, p):
        def difference(a, b):
            return tuple((v - i * u) % p for u, v in zip(a, b))

        assert {difference(a, b) for a, b in local} == W
        slope = {a for a, b in pairs if difference(a, b) == zero}
        incidence = k - dim(p, slope)
        assert incidence <= B
        total += B - incidence
    assert 0 <= total <= n - dim(p, W)
    return B, len(approximations), total


def all_relations():
    tested = sharp = 0
    for p in (2, 3, 5):
        count = 0
        for space in subspaces(p, 4):
            pairs = {(v[:2], v[2:]) for v in space}
            b, n_steps, excess = relation(p, 2, pairs)
            assert 0 <= b <= 2 and n_steps <= 3
            sharp += int(excess == 2)
            count += 1
        assert count == 2 + 2 * (1 + p + p**2 + p**3) + (p**2 + 1) * (p**2 + p + 1)
        tested += count
    # Nilpotent relation. At j=n-1 the finite iteration error is n/(j+1).
    for n in range(1, 10):
        pairs = {(a, a[1:] + (0,)) for a in vectors(2, n)}
        assert relation(2, n, pairs) == (1, n + 1, 0)
    assert sharp > 0
    print(f"Relations: {tested} exhaustive, {sharp} sharp scalar bounds, 9 chains.")

def step(line, height, s):
    return line if height >= s else {0}


def chain(p, U, targets, slopes):
    """The actual subspace for nested expansions, here on residue lines."""
    return {(x,) + tuple((i * x + y) % p for i, y in zip(slopes, v))
            for x in U for v in product(*targets)}


def signed(p, L, K, s):
    return int(s <= 0) * dim(p, K) - dim(p, L & K)


def check_lattices():
    static = paid = hostile = 0
    for p in (2, 3, 5, 7):
        line, zero = set(range(p)), {0}
        for U, target in ((line, line), (line, zero), (zero, zero)):
            base = chain(p, U, (target,), (0,))
            for i in range(1, p):
                moved = chain(p, U, (target,), (i,))
                assert moved == {(x, (b + i * x) % p) for x, b in base}
                assert len(moved) == len(base) == len(U) * len(target)
                if U == target:
                    assert moved == base
                else:
                    # At L=D_i a single nonzero shear gives a strict decrease.
                    assert signed(p, moved, moved, 1) < signed(p, moved, base, 1)
                    hostile += 1
                for a in range(-2, 3):
                    prices = [0, 0]
                    for s in range(-2, 4):
                        row, added = step(line, a, s), step(line, 0, s)
                        L = set(product(row, added))
                        for j, (K, cut) in enumerate(((base, U), (moved, target))):
                            value = signed(p, L, K, s)
                            expected = -dim(p, row & cut) if s > 0 else loss(p, U, row)
                            assert value == expected
                            prices[j] += value
                    assert prices[1] - prices[0] == max(0, a) * loss(p, U, target)
                    static += 1
                # Paid extension on positions one and two. The moving subspace
                # is supported on positions one and three. We compare negative
                # heights. Positive steps of the opposite must miss U.
                for scalar in range(2, p - 1):
                    for height, s in product(range(-1, 2), range(-1, 3)):
                        old, free = step(line, height, s), step(line, 0, s)
                        if s > 0 and old & U != zero:
                            continue
                        L = {((scalar * b + x) % p, (b + scalar * x) % p, c)
                             for b, x, c in product(free, old, free)}
                        assert len(L) == len(free)**2 * len(old)
                        for K in (base, moved):
                            extended = {(x, 0, y) for x, y in K}
                            assert signed(p, L, extended, s) == signed(
                                p, set(product(old, free)), K, s)
                        paid += 1
    print(f"Static comparisons: {static}, paid steps: {paid}, hostile steps: {hostile}.")


def check_projections():
    nested = sign_cases = mean_cases = 0
    for p in (2, 3, 5):
        line, zero = set(range(p)), {0}
        spaces = list(subspaces(p, 3))
        X = {(x, 0, 0) for x in line}
        Y = {(0, b, c) for b, c in vectors(p, 2)}
        # Metric and cost inequalities on the two signs.
        data = []
        for L in spaces:
            px = {(x, 0, 0) for x, b, c in L}
            py = {(0, b, c) for x, b, c in L}
            data.append((L, px, py))
            for pos, lx, ly in ((True, L & X, py), (False, px, L & Y)):
                assert dim(p, L) == dim(p, lx) + dim(p, ly)
                for ax, ay in product(({(0, 0, 0)}, X), ({(0, 0, 0)}, Y)):
                    split = {(x, b, c) for x, _, _ in ax for _, b, c in ay}
                    assert dim(p, L & split) <= dim(p, lx & ax) + dim(p, ly & ay)
            for r in range(4):
                marks = [line] * r + [zero] * (3 - r)
                U = marks[0]
                costs = []
                for j in range(3):
                    total = 0
                    for active in product(range(1, p), repeat=j):
                        slopes = active + (0,) * (2 - j)
                        K = chain(p, U, marks[1:], slopes)
                        assert len(K) == p**r
                        assert K & X == {(x, 0, 0) for x in marks[j]}
                        assert {(x, 0, 0) for x, b, c in K} == {(x, 0, 0) for x in U}
                        total += signed(p, L, K, 1)
                        # Above zero the cost on the projected extra block
                        # can be negative. Below zero its cost is nonnegative.
                        pb = {(0, b, c) for x, b, c in K}
                        assert signed(p, L, K, 1) >= -dim(p, L & X & K) - dim(p, py & pb)
                        assert signed(p, L, K, 0) >= loss(p, U, {x for x, b, c in px})
                        assert dim(p, py & pb)**2 <= dim(p, py) * dim(p, pb)
                        sign_cases += 2
                    costs.append(Q(total, (p - 1)**j))
                    mean_cases += 1
                for a, b in zip(costs, costs[1:]):
                    assert b - a >= -Q(1, p - 1)
        for L1, _, _ in data:
            for L0, px, _ in data:
                if L1 <= L0:
                    assert (L1 & X) <= px
                    nested += 1
    print(f"Projection inequalities: {sign_cases}, nested pairs: {nested}, chain means: {mean_cases}.")

def check_mass():
    """Section 6. Conservative rational bounds, using 3 < pi < 22/7 and 2 < e < 3."""
    limit = 512
    rho = 2**115
    eps = Q(1, 2**30)
    inv = Q(1, 8)
    kappa = inv / rho
    assert (4 * eps + 2 * eps / rho + kappa) * 2 < Q(1, 100)
    assert (eps + 2 * eps / rho + kappa) < Q(1, 4)
    for d in (1, 2):
        det = (d + 2) * (4 * d - 2) - (2 * d)**2
        # The exponent in the normal density on the rectangle is at most 1.
        assert (Q(4 * d - 2, 100**2) + Q(4 * d, 100) + d + 2) <= 2 * det
        assert (2 * Q(22, 7) * 3)**2 * det < 64**2 * 2 * d
    # Conditional mean C*/2, variance s^2/2. Use exp(-v) >= 1-v.
    assert 1 - (Q(1, 2) + Q(1, 100))**2 >= Q(1, 2)
    # Standard tail at 1/sqrt(2) >= 1/2 - 1/(2 sqrt(pi)) > 1/8.
    assert Q(1, 4 * 3) < (Q(1, 2) - Q(1, 8))**2
    assert prod((inv**2 / (2**11 * limit**2))**2 / (2 * d)
                for d in (1, 2)) >= Q(1, 2**144)
    assert Q(1, 2 * limit**2 - 1) > Q(1, 2**19)
    assert 2 * 2 * limit**2 * 4 == 2**22
    # Multiply the desired inequality by rho^4. The remainder only decreases.
    assert Q(1, 2**19) * (Q(1, 2**78) - Q(2**22, rho**36)) >= Q(1, 2**98)
    assert Q(1, 2**98) * inv >= Q(1, 8 * rho**16)
    assert (18 * inv**2 / 6)**2 < 1
    # Upper bound in the doubled integral, using e > 2.
    assert 6 * kappa <= 2 * eps and eps**-2 == 2**60
    assert (Q(1, 2**80) - Q(2**22, rho**36)) * Q(1, 2**19) >= Q(1, 2**100)
    for r in range(rho, rho + 100):
        q = min(r, rho + 1)
        c = -(r % 2) * eps / r
        low = -(q % 2) * eps / q
        assert 0 <= c - low <= Q(1, 2**27) * inv / q
        assert 2 * (c - low) <= inv / (4 * q)
        assert Q(r) * eps / (2 * r) == Q(q) * eps / (2 * q)
    assert Q(2**60, 2**(4 * 160)) < Q(1, 2**102 * (rho + 1)**4)
    # Error in the limiting coefficient. Use 2 log 10 < 3 log 5.
    assert 10**2 < 5**3
    assert Q(17, 8)**2 * 3 * 129 / 16 < 12**2
    assert 28 + Q(14, 6) < 32
    assert 4 * eps + 11 * (eps + inv) + 20 < 22
    print("Corner: densities, mass, area, both margins and coefficient bounds.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    all_relations()
    check_lattices()
    check_projections()
    check_mass()
