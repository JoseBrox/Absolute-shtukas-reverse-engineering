"""Exact finite checks for lifting digit filtrations on finite samples.

Run with Python 3.10+ and assertions enabled. The rational filtration
operations below are from the project's nested_flags_and_arithmetic_sorting
checks, included so this file can also be run on its own. These are finite
tests of the proof steps. The arithmetic model and limit are not simulated.
"""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product
from random import Random


@cache
def span(rows):
    """Canonical reduced echelon basis of a rational row space."""
    if not rows:
        return ()
    a = [list(map(Fraction, row)) for row in rows]
    r = 0
    for j in range(len(rows[0])):
        k = next((k for k in range(r, len(a)) if a[k][j]), None)
        if k is None:
            continue
        a[r], a[k] = a[k], a[r]
        a[r] = [x / a[r][j] for x in a[r]]
        for k, row in enumerate(a):
            if k != r and row[j]:
                a[k] = [x - row[j] * y for x, y in zip(row, a[r])]
        r += 1
    return tuple(tuple(row) for row in a[:r])


def identity(m):
    return tuple(tuple(int(i == j) for j in range(m)) for i in range(m))


@cache
def kernel(a, m):
    rows = span(a)
    pivots = [next(j for j, x in enumerate(r) if x) for r in rows]
    answer = []
    for j, e in enumerate(identity(m)):
        if j in pivots:
            continue
        v = list(e)
        for i, k in enumerate(pivots):
            v[k] = -rows[i][j]
        answer.append(tuple(v))
    return span(tuple(answer))


@cache
def meet(a, b):
    if not a or not b:
        return ()
    m = len(a[0])
    c = kernel(kernel(a, m) + kernel(b, m), m)
    assert len(c) + len(span(a + b)) == len(a) + len(b)
    return c


def filtration(rows, heights):
    """Index zero stores the whole space, including height zero."""
    assert len(rows) == len(heights) == len(span(rows))
    return tuple(span(tuple(r for r, h in zip(rows, heights) if h >= s))
                 for s in range(max(heights) + 1))


def nested(a, b):
    return len(a) >= len(b) and all(meet(x, y) == y for x, y in zip(a, b))


def weight(a):
    return sum(map(len, a[1:]))


def norm2(a):
    return sum((2 * i - 1) * len(a[i]) for i in range(1, len(a)))


def pairing(a, b):
    return sum(len(meet(x, y)) for x in a[1:] for y in b[1:])


def distance2(a, b):
    return norm2(a) + norm2(b) - 2 * pairing(a, b)


@cache
def add(a, b):
    """Sum by the grid of actual intersections, with no chosen splitting."""
    steps = [() for _ in range(len(a) + len(b) - 1)]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            steps[i + j] = span(steps[i + j] + meet(x, y))
    while not steps[-1]:
        steps.pop()
    result = tuple(steps)
    assert nested(result, result[1:])
    assert weight(result) == weight(a) + weight(b)
    assert norm2(result) == norm2(a) + norm2(b) + 2 * pairing(a, b)
    return result


def trim(steps):
    rows = list(steps)
    while not rows[-1]:
        rows.pop()
    return tuple(rows)


def transform(subspace, matrix):
    return span(tuple(tuple(sum(x*y for x, y in zip(row, col))
                            for col in zip(*matrix)) for row in subspace))


def image(flag, matrix):
    return trim([identity(len(matrix[0]))] +
                [transform(step, matrix) for step in flag[1:]])


def restrict(flag, subspace):
    return trim([flag[0]] + [meet(step, subspace) for step in flag[1:]])


def direct_sum(f, g):
    return trim(span(tuple(v + (0,)*len(g[0]) for v in x)
                     + tuple((0,)*len(f[0]) + w for w in y))
                for x, y in zip(fill(f, g), fill(g, f)))


def fill(f, g):
    return f + ((),) * max(0, len(g) - len(f))


def exact_geometry():
    rng = Random(4370)
    count = deficient = absorbed = 0
    for m in (1, 2, 3):
        unit = identity(m)
        zero = tuple((0,)*m for _ in range(m))
        left = tuple(u + z for u, z in zip(unit, zero))
        right = tuple(z + u for u, z in zip(unit, zero))
        delta = tuple(u + tuple(-x for x in u) for u in unit)
        for _ in range(75):
            mat = lambda: tuple(tuple(rng.randint(-1, 1) for _ in range(m))
                                for _ in range(m))
            b = mat()
            while len(span(b)) < m:
                b = mat()
            h = tuple(rng.randint(0, 4) for _ in range(m))
            f = filtration(b, h)
            g = filtration(b, [rng.randint(0, u) for u in h])
            anchor = filtration(unit, [max(h)]*m)
            a, c, d = (image(f, M) for M in (left, right, delta))
            large = image(anchor, delta)
            assert add(a, large) == add(c, large)
            assert add(image(g, left), c) == add(image(g, delta), c)
            assert pairing(a, d) == 0
            absorbed += 1
            for M in (zero, unit, mat(), (b[0],)*m):
                ker = kernel(tuple(zip(*M)), m)
                K = restrict(f, ker)
                quotient = image(f, M)
                assert norm2(f) == norm2(quotient) + norm2(K)
                shifted = image(f, tuple(u + row for u, row in zip(unit, M)))
                k0 = image(K, left)
                assert add(a, shifted) == direct_sum(add(f, K), quotient)
                assert pairing(a, shifted) == norm2(K)
                assert distance2(shifted, k0) == norm2(quotient)
                count += 1
                deficient += bool(ker)
    repeated = image(filtration(identity(2), (3, 2)), ((1,), (1,)))
    assert norm2(repeated) == 9
    print(f"Linear observations {count}, with kernel {deficient}, exchanges {absorbed}")

