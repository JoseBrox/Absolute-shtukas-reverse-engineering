"""Exact controls for the projection test. Run with CPython 3.12 and assertions.

Proposed by @artuskg (AI-assisted research)
No third-party packages. The proofs for arbitrary dimensions are in the note.
"""

from fractions import Fraction as Q
from itertools import combinations
from math import ceil, factorial, gcd

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def transpose(a):
    return [list(row) for row in zip(*a, strict=True)]


def product(a, b):
    return [[sum(x*y for x, y in zip(row, col, strict=True))
             for col in transpose(b)] for row in a]


def gram(a, metric, b):
    return product(transpose(a), product(metric, b))


def join(a, b):
    return [u+v for u, v in zip(a, b, strict=True)]


def determinant(a):
    """Laplace expansion suffices for square matrices of size at most four."""
    if not a:
        return 1
    return sum((-1)**i * x * determinant([row[:i]+row[i+1:] for row in a[1:]])
               for i, x in enumerate(a[0]) if x)


def inverse2(a):
    (x, y), (z, w) = a
    d = determinant(a)
    assert d
    return [[Q(w, d), Q(-y, d)], [Q(-z, d), Q(x, d)]]


def add(a, b, sign=1):
    return [[x+sign*y for x, y in zip(u, v, strict=True)]
            for u, v in zip(a, b, strict=True)]


