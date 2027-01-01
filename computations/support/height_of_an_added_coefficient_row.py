"""Finite verifications for 'The height of an added coefficient row'.

Use Python 3.11 or later, standard library only, with assertions enabled.
Lengths are unnormalized. Exterior minors compute the actual intersections
over a discrete valuation ring independently of the flag identities.
No limiting arithmetic assertion is tested by this script.
"""

from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
from math import inf

if not __debug__:
    raise RuntimeError("run without -O")

PRIMES = (2, 3, 5, 7)


def val(x, p):
    if not x:
        return inf
    num, den = abs(x.numerator), x.denominator
    e = 0
    while num % p == 0:
        num //= p
        e += 1
    while den % p == 0:
        den //= p
        e -= 1
    return e


def scale(a, v):
    return tuple(a * x for x in v)


def add(v, w):
    return tuple(x + y for x, y in zip(v, w, strict=True))


def det(cols):
    if not cols:
        return 1
    if len(cols) == 1:
        return cols[0][0]
    return sum(
        (-1)**i * col[0] * det(tuple(v[1:] for v in cols[:i] + cols[i+1:]))
        for i, col in enumerate(cols) if col[0]
    )


@lru_cache(maxsize=16384)
def minors(cols, p):
    """Minimum valuation of a full column minor."""
    if not cols:
        return 0
    return min(
        val(det(tuple(tuple(v[i] for i in rows) for v in cols)), p)
        for rows in combinations(range(len(cols[0])), len(cols))
    )


def gain(D, M, p):
    """Length of D intersected with M, relative to D in the standard lattice."""
    assert len(M) == len(M[0]) >= len(D)
    a, b = minors(D, p), minors(M, p)
    assert a < inf and b < inf
    c = min(minors(D + rest, p) for rest in combinations(M, len(M) - len(D)))
    # These augmented minors divide by det(M) to give the minors of M^-1 D.
    return c - b - a


def vol(M, p):
    return -minors(M, p)


def diag(M, N):
    zero = (0,) * len(M)
    return tuple(x + zero for x in M) + tuple(zero + y for y in N)


def block(C, cols):
    a, b, c, d = C
    return tuple(add(scale(a, v[:2]), scale(b, v[2:]))
                 + add(scale(c, v[:2]), scale(d, v[2:])) for v in cols)


def row_signs(C, M, u, p):
    """Gains for height 1 on u, and height -1 on the quotient by u."""
    axis = ((1, 0), (0, 1))
    top = block(C, ((0, 0) + u,))
    high = block(C, diag(axis, (u,)))
    return gain(top, M, p), gain(high, M, p) - vol(M, p)


def paid():
    count = 0
    for p, k, j in product(PRIMES, (0, 1, 3), (0, 1, 2)):
        u = (1, 1)
        E = ((1, 0), (0, Fraction(1, p**k)))
        # u, E[1] are a basis of E, also for k > 0.
        F = (scale(Fraction(1, p**j), u), scale(p**j, E[1]))
        D = (u,)
        base = gain(D, E, p)
        assert base == 0 and vol(E, p) == vol(F, p) == k
        M = diag(E, F)
        for a in (1, 1 + p):
            P = p**max(1, j)
            C = (a, P, P, a)
            assert val(a*a - P*P, p) == 0
            assert row_signs(C, M, u, p) == (base + j, base - k + j)
            # The same matrix is integral on the actual split test.
            assert all(gain((v,), M, p) >= -minors((v,), p) for v in block(C, M))
            # Exchange the entries at a protected place and keep the original test.
            assert row_signs((P, a, a, P), diag(E, E), u, p) == (base, base - k)
            count += 1
    return count


def mixed():
    count = 0
    for p, k, width, e in product(PRIMES, (1, 2, 4), (0, 1, 2, 3, 5), (0, 1, 3)):
        u, b = (1, 1), (1, 0)
        E = (b, (0, Fraction(1, p**k)))
        # In E the primitive columns b,u have determinant of valuation k.
        # Count their common residue elements at width 'width'.
        q = p**width
        common = sum(1 for y in range(q) if p**k * y % q == 0)
        r = val(common, p)
        assert common == p**r and r == min(k, width)
        D = (scale(Fraction(1, p**r), u), E[1])
        d = p**e
        C = (0, 1, -1, d)
        M = block(C, diag(tuple(scale(d, x) for x in E), D))
        identity = (1, 0, 0, 1)
        # Both signed positive-operand cuts see their original values.
        assert row_signs((0, 1, 1, 0), M, b, p) == (0, -k)
        # The extension here has only one mixed sign.
        assert row_signs(C, M, u, p) == (r, -k)
        assert row_signs(identity, diag(E, D), u, p) == (r, -k)
        # Check the image by its minors and the intersection by its determinant.
        assert all(gain((x + (0, 0),), M, p) >= -minors((x,), p) for x in E)
        proj = lambda j: -min(minors(tuple(v[j:j+2] for v in pair), p)
                              for pair in combinations(M, 2))
        assert proj(0) == k + r and vol(M, p) - proj(2) == k
        # Both signs may instead be mixed at the prescribed depth.
        if e > 0:
            symmetric = (d, 1, 1, d)
            two = block(symmetric, diag(tuple(scale(d, x) for x in E), D))
            assert row_signs(symmetric, two, u, p) == (r, -k)
            assert row_signs((0, 1, 1, 0), two, b, p) == (0, -k)
        count += 1
    return count


