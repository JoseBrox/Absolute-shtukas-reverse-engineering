"""Replay the exact strict crossed-aperture frames and ordinary caps.

Run with Python 3 and SymPy: python3 verify.py
All finite tests use integral versions of the primitive opposite-frame
splittings. They do not prove a supporting-window theorem.
"""

from fractions import Fraction as Q
from itertools import product
from math import gcd, lcm

from sympy import Matrix, diag, eye, zeros
from sympy.matrices.normalforms import hermite_normal_form as hnf


def valuation(q, p):
    q = abs(q)
    v = 0
    while q % p == 0:
        q //= p
        v += 1
    return v


def general_model(n, vs, apertures, sign):
    u = [eye(n)[:, i] for i in range(n)]
    zero = zeros(n, 1)
    lo, hi = vs[0], vs[-1]
    al, ah = apertures[0], apertures[-1]
    moving = list(range(al, ah))
    middle = n // 2

    def reflected(j):
        return n - 1 - j

    r = {j: u[j] + u[reflected(j)] for j in range(middle, n)}
    for j in moving:
        for v in range(lo, hi):
            assert v < j
            r[j] += sign * (1 + (j - v) % 3) * u[v]

    def proj_q(a):
        return diag(*([0] * a + [1] * (n - a)))

    for v in vs:
        splitting = Matrix.hstack(*u[:v], *(r[j] for j in range(v, n)))
        assert abs(splitting.det()) == 1
        proj_p = splitting * diag(*([1] * v + [0] * (n - v))) * splitting.inv()
        assert proj_q(al) * proj_p == zeros(n)
        assert (proj_p * proj_q(al))[:, al:ah].rank() == ah - al
        for a in apertures:
            tail = Matrix.hstack(*u[a:], *(r[j] for j in range(v, n)))
            pivots = list(range(a, n)) + [reflected(j) for j in range(v, n)]
            assert abs(tail.extract(pivots, range(tail.cols)).det()) == 1

    v_frame = Matrix.hstack(*u[:lo], *(r[j] for j in range(lo, n)))
    assert abs(v_frame.det()) == 1
    v_inverse = v_frame.inv()
    graphs = Matrix.hstack(*(v_inverse * u[j] for j in moving))
    spill = graphs[lo:hi, :]
    assert spill != zeros(hi - lo, len(moving))
    used = {reflected(j) for j in moving}
    complement = [j for j in range(lo) if j not in used]
    old = Matrix.hstack(graphs[:lo, :], *(eye(lo)[:, j] for j in complement))
    assert abs(old.det()) == 1
    old_inverse = old.inv()

    def pair(x, y):
        return Matrix.vstack(x, y)

    def coordinates(vector):
        x, y = vector[:n, 0], vector[n:, 0]
        b = y - x
        yv = v_inverse * (y - proj_q(ah) * b)
        paid = old_inverse * yv[:lo, 0]
        z = paid[:len(moving), 0]
        t = z - Matrix([b[j] for j in moving])
        new = yv[lo:hi, 0] - spill * z
        for i, j in enumerate(moving):
            b[j] = t[i]
        return pair(b, Matrix.vstack(paid, new, yv[hi:, 0]))

    ambient = eye(2 * n)
    frame = Matrix.hstack(*(coordinates(ambient[:, i]) for i in range(2 * n)))
    assert abs(frame.det()) == 1

    def source(a, v, q):
        return Matrix.hstack(*(
            [pair(u[i], zero) for i in range(a)] + [pair(zero, u[i]) for i in range(a, n)]
            + [pair(r[i], r[i]) for i in range(v, n)] + [pair(u[i], q * u[i]) for i in range(v)]
        ))

    source_checks, sum_checks, cap_checks = 0, 0, 0
    for q in (2, 7, 14, -28):
        matrices, axes = {}, {}
        for a, v in product(apertures, vs):
            scaled = (
                {j for j in moving if j >= a}
                | {n + i for i, j in enumerate(moving) if j < a}
                | set(range(n + len(moving), n + v))
            )
            axes[a, v] = [abs(q) if j in scaled else 1 for j in range(2 * n)]
            matrices[a, v] = source(a, v, q)
            assert hnf(frame * matrices[a, v]) == diag(*axes[a, v])
            source_checks += 1

        all_pairs = list(axes)
        selections = [
            [(al, hi), (ah, lo)],
            [(al, lo), (ah, hi)],
            all_pairs,
            all_pairs[::2],
            all_pairs[1::2],
        ]
        for pairs in selections:
            low_a, high_a = min(a for a, v in pairs), max(a for a, v in pairs)
            low_v, high_v = min(v for a, v in pairs), max(v for a, v in pairs)
            meet = [lcm(*x) for x in zip(*(axes[t] for t in pairs))]
            summed = [gcd(*x) for x in zip(*(axes[t] for t in pairs))]
            joint_source = Matrix.hstack(*(matrices[t] for t in pairs))
            assert hnf(frame * joint_source) == diag(*summed)
            sum_checks += 1
            for p, h in product((2, 3, 7), range(1, 5)):
                cv = min(h, valuation(q, p))
                assert sum(min(h, valuation(x, p)) for x in meet) == (high_v + high_a - low_a) * cv
                assert sum(min(h, valuation(x, p)) for x in summed) == (low_v - high_a + low_a) * cv
                for a, v in pairs:
                    relative = sum(min(h, valuation(x // y, p)) for x, y in zip(meet, axes[a, v]))
                    assert relative == (high_v + high_a - low_a - v) * cv
                cap_checks += 1
            if (low_a, high_a, low_v, high_v) == (al, ah, lo, hi):
                assert meet == [lcm(*x) for x in zip(*axes.values())]

        # In slot 1 choose the first z axis of the moving A-band, in slot
        # 2 the first new V coordinate. Both endpoints pay once, the
        # upper corner twice, and the lower corner never.
        z, added_v = n, n + lo
        corners = [(al, hi), (ah, lo), (ah, hi), (al, lo)]
        clocks = [axes[a, v][z] * axes[a, v][added_v] for a, v in corners]
        assert clocks == [abs(q), abs(q), q * q, 1]

    return source_checks, sum_checks, cap_checks


def independent_square():
    """Different integral chart: clear the literal terminal wR graph first."""
    n = 12
    ident = eye(n)
    zero = zeros(n, 1)
    basis = ident.copy()
    r = {
        i: ident[:, i] + ident[:, 11 - i] + (ident[:, 7] if i == 9 else zero)
        for i in range(7, 12)
    }
    for i in range(7, 11):
        basis[:, i] = r[i]
    inverse = basis.inv()
    assert abs(basis.det()) == 1
    graphs = [inverse * ident[:, i] for i in (9, 10)]
    assert list(graphs[0][:7]) == [0, 0, -1, 0, 1, 0, 0] and graphs[0][7] == -1
    assert list(graphs[1][:7]) == [0, -1, 0, 0, 0, 0, 0] and graphs[1][7] == 0

    def chart(vector):
        x, y = vector[:n, 0], vector[n:, 0]
        spill = x[11] * ident[:, 0]
        x, y = inverse * (x - spill), inverse * (y - spill)
        a0, a1 = -y[2], -y[1]
        t0, t1 = a0 - (y[9] - x[9]), a1 - (y[10] - x[10])
        return Matrix(list(x) + [
            a0, a1, t0, t1, y[7] + a0,
            y[0], y[3], y[4] - a0, y[5], y[6], y[8], y[11],
        ])

    frame = Matrix.hstack(*(chart(eye(2 * n)[:, j]) for j in range(2 * n)))
    assert frame.det() == 1

    def source(a, v, q):
        groups = [
            ([ident[:, j] for j in range(a)], (1, 0)),
            ([ident[:, j] for j in range(a, n)], (0, 1)),
            ([r[j] for j in range(v, n)], (1, 1)),
            ([ident[:, j] for j in range(v)], (1, q)),
        ]
        return Matrix.hstack(*(Matrix.vstack(x * w, y * w) for band, (x, y) in groups for w in band))

    def scaled_axes(a, v):
        return (
            set(range(17, 22)) | ({12, 13} if a == 11 else {14, 15})
            | ({16} if v == 8 else set())
        )

    source_checks, projected_checks = 0, 0
    for q, a, v in product((2, 7, 14), (9, 11), (7, 8)):
        columns = source(a, v, q)
        assert hnf(frame * columns) == diag(*(q if j in scaled_axes(a, v) else 1 for j in range(2 * n)))
        source_checks += 1
        for p, h in product((2, 3, 7), range(1, 5)):
            projected = Matrix.hstack(columns[n:, :], p**h * ident)
            assert hnf(projected).det() == gcd(q, p**h)**(a + v - n)
            projected_checks += 1

    # A literal low-A, high-V source has nonzero V-spill and clears it
    # after changing the syndrome, rather than deleting the physical leaf.
    literal = Matrix.vstack(zero, ident[:, 9])
    assert list(chart(literal)[12:17]) == [1, 0, 0, 0, 0]
    return source_checks, projected_checks


def clocks():
    dv = tuple(Q(z, 4800) for z in (7, -2, -5))
    da = (Q(0), Q(1, 240), Q(0))
    fixtures = [
        (2, (Q(2, 3), Q(1, 4), Q(5, 6)), Q(29, 86400), Q(1, 2880)),
        (7, (Q(1, 3), Q(3, 4), Q(1, 6)), Q(13, 21600), Q(1, 960)),
    ]
    for p, r, sign_mass, projected_drift in fixtures:
        pos_v = sum(w * max(x, 0) for x, w in zip(dv, r))
        neg_v = sum(w * max(-x, 0) for x, w in zip(dv, r))
        pos_a = sum(w * d for w, d in zip(r, da))
        assert pos_v == neg_v
        assert (pos_v + pos_a) / 6 == (neg_v + pos_a) / 6 == sign_mass
        assert (pos_v + pos_a) / 3 - neg_v / 3 == projected_drift
        print(f"p={p}: full signs {sign_mass} each; projected marginal drift {projected_drift}")

    # Independent one-prime, name-specific balance control.
    assert Q(1, 4) * Q(8, 480) == Q(2, 3) * Q(3, 480) == Q(1, 240)
    assert Q(1, 240) / 3 == Q(1, 720)


def main():
    models = [(12, [7, 8], [9, 10], 1),
              (16, [9, 10, 11], [12, 13, 14], -1),
              (18, [10, 11, 12], [13, 14, 16], 3)]
    totals = [sum(x) for x in zip(*(general_model(*args) for args in models))]
    print(f"common syndrome: {totals[0]} source HNFs; {totals[1]} native sum HNFs; {totals[2]} prime-depth groups")
    full, projected = independent_square()
    print(f"independent crossed square: {full} source HNFs; {projected} projected ordinary caps")
    clocks()


if __name__ == "__main__":
    main()
