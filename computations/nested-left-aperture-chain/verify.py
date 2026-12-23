"""Replay the exact integral frame for a finite chain of strict left apertures.

Run with Python 3 and SymPy: python3 verify.py
The finite models verify the algebra of the primitive graph splittings.
The physical origins of the original bands are proved in the companion note.
"""

from itertools import product
from math import gcd, lcm, prod
from random import Random

from sympy import Matrix, diag, eye, zeros
from sympy.matrices.normalforms import hermite_normal_form as hnf


def valuation(q, p):
    q = abs(q)
    v = 0
    while q % p == 0:
        q //= p
        v += 1
    return v


def verify(widths, rng):
    k, d = len(widths), sum(widths)
    f, h0, bottom_rank = 3, 2, 2
    paid = d + f                  # P' = projected E_1,...,E_k plus F
    d0 = paid + h0                # then H_0, before the D bands
    b0, n = d0 + d, d0 + d + bottom_rank
    unit = eye(n)
    u = [unit[:, j] for j in range(n)]
    zero = zeros(n, 1)
    cuts = [0]
    for width in widths:
        cuts.append(cuts[-1] + width)
    band = [i for i, width in enumerate(widths) for _ in range(width)]

    triangular = eye(d)
    for a, b in product(range(d), repeat=2):
        if band[a] < band[b]:
            triangular[a, b] = rng.choice((-4, -3, -2, -1, 1, 2, 3))
    triangular_inv = triangular.inv()

    # Noncoordinate projected E bands with completely free H_0 spill.
    mix = eye(n)
    for i in range(1, paid):
        mix[i, i - 1] = i % 5 + 1
    mix_inv = mix.inv()
    e = [
        mix[:, a]
        + sum((triangular[b, a] * u[d0 + b] for b in range(d)), zero)
        + sum((rng.randint(-5, 5) * u[paid + b] for b in range(h0)), zero)
        for a in range(d)
    ]
    g = [
        -mix[:, d + a]
        + sum((rng.randint(-5, 5) * u[b] for b in range(paid, b0)), zero)
        for a in range(bottom_rank)
    ]
    r_bottom = [u[b0 + a] + g[a] for a in range(bottom_rank)]
    r_v = u[paid:b0] + r_bottom
    c0 = [mix[:, d + bottom_rank]]
    assert abs(Matrix.hstack(*e, *u[b0:], *r_v, *c0).det()) == 1

    for j in range(k + 1):
        m = cuts[j]
        p_j, q_j = u[:d0 + m], e[m:] + u[b0:]
        r_j = u[d0 + m:b0] + [
            r - sum((r[d0 + b] * u[d0 + b] for b in range(m)), zero)
            for r in r_bottom
        ]
        assert abs(Matrix.hstack(*p_j, *q_j).det()) == 1
        assert abs(Matrix.hstack(*p_j, *r_j).det()) == 1
        assert triangular[m:, m:].inv() == triangular_inv[m:, m:]

    interval_checks = 0
    for left in range(k):
        for right in range(left + 1, k + 1):
            lo, hi = cuts[left], cuts[right]
            desired = Matrix([a + 1 for a in range(hi - lo)])
            literal_parameters = triangular[lo:hi, lo:hi].inv() * desired
            lift = sum((literal_parameters[a - lo] * e[a] for a in range(lo, hi)), zero)
            assert lift[d0 + lo:d0 + hi, 0] == desired
            assert not any(lift[d0 + hi:, 0])
            interval_checks += 1

    def pair(x, y):
        return Matrix.vstack(x, y)

    def coordinates(vector):
        x, y = vector[:n, 0], vector[n:, 0]
        correction = sum((x[b0 + a] * g[a] for a in range(bottom_rank)), zero)
        x, y = mix_inv * (x - correction), mix_inv * (y - correction)
        t = y[:d, 0] - triangular_inv * (y[d0:b0, 0] - x[d0:b0, 0])
        for a, value in enumerate(t):
            y[d0 + a] = value
        return pair(x, y)

    identity = eye(2 * n)
    frame = Matrix.hstack(*(coordinates(identity[:, a]) for a in range(2 * n)))
    assert abs(frame.det()) == 1

    def source(level, q):
        m = cuts[level]
        return Matrix.hstack(*(
            [pair(u[a], zero) for a in range(d0 + m)]
            + [pair(zero, v) for v in e[m:] + u[b0:]]
            + [pair(v, v) for v in r_v]
            + [pair(u[a], q * u[a]) for a in range(paid)]
        ))

    def expected_axes(level, q):
        m = cuts[level]
        codivisible = (
            set(range(n, n + m))
            | set(range(n + d0 + m, n + b0))
            | set(range(n + d, n + paid))
        )
        return [abs(q) if a in codivisible else 1 for a in range(2 * n)]

    instances = [
        (2,) + (7,) * (k - 1) + (2,),
        (2, 7) + (2,) * (k - 2) + (7,),
        (2, 14) + (2,) * (k - 2) + (7,),
        (2, 7) + (1,) * max(0, k - 3) + ((2, 7) if k >= 3 else (7,)),
        (28,) + (98,) * (k - 1) + (8,),
        (1, 11) + (1,) * (k - 2) + (1,),
    ] + [
        tuple(rng.choice((1, 2, 7, 9, 14, 18, 28, 49, -98, -44, 27, 64)) for _ in range(k + 1))
        for _ in range(8)
    ]
    cap_checks = 0
    for qs in instances:
        assert len(qs) == k + 1
        sources = [source(j, q) for j, q in enumerate(qs)]
        axes = [expected_axes(j, q) for j, q in enumerate(qs)]
        for actual, expected in zip(sources, axes):
            assert hnf(frame * actual) == diag(*expected)
        joint = [lcm(*x) for x in zip(*axes)]
        endpoints = [lcm(a, b) for a, b in zip(axes[0], axes[-1])]
        sum_all = [gcd(*x) for x in zip(*axes)]
        sum_ends = [gcd(a, b) for a, b in zip(axes[0], axes[-1])]
        assert hnf(frame * Matrix.hstack(*sources)) == diag(*sum_all)
        assert hnf(frame * Matrix.hstack(sources[0], sources[-1])) == diag(*sum_ends)

        q_all, q_end, g_end = lcm(*qs), lcm(qs[0], qs[-1]), gcd(qs[0], qs[-1])
        overlap_gcd = [gcd(lcm(*qs[:i]), lcm(*qs[i:])) for i in range(1, k + 1)]
        assert prod(a // b for a, b in zip(joint, endpoints)) == (
            (q_all // q_end) ** paid
            * prod((a // g_end) ** width for a, width in zip(overlap_gcd, widths))
        )

        for p, h in product((2, 3, 7, 11), range(1, 8)):
            v = [valuation(q, p) for q in qs]
            a = [max(v[:i]) for i in range(1, k + 1)]
            b = [max(v[i:]) for i in range(1, k + 1)]
            clip = lambda x: min(h, x)
            joint_cap = paid * clip(max(v)) + sum(
                width * clip(min(x, y)) for width, x, y in zip(widths, a, b)
            )
            ends_cap = paid * clip(max(v[0], v[-1])) + d * clip(min(v[0], v[-1]))
            relative = f * clip(max(v) - max(v[0], v[-1])) + sum(
                width * (clip(x - v[0]) + clip(y - v[-1]))
                for width, x, y in zip(widths, a, b)
            )
            assert sum(clip(valuation(x, p)) for x in joint) == joint_cap
            assert sum(clip(valuation(x, p)) for x in endpoints) == ends_cap
            assert sum(clip(valuation(x // y, p)) for x, y in zip(joint, endpoints)) == relative
            assert sum(clip(valuation(x, p)) for x in sum_all) == f * clip(min(v))
            assert sum(clip(valuation(x, p)) for x in sum_ends) == f * clip(min(v[0], v[-1]))
            cap_checks += 1

    return [k + 1, interval_checks, (k + 1) * len(instances),
            2 * len(instances), len(instances), cap_checks]


def main():
    rng = Random(261936)
    models = [(1, 1), (1, 2, 1), (2, 1, 1, 2), (1, 2, 1, 1, 2),
              (1, 1, 1, 1, 1, 1), (1, 1, 1, 1, 1, 1, 1, 1)]
    totals = [sum(counts) for counts in zip(*(verify(widths, rng) for widths in models))]
    print(
        f"{totals[0]} opposite-frame and tail checks; {totals[1]} principal-interval lifts; "
        f"{totals[2]} literal source HNFs; {totals[3]} literal sum HNFs; "
        f"{totals[4]} all-prime relative index identities; {totals[5]} prime-depth cases"
    )


if __name__ == "__main__":
    main()
