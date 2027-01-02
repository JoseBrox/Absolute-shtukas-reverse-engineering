"""Finite checks for AP-007.34x8j39a, Python 3.10+ and the standard library.

The matrices act on forms. A filtration is given by rows with nonnegative
integer heights. The program uses actual row spaces, including after a
singular map. In characteristic zero p=0 denotes rational rank. Heights in
the last test are rescaled integers and the unit of squared norm is log 7.
No check here establishes the arithmetic realization or its height laws.
"""
from fractions import Fraction
from functools import lru_cache
from itertools import product


def eye(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


@lru_cache(maxsize=50000)
def rank(rows, p):
    pivots = {}
    for row in rows:
        a = list(row) if p else list(map(Fraction, row))
        for i in range(len(a)):
            u = a[i] % p if p else a[i]
            if not u:
                continue
            if i not in pivots:
                c = pow(u, -1, p) if p else 1 / u
                pivots[i] = [(v * c) % p if p else v * c for v in a]
                break
            a = [v - u * w for v, w in zip(a, pivots[i], strict=True)]
    return len(pivots)


def flag(rows, weights):
    return tuple((v, t) for v, t in zip(rows, weights, strict=True) if t > 0)


@lru_cache(maxsize=12000)
def steps(f):
    return tuple(tuple(v for v, t in f if t >= i)
                 for i in range(1, max((t for _, t in f), default=0) + 1))


def inner(f, g, p):
    return sum(rank(a, p) + rank(b, p) - rank(a + b, p)
               for a, b in product(steps(f), steps(g)))


def dist2(f, g, p):
    return inner(f, f, p) + inner(g, g, p) - 2 * inner(f, g, p)


def row_map(v, matrix):
    return tuple(sum(a * b for a, b in zip(v, col, strict=True))
                 for col in zip(*matrix, strict=True))


def push(f, matrix):
    return tuple((row_map(v, matrix), t) for v, t in f)


def shear(g, f, matrix):
    """The two flags before and after the change on the original rows."""
    n, m = len(matrix[0]), len(matrix)
    base = tuple((v + (0,) * m, t) for v, t in g)
    return (base + tuple(((0,) * n + v, t) for v, t in f),
            base + tuple((row_map(v, matrix) + v, t) for v, t in f))


def images():
    count = singular = 0
    for p, n, m in [(2, 1, 2), (2, 2, 2), (2, 2, 3), (2, 3, 2),
                    (2, 3, 3), (7, 2, 2)]:
        second = tuple((1,) * (i + 1) + (0,) * (n - i - 1) for i in range(n))
        third = tuple((0,) * i + (1,) * (m - i) for i in range(m))
        cases = [(flag(eye(n), range(n)), flag(third, range(m, 0, -1))),
                 (flag(second, range(n, 0, -1)), flag(eye(m), range(1, m + 1))),
                 (flag(second, [1] * n), flag(third, [3] + [0] * (m - 1))),
                 ((), flag(eye(m), range(m)))]
        for a in product(range(p), repeat=n * m):
            matrix = tuple(a[i:i+n] for i in range(0, n*m, n))
            for g, f in cases:
                # The union of weighted rows presents the join at every step.
                j = g + push(f, matrix)
                x, y = shear(g, f, matrix)
                assert dist2(x, y, p) == 2 * dist2(g, j, p)
                singular += rank(matrix, p) < min(n, m)
                count += 1
    return count, singular


def hyperplanes():
    count = 0
    for p, n in product([0, 2, 7], range(1, 8)):
        m = n + 1
        e = eye(m)
        # Compute incidences with the proposed dual basis.
        normals = (e[0],) + tuple(tuple(x - y for x, y in zip(e[0], v))
                                  for v in e[1:])
        assert rank(normals, p) == m
        hypers = []
        for i in range(m):
            rows = tuple(tuple(a + (i == j) * b for a, b in zip(e[j], e[0]))
                         for j in range(1, m))
            assert rank(rows, p) == n
            assert [k for k, v in enumerate(normals)
                    if all(sum(a*b for a, b in zip(v, row)) == 0
                           for row in rows)] == [i]
            hypers.append(rows)
        for t in range(1, 6):
            for g in range(t):
                vertices = [flag(h, [t] * n) + flag(e, [g] * m) for h in hypers]
                full = flag(e, [m * t] * m)
                # The average is calculated at scale m from the incidences.
                avg = flag(e, [sum(g if i == j else t for i in range(m))
                               for j in range(m)])
                sq = (t - g) ** 2
                assert dist2(avg, full, p) == m * sq
                assert m*m*inner(vertices[0], vertices[0], p) - inner(avg, avg, p) == n*m*sq
                for i, v in enumerate(vertices):
                    for j, w in enumerate(vertices[:i]):
                        assert dist2(v, w, p) == 2 * sq
                        count += 1
    return count


def joins():
    count = 0
    lines = ((1, 0), (0, 1), (1, 1), (1, -1))
    for p in (2, 3, 7):
        for base in product(range(3), repeat=2):
            g = flag((lines[0], lines[2]), base)
            for h in product(range(4), repeat=4):
                f = flag(lines, h)
                joint = dist2(g, g + f, p)
                separate = sum(dist2(g, g + (a,), p) for a in f)
                assert joint <= separate
                assert all(dist2(g, g + (a,), p) <= joint for a in f)
                for c in range(3):
                    # Compare the central shift with clipping all the rows.
                    raised = flag((lines[0], lines[2]), [u+c for u in base])
                    cut = flag(lines, [u-c for u in h])
                    assert dist2(raised, raised + f, p) == dist2(g, g + cut, p)
                    count += 1
    return count


def branches():
    # Keep one shared Q and one added Z. Units are log 7 divided by n^2.
    q, z, v = (1, 0), (0, 1), (1, 7)
    assert rank((q, v), 0) == 2 and rank((q, v), 7) == 1
    assert {a + 7*b for a, b in product(range(7), repeat=2)} == set(range(49))
    minima = signed = gains = 0
    for n in range(1, 10):
        old = flag((v,), (n,))
        info = flag((q,), (n,))
        full = flag((q, z), (n, n))
        assert not dist2(old, info, 7)
        assert not dist2(old + info, full, 0)
        assert dist2(((q, 2*n),), full, 7) == 2*n*n
        # The W contribution cancels in the distance and the opposition defect.
        trials = []
        for line in (q, z, v, (1, -7), (7, 1), (1, 1)):
            for top in range(n, 2*n + 1):
                for low in range(top + 1):
                    h = flag((line, q, z), (top, low, low))
                    if dist2(h, h + info, 0):
                        continue
                    extra = inner(h, h, 0) - n*n
                    change = dist2(h, old, 7)
                    d = dist2(h, old, 0)
                    defect = dist2(h, full, 0) + 2 * inner(h, info, 0) - n*n
                    assert d >= n*n + dist2(h, full, 0)
                    assert defect >= n*n + dist2(h, full, 0)
                    trials.append((extra, change, d, defect, n*n-inner(h, flag((z,), (n,)), 0)))
        for cost, eps in product(range(n + 1), repeat=2):
            t = min(cost, eps)
            expected = n*n + (n-t)**2
            feasible = [(d, e) for x, a, d, e, _ in trials if x <= cost**2 and a <= eps**2]
            assert min(d for d, e in feasible) == min(e for d, e in feasible) == expected
            assert (expected, expected) in feasible
            candidate = flag((q, z), (n, t))
            assert dist2(old, candidate, 0) == expected
            assert dist2(old, candidate, 7) == t*t
            minima += 1
            # Only the necessary bound from the unused Z is imposed here.
            # The paid negative below verifies attainability at that bound.
            for alpha in range(n + 1):
                u = min(t, n-alpha)
                larger = [(d, e) for x, a, d, e, room in trials
                          if x <= cost**2 and a <= eps**2 and room >= alpha*n]
                goal = n*n + (n-u)**2
                assert min(d for d, e in larger) == min(e for d, e in larger) == goal
                assert (goal, goal) in larger
                gains += 1
        for r, k, height in product(range(1, 8), range(n + 1), [1, 2, 7]):
            # Apply the two sandwich bounds, in the given operand order.
            # The replacement of the right letter by V at s<=height is an input.
            for s in range(height + 1):
                right = flag((q,), (s,))
                moved = flag((v,), (s,))
                free = flag((z,), (n-k,))
                paid = flag((v,), (n-k,))
                pos = (2*r-1)*n*s + inner(info, right, 7)
                old_neg = -(2*r-1)*n*s
                assert pos + old_neg == n*s
                for b in (paid, free):
                    upper = inner(b, right, 7) - 2*r*n*s
                    direct = inner(b, right, 0) - 2*r*n*s
                    shifted = inner(b, moved, 0) - 2*r*n*s
                    assert max(direct, shifted) == upper
                    assert pos + upper == ((n-k)*s if b == paid else 0)
                    signed += 1
    # Corollary 19. The fresh row must remain distinct over Q.
    q3, z3, e3 = eye(3)
    lifted = (1, 0, 7)
    assert rank((q3, z3, lifted), 0) == 3
    assert rank((q3, lifted), 7) == 1
    assert rank((q3, z3, lifted), 7) == 2
    return minima, signed, gains


if __name__ == "__main__":
    print("image tests, including rank-deficient cases:", images())
    print("pairs of hyperplanes:", hyperplanes())
    print("joins and clipping:", joins())
    print("shared-letter bounds, signed calculations, gain constraints:", branches())