def first_layer():
    count = 0
    sharp = 0
    for p in PRIMES:
        f = Fraction(p)
        changes = [((1, 0), (0, 1)), ((1, 1), (0, 1)),
                   ((1, 1), (1, p)), ((p, 1), (1, 0))]
        for (u, v), a, b in product(changes, range(-2, 3), range(-2, 3)):
            M = (scale(f**(-a), u), scale(f**(-b), v))
            V = vol(M, p)
            A, B = (-min(val(x[i], p) for x in M) for i in (0, 1))
            AA, BB = V - B, V - A
            assert V == a + b
            assert A*A + BB*BB <= a*a + b*b and AA*AA + B*B <= a*a + b*b
            assert (min(A, 0)**2 + min(BB, 0)**2
                    + max(B, 0)**2 + max(AA, 0)**2 <= a*a + b*b)
            for x, y in product((1, -1, p, p*p, p**4), repeat=2):
                if min(val(x, p), val(y, p)):
                    continue
                g = gain(((x, y),), M, p)
                for excess, defect, cost in (
                    (g - A, x % p == 0, max(0, -A) + max(0, B)),
                    (g - B, y % p == 0, max(0, AA) + max(0, -BB)),
                ):
                    assert excess <= defect * cost
                    assert max(excess, 0)**2 <= 2 * defect * (a*a + b*b)
                    sharp += int(excess > 0 and excess**2 == 2 * (a*a + b*b))
                    count += 1
        for h in range(1, 9):
            M = ((f**h, 0), (0, f**(-h)))
            for depth in (1, 2*h):
                assert gain(((p**depth, 1),), M, p) + h == depth
    assert sharp > 0
    return count, sharp


@lru_cache(maxsize=None)
def rank(space):
    n = len(space)
    assert n and n & (n-1) == 0
    return n.bit_length() - 1


def flags():
    # Subspaces of F_2^3, retaining first two coordinates.
    space = frozenset(range(8))
    subs = {frozenset({0})}
    for v in space:
        subs |= {U | frozenset(x ^ v for x in U) for U in subs}
    assert len(subs) == 16
    A, B = frozenset(range(4)), frozenset({0, 4})
    chains = [(U, V) for U, V in product(subs, repeat=2) if U <= V]

    def proj(U, mask):
        return frozenset(x & mask for x in U)

    def signed(z):
        U, V = z
        return proj(U, 3), U & B, V & A, proj(V, 4)

    def d(x, y):
        return rank(x) + rank(y) - 2*rank(x & y)

    def square(x, y):
        # The heights plus one take values 0,1,2.
        a = sum(rank(z[1]) + 3*rank(z[0]) for z in (x, y))
        return a - 2*sum(rank(U & V) for U in x for V in y)

    strict = 0
    for x, y in product(chains, repeat=2):
        sx, sy = signed(x), signed(y)
        after = sum(d(u, v) for u, v in zip(sx, sy, strict=True))
        before = square(x, y)
        assert before >= after
        strict += int(before > after)
        for mask, ker in [(3, B), (4, A)]:
            q = lambda z: tuple(proj(U, mask) for U in z)
            i = lambda z: tuple(U & ker for U in z)
            assert before >= square(q(x), q(y)) + square(i(x), i(y))
    assert strict
    return len(chains)**2, strict


def joint():
    """Exact integral at each pair of integer heights and both clamped ends."""
    cases = 0
    for X, Y, D in product(range(-7, 8), range(-7, 8), range(1, 6)):
        clamp = lambda x: max(-D, min(x, D))
        start, stop = max(-D, Y), min(X, D)
        area = sum(Fraction(2*a + 1 - 2*Y, 2) for a in range(start, stop))
        assert area >= Fraction(max(clamp(X) - clamp(Y), 0)**2, 2)
        assert sum(Y < j <= X for j in range(-7, 8)) == max(X - Y, 0)
        cases += 1
    return cases


if __name__ == "__main__":
    print("Both graph signs, active and protected:", paid())
    print("Mixed tests, including nonunit shears:", mixed())
    print("Projection inequalities (instances, sharp):", first_layer())
    print("Pairs of flags (total, strict contraction):", flags())
    print("Cut integral instances:", joint())
