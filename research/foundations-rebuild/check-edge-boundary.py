"""Finite checks for AP-007.32n.  Only Python's standard library is needed.

This checks the two combinatorial counts, the determinant multiplier,
the partition specialization with arbitrary lower terms, and the normal
integral used for the last constant. It does not evaluate spectral prices.
"""
from fractions import Fraction as Q
from itertools import product
from math import factorial, prod


def det(a):
    """Fraction-free elimination on a positive definite Gram matrix."""
    if not a:
        return 1
    a = [row[:] for row in a]
    prev = 1
    for j in range(len(a) - 1):
        for i in range(j + 1, len(a)):
            for k in range(j + 1, len(a)):
                num = a[i][k] * a[j][j] - a[i][j] * a[j][k]
                assert num % prev == 0
                a[i][k] = num // prev
        prev = a[j][j]
    return a[-1][-1]


def gram(a):
    return [[sum(x*y for x, y in zip(v, w)) for w in a] for v in a]


def increasing(n):
    for truth in product((False, True), repeat=2**n):
        if all(not truth[w] or truth[w | 1 << i]
               for w in range(2**n) for i in range(n)):
            yield truth


def verify_monotone():
    cases = 0
    for n in range(1, 5):
        for truth in increasing(n):
            # One means a constant (first) row. Monomials mark the other rows.
            family = [i ^ (2**n - 1) for i in range(2**n) if truth[i]]
            for j in range(n):
                exits = sum((c | 1 << j) not in family for c in family)
                assert exits == len(family) - 2*sum(c >> j & 1 for c in family)
            cases += 1
    return cases


def verify_gram():
    # Rectangular factors with ranks 1, 2, 1. Count decisions by the other
    # letters directly and again after the specialization to binary pairs.
    matrices = [[[1, 2], [0, 1]], [[1, 0, 2], [0, 1, -3], [0, 0, 1]],
                [[1, 4, 3], [0, 1, 0], [0, 0, 1]]]
    k = (1, 2, 1)
    dims = tuple(map(len, matrices))
    words = list(product(*(range(d) for d in dims)))
    gram_factors = list(map(gram, matrices))
    full = [[prod(g[i][j] for i, j, g in zip(x, y, gram_factors))
             for x in words] for y in words]
    first = [det(gram(m[:a])) for m, a in zip(matrices, k)]
    n = len(dims)
    membership = [sum((w[i] < k[i]) << i for i in range(n)) for w in words]
    cases = 0
    for truth in increasing(n):
        rows = [i for i, mask in enumerate(membership) if truth[mask]]
        price = 1
        for i, d in enumerate(dims):
            hits = sum(truth[mask | 1 << i] and not truth[mask & ~(1 << i)]
                       for mask in membership)
            assert hits % d == 0
            edges = sum(w[i] == 0 and truth[mask] and not truth[mask ^ (1 << i)]
                        for w, mask in zip(words, membership))
            assert edges == hits // d
            price *= first[i]**edges
        assert det([[full[r][s] for s in rows] for r in rows]) == price
        cases += 1
    return cases


def verify_leading():
    # All choices of lower terms, with w_i=2^i so w(C) is the binary mask.
    n = 3
    indices = range(2**n)
    tests = 0
    for c in indices:
        for lower in range(1 << c):
            terms = [j for j in indices if lower & (1 << j)] + [c]
            values = [sum(i & j == j for j in terms) % 2 for i in indices]
            for a, b in product(indices, repeat=2):
                transformed = sum(values[i] for i in indices
                                  if i & (a | b) == (a | b)) % 2
                exponent = a + b + c - (2**n - 1)
                if transformed:
                    assert exponent >= 0
                partition = (a | b | c == 2**n - 1 and
                             not (a & b or b & c or a & c))
                assert bool(transformed and exponent == 0) == partition
                tests += 1
    return tests


def verify_constant():
    # Bound pi and sqrt(2*pi) using Machin's identity and alternating series.
    def atan_partial(q, n):
        return sum((-1)**k * q**(2*k+1)/(2*k+1) for k in range(n))

    pi_lo = 16*atan_partial(Q(1, 5), 10) - 4*atan_partial(Q(1, 239), 11)
    pi_hi = 16*atan_partial(Q(1, 5), 11) - 4*atan_partial(Q(1, 239), 10)
    r_lo, r_hi = Q(25066282, 10**7), Q(25066283, 10**7)
    assert r_lo**2 < 2*pi_lo < 2*pi_hi < r_hi**2
    a = Q(5, 4)
    exp_hi = sum((-a*a/2)**j / factorial(j) for j in range(11))
    int_hi = sum((-a*a/2)**j * a / (factorial(j)*(2*j+1)) for j in range(11))
    normal_lo = (1/r_hi - 2*(exp_hi/r_lo - a*(Q(1, 2) - int_hi/r_lo)
                             + a/10))
    assert normal_lo > Q(475, 10000) > Q(15, 1000)*pi_hi
    return normal_lo/pi_hi


if __name__ == "__main__":
    print("Monotone families:", verify_monotone())
    print("Gram determinants:", verify_gram())
    print("Transformed entries:", verify_leading())
    print("Lower bound on limiting constant:", float(verify_constant()))