def check_projection():
    g = [[255, 240], [240, 255]]
    identity = [[1, 0], [0, 1]]
    j = add(g, identity)
    k = add(g, product(g, product(inverse2(j), g)), -1)
    assert inverse2(k) == add(inverse2(g), identity)
    assert determinant(g) == 7425 and determinant(j) == 31*256
    assert inverse2(j)[0][0] == inverse2(j)[1][1] == Q(1, 31)
    shear = [[1, 0, 0, 0], [0, 1, 0, 0], [1, 0, 1, 0], [0, 1, 0, 1]]
    assert determinant(shear) == 1
    zero = [[0, 0], [0, 0]]
    assert gram(transpose(shear), join(g, zero)+join(zero, identity),
                transpose(shear)) == join(g, g)+join(g, j)

    def paired(cov):
        # Direct 4 by 4 row and plane metric, with the common sqrt(3) removed.
        q = [[2, -1], [-1, 2]]
        r = inverse2(cov)
        tensor = [[r[i//2][l//2]*q[i % 2][l % 2] for l in range(4)]
                  for i in range(4)]
        axes = [[1, 0], [0, 0], [0, 0], [0, 1]]
        return determinant(gram(axes, tensor, axes))

    z = paired(k)/paired(g)
    assert z == Q(5824, 5)
    y = z/31**2
    assert y == Q(5824, 4805)
    assert y**15 > 16*Q(10, 9)
    assert y**57 < 256**2 < y**58
    assert y**4 > 2
    # Control with a diagonal form and thus zero squared cosine.
    assert Q(7680, 255)**2 < 31**2
    print(f"Projection ratio {y}. First failing equal grid for G,L is 58.")


def check_grid():
    # log(2) = 2 atanh(1/3). Bound the remaining terms geometrically.
    x = Q(1, 3)
    lower = 2*sum(x**(2*j+1)/(2*j+1) for j in range(8))
    h0, h1 = Q(693147, 10**6), Q(693148, 10**6)
    assert h0 < lower < lower+2*x**17/(17*(1-x*x)) < h1

    def atan_lower(t):
        return sum((-1)**j*t**(2*j+1)/(2*j+1) for j in range(12))

    lower = 4*(atan_lower(Q(1, 2))+atan_lower(Q(1, 3)))
    upper = lower+4*(Q(1, 2)**25+Q(1, 3)**25)/25
    pi0, pi1 = Q(314159, 10**5), Q(314160, 10**5)
    assert pi0 < lower < upper < pi1
    c0, c1 = Q(47917, 10**5), Q(47918, 10**5)
    assert 2*pi1*h1*c0**2 < 1 < 2*pi0*h0*c1**2

    def integral(z, h, c, m):
        # Integral of the order-m polynomial for c exp(-x^2/(2h)) on [0,z].
        return c*sum(z*(-z*z/(2*h))**j/(factorial(j)*(2*j+1))
                     for j in range(m+1))

    def collision_bound(grid):
        assert grid[0] == 0 and all(a < b for a, b in zip(grid, grid[1:]))
        xs = [Q(i, 256) for i in grid]
        # Integrate the same upper polynomial between both endpoints.
        top = [integral(z, h1, c1, 16) for z in xs]
        masses = [v-u for u, v in zip(top, top[1:])]
        masses.append(Q(1, 2)-integral(xs[-1], h0, c0, 15))
        assert min(masses) > 0
        return 2*sum(ceil(10**6*p)**2 for p in masses)

    grid64 = [0, 8, 17, 25, 34, 42, 51, 59, 68, 77, 86, 95, 104, 114, 123, 133,
              144, 154, 165, 177, 189, 202, 215, 230, 245, 262, 281, 302, 327, 357, 397, 459]
    grid58 = [0, 9, 18, 28, 37, 46, 56, 65, 75, 85, 95, 105, 116, 127, 138,
              150, 162, 174, 187, 201, 216, 232, 250, 269, 291, 316, 347, 388, 451]
    assert len(grid64) == 32 and len(grid58) == 29
    p, q = collision_bound(grid64), collision_bound(grid58)
    assert p == 15651963740 and 60*p < 10**12
    assert q == 17258978486 and 1100*q < 19*10**12
    assert Q(5824, 4805)**275 > 2**76
    print(f"64 rational intervals. Collision at most {p}/10^12 < 1/60.")
    print(f"58 rational intervals. Collision at most {q}/10^12 < 19/1100.")


def check_exact_endpoint():
    h = [[1, -2, -1, 1], [-2, 5, 2, -2], [-1, 2, 4, -2], [1, -2, -2, 2]]
    assert [determinant([row[:n] for row in h[:n]])
            for n in range(1, 5)] == [1, 1, 3, 2]
    eye = [[1, 0], [0, 1]]
    zero = [[0, 0], [0, 0]]
    planes = [eye+zero, zero+eye, eye+eye]

    def kernel_column(m):
        a, b = next(row for row in m if any(row))
        d = gcd(a, b)
        v = [[-b//d], [a//d]]
        assert gcd(v[0][0], v[1][0]) == 1
        assert product(m, v) == [[0], [0]]
        return v

    for u, v in combinations(planes, 2):
        assert abs(determinant(join(u, v))) == 1
        cross = gram(u, h, v)
        assert determinant(cross) == 0 and any(any(row) for row in cross)
        left = product(u, kernel_column(transpose(cross)))
        right = product(v, kernel_column(cross))
        # The first copy keeps all of u. The second keeps all of v.
        assert gram(u, h, right) == [[0], [0]]
        assert gram(left, h, v) == [[0, 0]]
        assert len(u[0])+len(left[0]) == len(right[0])+len(v[0]) == 3
    print("Exact endpoint 1/4. All three pairs unimodular and retained parts orthogonal.")


def check_limit_controls():
    directions = [[[1], [0]], [[0], [1]], [[1], [1]]]
    pairs = list(combinations(range(3), 2))
    for t in (2, 3, 8, 100):
        for mask in range(8):
            residuals = {pair: [] for pair in pairs}
            for index, assigned in enumerate(pairs):
                i, j = assigned if mask & (1 << index) else assigned[::-1]
                k = 3-i-j
                basis = join(directions[i], directions[k])
                assert abs(determinant(basis)) == 1
                m = inverse2(basis)
                metric = gram(m, [[t, 0], [0, Q(1, t)]], m)
                assert determinant(metric) == 1
                for a, b in pairs:
                    u, v = directions[a], directions[b]
                    assert abs(determinant(join(u, v))) == 1
                    cosine2 = (gram(u, metric, v)[0][0]**2 /
                               (gram(u, metric, u)[0][0]*gram(v, metric, v)[0][0]))
                    if (a, b) == assigned:
                        # On the two assigned copies one retained line is absent.
                        assert 1-cosine2 == Q(1, 1+t*t)
                    else:
                        expect = 0 if i in (a, b) else Q(1, 1+t*t)
                        assert cosine2 == expect
                        residuals[a, b].extend([cosine2, cosine2])
            for values in residuals.values():
                assert len(values) == 4 and max(values) <= Q(1, 1+t*t)
            assert sum(map(sum, residuals.values())) == Q(6, 1+t*t)
    print("Limit endpoint 1/6. All 8 orientations checked at t = 2, 3, 8, 100.")


if __name__ == "__main__":
    check_projection()
    check_grid()
    check_exact_endpoint()
    check_limit_controls()
