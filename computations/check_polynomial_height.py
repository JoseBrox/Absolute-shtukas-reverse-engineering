"""Exact checks for polynomial heights and tensor multiplicities. Requires SymPy."""

from itertools import combinations, combinations_with_replacement
from random import Random

from sympy import Matrix, Poly, Symbol, cancel, eye, gcd_list, kronecker_product, lcm, zeros


z = Symbol("z")
random = Random(630068)


def basis(vectors, n):
    return Matrix.hstack(*vectors) if vectors else zeros(n, 0)


def ker(a):
    return basis(a.nullspace(), a.cols)


def polys(a):
    return a.applyfunc(lambda q: cancel(q).expand())


def cleared(a):
    """Polynomial equations equivalent over Q(z)."""
    rows = []
    for row in a.tolist():
        den = lcm([cancel(x).as_numer_denom()[1] for x in row])
        rows.append([cancel(x * den).expand() for x in row])
    return Matrix(rows) if rows else zeros(0, a.cols)


def hull(b):
    return cleared(ker(b.T).T)


def plucker_degree(b):
    """Degree from maximal minors, dividing by their polynomial gcd."""
    if not b.cols:
        return 0
    q = cleared(b.T).T
    minors = [q.extract(rows, range(q.cols)).det().expand()
              for rows in combinations(range(q.rows), q.cols)]
    present = [v for v in minors if v]
    return (max(Poly(v, z).degree() for v in present)
            - Poly(gcd_list(present), z).degree())


def block_rows(a):
    p = max([0] + [Poly(v, z).degree() for v in a if v])
    return [a.applyfunc(lambda x: x.coeff(z, i)) for i in range(p + 1)]


def polynomial_kernel(coeffs, length):
    n, m = coeffs[0].shape
    g = zeros(n * (length + len(coeffs) - 1), m * length)
    for i, block in enumerate(coeffs):
        for j in range(length):
            g[(i + j) * n:(i + j + 1) * n, j * m:(j + 1) * m] = block
    return ker(g)


def check(a, length):
    coeffs = block_rows(a)
    k = [0]
    target = ker(a)
    height = plucker_degree(target)
    dims = [0]
    for n in range(1, length + 1):
        strings = polynomial_kernel(coeffs, n)
        k.append(strings.cols)
        ev = Matrix.hstack(*(z ** i * eye(a.cols) for i in range(n)))
        image = basis((ev * strings).columnspace(), a.cols)
        assert image.cols == k[n] - k[n - 1] >= dims[-1]
        assert polys(a * image).is_zero_matrix
        assert plucker_degree(image) == n * image.cols - k[n]
        dims.append(image.cols)
    assert dims[-1] == target.cols
    assert height == length * target.cols - k[-1]
    d = [dims[i] - dims[i - 1] for i in range(1, length + 1)]
    assert sum(i * count for i, count in enumerate(d)) == height
    return d


def chain(n):
    return Matrix(n - 1, n, lambda i, j: -z if j == i else int(j == i + 1))


def random_equation(n, degree):
    return Matrix(1, n, lambda i, j: sum(random.randrange(-2, 3) * z ** t
                                         for t in range(degree + 1)))


def check_tensors():
    tests = [chain(2), chain(3), Matrix([[1, z, z ** 3]]),
             Matrix([[1, z, z ** 2, 0]])]
    for _ in range(5):
        tests.append(random_equation(3, 2))

    # A nonminimal equation, and a projected subspace computed by annihilators.
    nonminimal = (z ** 2 + 1) * tests[2]
    extra = [nonminimal.applyfunc(lambda x: x.expand()),
             hull(ker(Matrix([[1, 0, z, z ** 2], [0, 1, z ** 2, 1]]))[:3, :]),
             Matrix([[z, 1, 0, 0], [0, 0, z ** 2, 1]]),
             zeros(0, 3), eye(2)]
    for a in extra:
        check(a, 6)

    ds = [check(a, 5) for a in tests]
    for i, a in enumerate(tests):
        j = i % 4
        b = tests[j]
        joint = kronecker_product(a, eye(b.cols)).col_join(
            kronecker_product(eye(a.cols), b))
        coeffs = block_rows(joint)
        for n in range(1, 7):
            pred = sum(x * y * max(0, n - k - l) for k, x in enumerate(ds[i])
                       for l, y in enumerate(ds[j]))
            assert polynomial_kernel(coeffs, n).cols == pred
    print(len(extra) + len(tests), "polynomial systems and",
          6 * len(tests), "tensor coefficient spaces passed")


def check_grids():
    # Two full flags with nonconstant proper steps. Both full matrices
    # are unimodular over Z[z]. An ideal uses their actual tensor columns.
    first = Matrix([[1, 0, 0], [z, 1, 0], [z ** 2 + 1, z, 1]])
    second = Matrix([[1, 0, 0], [1 + z ** 2, 1, 0], [z, z, 1]])
    product_basis = kronecker_product(first, second)
    h = [plucker_degree(first[:, :i]) for i in range(4)]
    g = [plucker_degree(second[:, :i]) for i in range(4)]
    count = 0
    for widths in combinations_with_replacement(range(4), 3):
        cells = [(i, j) for i in range(3) for j in range(widths[2 - i])]
        space = product_basis.extract(range(9), [3 * i + j for i, j in cells])
        expected = sum(h[i + 1] - h[i] + g[j + 1] - g[j] for i, j in cells)
        assert plucker_degree(space) == expected
        count += 1
    print(count, "product grid heights passed")


if __name__ == "__main__":
    check_tensors()
    check_grids()
