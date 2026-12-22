"""Exact replay of the native four-site symmetric-price calculation."""

from collections import Counter
from itertools import permutations, product

from sympy import Matrix, ZZ, eye, kronecker_product, zeros
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form


def rank_mod(matrix, prime):
    """Row rank over the specified prime field, using integer arithmetic."""
    rows = [[int(x) % prime for x in matrix.row(i)] for i in range(matrix.rows)]
    rank = 0
    for col in range(matrix.cols):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][col]), None)
        if pivot is None:
            continue
        rows[pivot], rows[rank] = rows[rank], rows[pivot]
        unit = pow(rows[rank][col], -1, prime)
        for i in range(rank + 1, len(rows)):
            scale = rows[i][col] * unit % prime
            if scale:
                rows[i] = [(x - scale * y) % prime for x, y in zip(rows[i], rows[rank])]
        rank += 1
    return rank


def verify_triple_sum(d):
    tensor = kronecker_product
    basis = eye(3)
    c, x, z = [basis[:, j] for j in range(3)]
    u0, w = c + d * x, z - x
    arms = ((c, x), (u0, w), (c, z))
    normals = [Matrix([row]) for row in ([0, 0, 1], [d, -1, -1], [0, 1, 0])]
    h3 = Matrix.hstack(*(tensor(*word) for arm in arms for word in product(arm, repeat=3)))
    k_cols = Matrix.hstack(tensor(h3, basis), tensor(basis, h3))
    dual = Matrix.vstack(*(
        tensor(normals[i], normals[j], normals[k], normals[i])
        for i, j, k in permutations(range(3))
    ))
    assert dual * k_cols == zeros(6, k_cols.cols) and dual.rank() == 6

    equations = Matrix.vstack(*(row.T for row in k_cols.T.nullspace()))
    _, fixed = k_cols.T.rref()
    pivots = tuple(i for i in range(81) if i not in fixed)
    assert len(pivots) == 6 and all(q.q == 1 for q in equations)
    assert equations[:, list(pivots)] == eye(6)
    free = [i for i in range(81) if i not in pivots]
    saturation = zeros(81, 75)
    for j, k in enumerate(free):
        saturation[k, j] = 1
        for l, row in enumerate(pivots):
            saturation[row, j] = -equations[l, k]
    assert dual * saturation == zeros(6, 75)
    assert saturation[free, :] == eye(75)
    assert saturation * k_cols[free, :] == k_cols
    hnf = hermite_normal_form(k_cols[free, :])
    assert hnf.cols == 75
    snf = smith_normal_form(hnf, domain=ZZ)
    factors = Counter(abs(snf[i, i]) for i in range(75))
    assert factors == {1: 69, d: 6}

    words = list(product(range(3), repeat=4))
    pairs = list(product(range(3), repeat=2))
    signs = {(1, 2): 1, (2, 1): -1}
    contraction = zeros(27, 81)
    for edge in range(3):
        for i, word in enumerate(words):
            rest = tuple(word[j] for j in range(4) if j not in (edge, edge + 1))
            contraction[edge * 9 + pairs.index(rest), i] = signs.get(
                (word[edge], word[edge + 1]), 0
            )
    primes = (2,) if d == 2 else (2, 7)
    ranks = [(p, rank_mod(contraction * saturation, p), rank_mod(contraction * k_cols, p))
             for p in primes]
    assert all(a == 22 and b == 16 for _, a, b in ranks)

    # The explicit original-prefix vector supplies the missing outer digit.
    witness = tensor(u0, w, w, x) - tensor(c, z, z, x) - tensor(c, x, x, z)
    assert contraction * witness == Matrix.vstack(d * tensor(w, x), zeros(9, 1), -d * tensor(x, w))
    ell = Matrix([[signs.get(pair, 0) for pair in pairs]])
    assert (tensor(ell, ell) * witness)[0] == -d
    print(f"d={d}: pivot columns {pivots}; Smith counts {dict(factors)}; "
          f"(prime, saturation rank, image rank)={ranks}; witness square row={-d}")


def check_pairing(free, torsion, q):
    assert free == sorted(free) and torsion == sorted(torsion, reverse=True)
    pairs = len(torsion) - q
    gain = sum(torsion[:q]) + sum(free[pairs:])
    gain += sum(max(a, b) for a, b in zip(free[:pairs], torsion[q:]))
    assert gain == sum(sorted(free + torsion, reverse=True)[:len(free) + q])
    return gain


def free_length(substrate, h, v, r, i, eta):
    return max(0, h - v * (eta + (i if substrate != "I" else 0) + (r if substrate == "M" else 0)))


def torsion_length(substrate, h, v, r):
    return min(v, max(0, h - v * (r if substrate == "M" else 0)))


def verify_caps():
    # The rank counts use one rare multiplier block: 24 unit and 1 shifted.
    rare = (24, 1)
    unforced = [(r, i, 0) for r, i in ((1, 1), (0, 1), (1, 0), (0, 0))
                for _ in range((47 if i else 37) * rare[r])]
    torsion = [r for r in (0, 1) for _ in range(16 * rare[r])]
    assert len(unforced) == 84 * 25 and len(torsion) == 16 * 25
    checks = 0
    for substrate, v, h in product(("I", "L", "M"), range(3), range(1, 8)):
        a = [free_length(substrate, h, v, *axis) for axis in unforced]
        b = [torsion_length(substrate, h, v, r) for r in torsion]
        for q in range(len(torsion) + 1):
            check_pairing(a, b, q)
            checks += 1
    print(f"Opposite-order cap checks: {checks}")

    squares = [r for r in (0, 1) for _ in range(rare[r])]
    others = [(r, i, 0) for r in (0, 1) for i in (0, 1)
              for _ in range((46 if i else 37) * rare[r])]
    m, tau = len(squares), len(torsion)
    assert len(others) + m == 84 * m
    checks = 0
    low, deep = {}, {}
    for a0 in range(m + 1):
        axes = others + [(r, 1, int(j >= a0)) for j, r in enumerate(squares)]
        axes.sort(key=lambda axis: (axis[1] + axis[2], axis[0]), reverse=True)
        for substrate, h in product(("I", "L", "M"), range(1, 5)):
            a = [free_length(substrate, h, 1, *axis) for axis in axes]
            b = [torsion_length(substrate, h, 1, r) for r in torsion]
            unforced_length = sum(free_length(substrate, h, 1, r, i, 0) for r, i, _ in axes)
            for q in sorted({0, 1, 2, tau // 2, tau - 2, tau - 1, tau}):
                gain = check_pairing(a, b, q)
                extra = unforced_length + sum(b) - gain
                shallow = max(tau - q, m - a0)
                deep_cap = tau - q + m - a0
                if substrate == "I":
                    assert extra == (shallow if h == 1 else deep_cap)
                if substrate == "L":
                    assert extra == (0 if h == 1 else shallow if h == 2 else deep_cap)
                    if 2 * q + a0 <= 2:
                        if h == 2:
                            low[q, a0] = extra
                        if h == 3:
                            deep[q, a0] = extra
                checks += 1
    assert {pair for pair, cap in low.items() if cap == min(low.values())} == {(1, 0)}
    assert {pair for pair, cap in deep.items() if cap == min(deep.values())} == {(0, 2)}
    print(f"Outer-square cap checks: {checks}; raw depth 2 and 3 minimizing (q,a): "
          f"{min(low, key=low.get)}, {min(deep, key=deep.get)}")


if __name__ == "__main__":
    for d in (2, 14):
        verify_triple_sum(d)
    verify_caps()