def conditional_means():
    """Common component plus independent orthogonal components, then a tree."""
    checks = 0
    for radius in (Fraction(2, 7), Fraction(2), Fraction(8)):
        common = Fraction(5, 3)
        coords = [common]
        branch = None
        dist = Fraction()
        for k in range(1, 21):
            t = Fraction(1, k)
            # Update by fraction t toward one new orthogonal component.
            coords[0] = (1-t)*coords[0] + t*common
            coords[1:] = [(1-t)*x for x in coords[1:]]
            coords.append(t*radius)
            assert coords[0] == common
            assert sum(x*x for x in coords[1:]) == radius**2/k
            # In a metric tree the geodesic to the new branch goes via 0.
            assert branch != k
            next_pos = (1-t)*dist - t*radius
            if next_pos < 0:
                branch = k
            if next_pos == 0:
                branch = None
            dist = abs(next_pos)
            assert dist**2 <= radius**2/k
            checks += 1
    print(f"Conditional means {checks} in each of two metrics")


def quotient_check(q, r, alphabet, n, k):
    """Integer coefficients act on the whole group vector simultaneously."""
    # The weights need not be equal. We use unnormalised integer masses.
    words = list(product(alphabet, repeat=n))
    coeffs = list(product(range(q), repeat=n))
    total = sum(alphabet.values())**n
    mass = {}
    for w in words:
        mass[w] = 1
        for v in w:
            mass[w] *= alphabet[v]

    def linear(c, w):
        return tuple(sum(i*j for i, j in zip(c, col)) % q for col in zip(*w))

    def difference(x, y):
        return tuple(tuple((a-b) % q for a, b in zip(u, v))
                     for u, v in zip(x, y))

    @cache
    def subgroup(d):
        return frozenset(linear(c, d) for c in coeffs)

    groups = {}
    exact = Fraction()
    for x, y in product(words, repeat=2):
        d = difference(x, y)
        D = subgroup(d)
        if D not in groups:
            groups[D] = 0
        groups[D] += mass[x]*mass[y]
        hist = Counter(linear(c, d) for c in coeffs)
        assert set(hist) == D and len(set(hist.values())) == 1
        exact += Fraction(mass[x]*mass[y], len(D)**k)

    # Direct average over every k-row matrix, with no subgroup formula.
    obs = 0
    for M in product(coeffs, repeat=k):
        hist = Counter()
        for w in words:
            hist[tuple(linear(c, w) for c in M)] += mass[w]
        obs += sum(v*v for v in hist.values())
    assert Fraction(obs, len(coeffs)**k) == exact
    assert sum(groups.values()) == total**2
    for D, portion in groups.items():
        bucket = Counter()
        for w in words:
            word = tuple(min(tuple((a+b) % q for a, b in zip(v, u))
                             for u in D) for v in w)
            bucket[word] += mass[w]
        assert portion <= sum(p*p for p in bucket.values())
        assert sum(p*p for p in bucket.values()) <= total*max(bucket.values())
    print(f"Group ({q})^{r}, {len(coeffs)**k} matrices, "
          f"{len(groups)} generated subgroups, collision {exact/total**2}")

def paid_test():
    # Normalise ||y||^2 = 1. D = ||x-y||^2/2 and C are rational squares.
    checks = 0
    for i, j in product(range(1, 21), repeat=2):
        a, c = Fraction(i, 20), Fraction(j, 20)
        D, C = a*a, c*c
        optimiser = max(Fraction(), a/c-1)
        result = max(Fraction(), a-c)**2
        for s in [optimiser] + [Fraction(u, 5) for u in range(31)]:
            # Square the proposed upper bound for ||x + s y||.
            rhs = 1+s-D*s/(1+s)
            assert rhs >= 0 and rhs*rhs >= (1+s)**2-2*s*D
            value = D*s/(1+s)-s*C
            assert value <= result
            if s == optimiser:
                assert value == result
            checks += 1
    print(f"Paid right tests {checks}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run these checks")
    exact_geometry()
    conditional_means()
    quotient_check(2, 2, {(0, 0): 2, (0, 1): 3, (1, 0): 5}, 3, 2)
    quotient_check(4, 1, {(0,): 1, (1,): 2, (2,): 1}, 3, 2)
    quotient_check(4, 2, {(0, 0): 2, (1, 0): 1, (0, 1): 1, (0, 2): 5}, 2, 2)
    paid_test()
