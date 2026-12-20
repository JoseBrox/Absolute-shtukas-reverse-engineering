"""Exact finite-lattice checks for AP-006.5. Requires SymPy."""

from itertools import combinations
from math import gcd
from random import Random

from sympy import Matrix, Rational, diag, eye, ilcm, zeros


RNG = Random(630065)


def entries(n, k):
    return Matrix(n, k, lambda i, j: RNG.randint(-2, 2))


def covariance(n):
    a = entries(n, n)
    return eye(n) + a * a.T


def basis(n, k):
    """Primitive input basis, by integral row operations."""
    a = eye(n)
    for _ in range(3 * n):
        i, j = RNG.sample(range(n), 2)
        a[i, :] += RNG.choice([-2, -1, 1, 2]) * a[j, :]
    return a[:, :k]


def independent(cols, rows):
    return Matrix.hstack(*cols) if cols else zeros(rows, 0)


def minors(a, k):
    for rows in combinations(range(a.rows), k):
        for cols in combinations(range(a.cols), k):
            yield a.extract(rows, cols).det()


def index(a):
    """Index in the saturation from maximal nonzero minors."""
    return gcd(*(int(t) for t in minors(a, a.rank())))


def volume(a, g):
    """exp(2f) of the primitive lattice of the column span."""
    p = independent(a.columnspace(), a.rows)
    den = ilcm(1, 1, *(x.q for x in p))
    p = den * p
    return (p.T * g.inv() * p).det() / index(p) ** 2


def check_state(n, k):
    a = basis(n, k)
    g, j = covariance(n), covariance(n)
    assert index(a) == 1
    v = volume(a, g)

    # Exact projection, including the index before saturating the image.
    m = RNG.randrange(1, n)
    b = a[m:, :]
    kernel = a[:m, :] * independent(b.nullspace(), k)
    c = g[:m, m:]
    out = g[m:, m:]
    schur = g[:m, :m] - c * out.inv() * c.T
    assert v >= index(b) ** 2 * volume(kernel, schur) * volume(b, out)

    # A (possibly singular) map on the whole input at arbitrary metrics.
    u = entries(n, n)
    u[-1, :] = u[0, :] * 2
    r = u.rank()
    key = independent(u.nullspace(), n)
    # Product of the r positive eigenvalues, via characteristic polynomial.
    prod = (-1) ** r * (j.inv() * u * g * u.T).charpoly().all_coeffs()[r]
    assert volume(key, g) * volume(u, j) * index(u) ** 2 <= prod / g.det()

    # Arithmetic and harmonic means, using noncommuting covariances.
    arith = (g + j) / 2
    harm = 2 * (g.inv() + j.inv()).inv()
    assert v * volume(a, j) >= volume(a, arith) * volume(a, harm)

    # Compare greedy projected ranks with the independent minor expansion.
    s = [RNG.randrange(-4, 5) for _ in range(n)]
    chosen = []
    slope = 0
    for i in sorted(range(n), key=s.__getitem__, reverse=True):
        if a.extract(chosen + [i], range(k)).rank() > len(chosen):
            chosen.append(i)
            slope += s[i]
    terms = [(a.extract(rows, range(k)).det() ** 2, sum(s[i] for i in rows))
             for rows in combinations(range(n), k)]
    assert slope == max(weight for coeff, weight in terms if coeff)
    two = Rational(2)
    change = diag(*(two ** (-2 * z) for z in s))
    current = volume(a, change)
    assert current == sum(c * two ** (2 * z) for c, z in terms)
    assert two ** (2 * slope) <= current <= volume(a, eye(n)) * two ** (2 * slope)


def check_graph():
    # A matrix over the regular representation of the nonabelian group S3.
    from itertools import permutations

    group = list(permutations(range(3)))
    size = len(group)

    def regular(g):
        return Matrix(size, size, lambda i, j: int(
            tuple(group[i][g[k]] for k in range(3)) == group[j]))

    w, t = regular(group[1]), regular(group[2])
    assert w * t != t * w
    v = (2 * eye(size) - w).row_join(t - w)
    x = diag(3 * eye(size), 2 * eye(size))
    z = diag(5 * eye(size), 7 * eye(size))
    y = 11 * eye(size)
    graph = eye(v.cols).col_join(v)
    total = diag(x, y) + graph * z * graph.T
    small = y + v * x * z * (x + z).inv() * v.T
    assert total.det() == (x + z).det() * small.det()
    assert abs((2 * eye(size) - w).det()) == 3 ** (size // 2)

    # Exponentiated scalar change of prices with endpoint cases.
    x, z = Rational(3), Rational(5)
    alpha, price = x / (x + z), x * z / (x + z)
    for total in range(1, 9):
        for u in range(total + 1):
            for d in range(u + 1):
                assert ((x + z) ** total / x ** u / z ** (total - u + d)
                        == price ** (-d) / (1 - alpha) ** (total - u) / alpha ** (u - d))


if __name__ == "__main__":
    count = 0
    for n in range(2, 6):
        for k in range(n + 1):
            for _ in range(4):
                check_state(n, k)
                count += 1
    check_graph()
    print(f"{count} exact lattice checks, S3 graph determinant and scalar prices passed")
