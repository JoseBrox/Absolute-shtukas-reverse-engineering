"""Finite checks for Gaussian ranks and arithmetic minors, AP-007.34x8j16.

Python 3.10+ and the standard library. Run with assertions enabled.
Tests of ranks and determinant identities use rational or finite-field
arithmetic. Finite lists of score vectors test the pointwise statements
and the averaging identity. No random samples from a Gaussian law and
no numerical differentiation are used.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import gcd, prod
from random import Random


def minor(matrix, rows, cols):
    return [[matrix[i][j] for j in cols] for i in rows]


def det(matrix):
    """Integer determinant by expansion in the first row."""
    if not matrix:
        return 1
    return sum(
        (-1) ** j * entry * det([row[:j] + row[j + 1:] for row in matrix[1:]])
        for j, entry in enumerate(matrix[0]) if entry
    )


def rank_from_minors(matrix, p):
    """Rank over Q for p=0, and otherwise over F_p."""
    rows = len(matrix)
    cols = len(matrix[0]) if rows else 0
    for d in range(min(rows, cols), 0, -1):
        for r in combinations(range(rows), d):
            for c in combinations(range(cols), d):
                num = det(minor(matrix, r, c))
                if (num % p if p else num):
                    return d
    return 0


def pivot_sum(matrix, a, b, p):
    """Clear later rows and columns only, even after a pivot skips columns."""
    rows = sorted(range(len(b)), key=b.__getitem__, reverse=True)
    cols = sorted(range(len(a)), key=a.__getitem__, reverse=True)
    table = minor(matrix, rows, cols)
    table = [[x % p if p else Fraction(x) for x in row] for row in table]
    active = list(range(len(cols)))
    value = 0
    for i, row in enumerate(table):
        j = next((j for j in active if row[j]), None)
        if j is None:
            continue
        value += a[cols[j]] * b[rows[i]]
        inv = pow(row[j], -1, p) if p else 1 / row[j]
        for k in range(i + 1, len(table)):
            scale = table[k][j] * inv
            for l in active:
                entry = table[k][l] - scale * row[l]
                table[k][l] = entry % p if p else entry
        # The pivot column now vanishes in later rows. Clearing the pivot
        # row by this column leaves every later row unchanged.
        active.remove(j)
    return value


def intervals(weights):
    levels = sorted({0, *weights})
    for left, right in zip(levels, levels[1:]):
        yield right - left, [i for i, w in enumerate(weights) if w > left]


def rectangular_integral(matrix, a, b, p):
    return sum(
        width * height * rank_from_minors(minor(matrix, rows, cols), p)
        for width, cols in intervals(a) for height, rows in intervals(b)
    )


def bases(matrix):
    rows = range(len(matrix))
    result = {}
    for cols in combinations(range(len(matrix[0])), len(rows)):
        value = abs(det(minor(matrix, rows, cols)))
        if value:
            result[cols] = value
    return result


def order(value, p):
    assert value
    if not p:
        return 0
    d = 0
    while value % p == 0:
        value //= p
        d += 1
    return d


def score(basis, weights):
    return sum(weights[i] for i in basis)


def optimum(minors, weights, p=0):
    return max(score(c, weights) - order(v, p) for c, v in minors.items())


def image(matrix, shifts, p, depth, cols):
    """Enumerate the actual image of the input balls modulo p^depth."""
    assert -depth <= min(shifts) and max(shifts) <= 0
    modulus = p ** depth
    reached = {(0,) * len(matrix)}
    for j in cols:
        column = [row[j] * p ** (-shifts[j]) for row in matrix]
        enlarged = set()
        for k in range(p ** (depth + shifts[j])):
            enlarged.update(
                tuple((x + k * y) % modulus for x, y in zip(v, column))
                for v in reached
            )
            if len(enlarged) == modulus ** len(matrix):
                break
        reached = enlarged
    return reached


def primes_in(minors):
    result = set()
    for value in minors.values():
        d = 2
        while d * d <= value:
            if value % d == 0:
                result.add(d)
                while value % d == 0:
                    value //= d
            d += 1
        if value > 1:
            result.add(value)
    return result


def check_difference(matrix, samples, prices):
    """Exponentiate (17.2) after clearing the probability denominator."""
    minors = bases(matrix)
    gram = [
        [sum(x * y * z for x, y, z in zip(u, v, prices)) for v in matrix]
        for u in matrix
    ]
    total = det(gram)
    weights = {c: d * d * prod(prices[i] for i in c) for c, d in minors.items()}
    assert total == sum(weights.values())
    chosen = Counter()
    price_product = finite_loss = local_change = 1
    for t, scores in enumerate(samples):
        top = optimum(minors, scores)
        ties = [c for c in minors if score(c, scores) == top]
        c = ties[t % len(ties)]
        chosen[c] += 1
        price_product *= prod(prices[i] for i in c)
        for p in primes_in(minors):
            local = optimum(minors, scores, p)
            gain = local - top + order(minors[c], p)
            assert local <= top and gain >= 0
            finite_loss *= p ** (2 * (top - local))
            local_change *= p ** (2 * gain)
    lhs = Fraction(total ** len(samples), price_product * finite_loss)
    # exp(N H(q)) and exp(N D(q || p_z)), evaluated separately.
    entropy = prod(Fraction(len(samples), n) ** n for n in chosen.values())
    divergence = prod(
        Fraction(n * total, len(samples) * weights[c]) ** n
        for c, n in chosen.items()
    )
    assert entropy >= 1 and divergence >= 1
    assert lhs == entropy * divergence * local_change


def wide_plane(rng):
    # The first two columns form a basis, ensuring surjectivity over Z.
    return [[1, 0, rng.randint(-7, 7)], [0, 1, rng.randint(-7, 7)]]


def tensor(left, right):
    return [
        [x * y for x in a for y in b] for a in left for b in right
    ]


def gram(columns):
    return [[sum(x * y for x, y in zip(u, v)) for v in columns] for u in columns]


def height_squared(columns):
    """The primitive Plücker norm, squared, of independent integral columns."""
    d = len(columns)
    if not d:
        return 1
    coords = [
        det(minor(columns, range(d), subset))
        for subset in combinations(range(len(columns[0])), d)
    ]
    content = gcd(*coords)
    assert content
    return sum((coord // content) ** 2 for coord in coords)


def check_degree(rng):
    # The columns b_i of an integral unimodular matrix give a primitive input.
    k = rng.randint(2, 5)
    r = rng.randint(1, k)
    h = rng.randint(1, 4)
    b = [[int(i == j) for j in range(k)] for i in range(k)]
    for _ in range(12):
        i, j = rng.sample(range(k), 2)
        c = rng.choice([-2, -1, 1, 2])
        b[i] = [x + c * y for x, y in zip(b[i], b[j])]
    b = b[:r]
    t = [[rng.randint(-3, 3) for _ in range(k)] for _ in range(h)]
    if h > 1 and rng.randrange(3) == 0:
        t[-1] = [2 * x for x in t[0]]
    if rng.randrange(6) == 0:
        t = [[0] * k for _ in range(h)]
    scale = rng.choice([1, 2, 7])
    y = [[scale * sum(a * x for a, x in zip(row, col)) for row in t] for col in b]
    s = rank_from_minors(y, 0)
    # Calculate the squared restricted real Jacobian times the squared
    # input volume as the leading coefficient of det(B^t B + u Y^t Y).
    g, q = gram(b), gram(y)
    assert height_squared(b) == det(g)
    leading = sum(
        det([q[i] if i in subset else g[i] for i in range(r)])
        for subset in combinations(range(r), s)
    )
    divisors = [
        (u, v, det(minor(y, u, v)))
        for u in combinations(range(r), s)
        for v in combinations(range(h), s)
    ]
    index = gcd(*(d for _, _, d in divisors))
    u, v, d = next(entry for entry in divisors if entry[2])
    image_height = height_squared([y[i] for i in u])
    # Lift a rational basis of the kernel by Cramer's rule. The height
    # routine divides by the content of its full exterior vector.
    kernel = []
    for j in range(r):
        if j in u:
            continue
        vector = [d * x for x in b[j]]
        for i in u:
            replaced = tuple(j if z == i else z for z in u)
            coeff = det(minor(y, replaced, v))
            vector = [a - coeff * x for a, x in zip(vector, b[i])]
        assert all(sum(x * a for x, a in zip(row, vector)) == 0 for row in t)
        kernel.append(vector)
    assert leading == height_squared(kernel) * image_height * index ** 2


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so the checks are active.")
    rng = Random(3416)
    counts = Counter()
    example = [[1, 0, 2], [0, 1, 7]]
    for matrix, a, b in [(example, [2, 1, 3], [4, 2]),
                         (example, [2, 1, 3], [2, 4])]:
        for p in [0, 2, 7]:
            assert pivot_sum(matrix, a, b, p) == rectangular_integral(matrix, a, b, p)
            counts["rectangles"] += 1
    for _ in range(120):
        r, l = rng.randint(1, 4), rng.randint(1, 5)
        matrix = [[rng.randrange(-3, 4) for _ in range(l)] for _ in range(r)]
        # Repeated weights and zero entries occur deliberately.
        a = [Fraction(rng.randrange(1, 5), 3) for _ in range(l)]
        b = [Fraction(rng.randrange(1, 5), 2) for _ in range(r)]
        for p in [0, 2, 3, 7]:
            assert pivot_sum(matrix, a, b, p) == rectangular_integral(matrix, a, b, p)
            counts["rectangles"] += 1

    for p, depth in [(2, 4), (3, 3), (7, 2)]:
        for i in range(25):
            matrix = example if i < 2 else wide_plane(rng)
            scores = [0, 0, 1] if i == 0 else [rng.randint(-depth + 1, 0) for _ in range(3)]
            scores = [s - max(scores) for s in scores]
            minors = bases(matrix)
            opt = optimum(minors, scores, p)
            full = image(matrix, scores, p, depth, range(3))
            assert len(full) == p ** (2 * depth + opt)
            for c, d in minors.items():
                if score(c, scores) - order(d, p) == opt:
                    assert image(matrix, scores, p, depth, c) == full
                    counts["local bases"] += 1

    base = bases(example)
    assert base == {(0, 1): 1, (0, 2): 7, (1, 2): 2}
    for t in range(-10, 11):
        scores = [0, t, -t]
        assert optimum(base, scores, 2) == abs(t)
        assert optimum(base, scores, 7) == abs(t) - min(1, max(-t, 0))
    check_difference(example, [[0, 0, 2], [0, 0, 2]], [1, 1, 1])
    counts["price identities"] += 1
    for _ in range(30):
        a, b = wide_plane(rng), wide_plane(rng)
        samples = [[rng.randrange(-2, 3) for _ in range(3)] for _ in range(12)]
        check_difference(a, samples, [rng.randrange(1, 8) for _ in range(3)])
        counts["price identities"] += 1
        u, v = samples[:2]
        scores = [x + y for x in u for y in v]
        product_minors = bases(tensor(a, b))
        for p in [0, 2, 3, 5, 7]:
            expected = 2 * optimum(bases(a), u, p) + 2 * optimum(bases(b), v, p)
            assert optimum(product_minors, scores, p) == expected
            counts["tensor products"] += 1
    for _ in range(250):
        check_degree(rng)
        counts["degree identities"] += 1
    print("All checks passed.")
    for name in sorted(counts):
        print(f"{name}: {counts[name]}")


if __name__ == "__main__":
    main()
