#!/usr/bin/env python3
"""Finite checks for Witt translations and a measured quotient on the original rows.

Run with Python 3.11 or later, without -O. No third-party packages.
The finite polynomial modules test the algebra. They are not finite
realizations of the Gaussian rank module or of the arithmetic height.
"""

from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import comb
from random import Random


def add_entry(table, key, value, p):
    value = (table.get(key, 0) + value) % p
    if value:
        table[key] = value
    else:
        table.pop(key, None)


def carry(p, a, b):
    # Divide before reducing modulo p.
    return (a**p + b**p - (a+b)**p) // p % p


def plus(p, x, y):
    a, b = x
    c, d = y
    return (a+c) % p, (b+d+carry(p, a, c)) % p


def minus(p, x):
    a, b = x
    return -a % p, (-b-carry(p, a, -a % p)) % p


def poly_mul(left, right, p):
    out = {}
    for a, va in left.items():
        for b, vb in right.items():
            add_entry(out, tuple(i+j for i, j in zip(a, b)), va*vb, p)
    return out


def mat_mul(left, right, p):
    rows = defaultdict(list)
    for (i, j), u in right.items():
        rows[i].append((j, u))
    out = {}
    for (i, k), v in left.items():
        for j, u in rows[k]:
            add_entry(out, (i, j), v*u, p)
    return out


def plus_matrix(out, matrix, p, scale=1):
    for ij, value in matrix.items():
        add_entry(out, ij, scale*value, p)


def poly_mat_mul(left, right, p):
    out = defaultdict(dict)
    for (a, b), m in left.items():
        for (c, d), n in right.items():
            plus_matrix(out[a+c, b+d], mat_mul(m, n, p), p)
    return {i: m for i, m in out.items() if m}


def constant(m):
    return {(0, 0): m}


def translate_coefficients(p, bound):
    """Dual of the weighted polynomial space in u=X0^p, v=X1^p.

    The basis has degree i+p*j. Keep the two translation coordinates
    as formal indeterminates. In particular do not replace A^p by A.
    Each key of poly below gives exponents of u,v,A=xi0^p,B=xi1^p.
    """
    basis = [(i, j) for j in range(bound//p+1) for i in range(bound+1-p*j)]
    level = {ij: ij[0]+p*ij[1] for ij in basis}
    unit = {(0, 0, 0, 0): 1}
    low = {(1, 0, 0, 0): 1, (0, 0, 1, 0): 1}
    high = {(0, 1, 0, 0): 1, (0, 0, 0, 1): 1}
    for l in range(1, p):
        high[l, 0, p-l, 0] = (-comb(p, l)//p) % p
    coeff = defaultdict(dict)
    w = unit
    for j in range(bound//p+1):
        poly = w
        for i in range(bound+1-p*j):
            for (r, s, a, b), val in poly.items():
                assert level[i, j] == level[r, s]+a+p*b
                coeff[a, p*b][(i, j), (r, s)] = val
            poly = poly_mul(poly, low, p)
        w = poly_mul(w, high, p)
    return level, dict(coeff)


def at(p, m, x):
    result = {}
    for (a, b), matrix in m.items():
        plus_matrix(result, matrix, p, pow(x[0], a, p)*pow(x[1], b, p))
    return result


def witt_shift(p, m, x):
    """Polynomial expansion m(x+eps) in A=eps0^p and eps1."""
    low = {(0, 0): x[0], (1, 0): 1}
    high = {(0, 0): x[1], (0, p): 1}
    for l in range(1, p):
        high[p-l, 0] = -comb(p, l)//p * x[0]**l % p
    out = defaultdict(dict)
    for (a, b), matrix in m.items():
        assert b % p == 0
        poly = {(0, 0): 1}
        for _ in range(a):
            poly = poly_mul(poly, low, p)
        for _ in range(b//p):
            poly = poly_mul(poly, high, p)
        for key, c in poly.items():
            plus_matrix(out[key], matrix, p, c)
    return {i: matrix for i, matrix in out.items() if matrix}


def transition_test(p, bound):
    degree, trans = translate_coefficients(p, bound)
    eye = {(key, key): 1 for key in degree}
    zero, one, start = (0, 0), (1, 0), (1, 1)
    assert plus(p, one, (0, 1)) == start
    assert at(p, trans, zero) == eye
    assert plus(p, one, minus(p, one)) == zero
    if p == 2:
        assert minus(p, one) == start
        assert plus(p, one, one) == (0, 1)

    def projections(z):
        f = at(p, trans, z)
        g = at(p, trans, minus(p, z))
        assert mat_mul(f, g, p) == eye
        return [mat_mul({key: u for key, u in f.items() if degree[key[1]] == l},
                        g, p) for l in range(bound+1)]

    def transition(target, source, variable):
        matrices = defaultdict(dict)
        for k, new in enumerate(target):
            for j, old in enumerate(source):
                block = mat_mul(new, old, p)
                if block:
                    assert k >= j
                    ij = (k-j, 0) if variable == 0 else (0, k-j)
                    plus_matrix(matrices[ij], block, p)
        return {key: m for key, m in matrices.items() if m}

    p0, p1, p2 = (projections(x) for x in (zero, one, start))
    mul = lambda x, y: poly_mat_mul(x, y, p)
    forward = mul(transition(p0, p1, 0), transition(p1, p2, 1))
    inverse = mul(transition(p2, p1, 1), transition(p1, p0, 0))
    assert mul(forward, inverse) == mul(inverse, forward) == constant(eye)
    assert forward == mul(trans, constant(at(p, trans, minus(p, start))))
    neg = mul(constant(at(p, trans, minus(p, start))), inverse)
    assert mul(trans, neg) == constant(eye)
    assert at(p, forward, start) == eye
    assert at(p, inverse, zero) != eye

    def c(m, x):
        return constant(at(p, m, x))

    # Check formal increments in both arguments, including singular centres.
    centres = [zero, one, (0, 1), start, (p-1, 1)]
    for x, y in product(centres, repeat=2):
        xy = c(trans, plus(p, x, minus(p, y)))
        a, b = witt_shift(p, forward, x), witt_shift(p, inverse, y)
        assert mul(a, b) == xy
        assert mul(a, c(inverse, y)) == mul(xy, trans)
        assert mul(c(forward, x), b) == mul(xy, neg)
        for operator in (a, b):
            for (i, j), matrix in operator.items():
                assert all(degree[r] >= degree[s]+i+j for r, s in matrix)
    return len(degree), len(forward), len(centres)**2


def hasse_rectangle(p, h, d):
    """Eliminate the pivots and then test every translated monomial."""
    if any(comb(j, d) % p == 0 for j in range(d, h+1)):
        raise ValueError("singular diagonal derivative")
    moment = {}
    for e in range(h, -1, -1):
        for c in range(h-d+1):
            if e+d > h:
                moment[c, e] = int(c == 0)
                continue
            rest = sum(comb(c, i) * comb(e+d, d-i) * moment[c-i, e+i]
                       for i in range(1, min(c, d)+1))
            moment[c, e] = -rest * pow(comb(e+d, d), -1, p) % p
    for (c, e), value in moment.items():
        if value:
            assert h-d < c+e <= h
        sums = [0]*(c+e+1)
        for i in range(c+1):
            for j in range(e+1):
                sums[i+j] += comb(c, i)*comb(e, j)*moment[c-i, e-j]
        for j, a in enumerate(sums):
            if a % p:
                assert j < d and abs(c+e-h) < d
    return len(moment)


def full_size_projection():
    """Evaluate the two pure high components without allocating the full space.

    Use a=2, Q=p^2. The following integer identities apply at every prime
    p above the margin, so we never need a primality oracle. The low
    component has top exponent p*k and contributes only its sign. For the
    high one write k=KQ. Frobenius reduces the rectangular calculation on
    Q-th powers to h=K, d=D, with K<p. Fixing total degree K-j, compute
    A_i=binom(K-j,i)*L(s^i t^(K-j-i)). These integers are independent of K.

    At the translated source 0 the polynomial pair, with signs removed,
    is (1+s)^m (1+t)^K. Scale its component of degree K-j by the unit
    binom(m+j,m)/binom(K,j). At the translated source p the second
    argument is t^K, so the top strip gives 1. This is a calculation on
    actual coefficients of a polynomial model, not an estimate of rank.
    """
    rho, base, a = 2**115, 24, 2
    lower_bound = rho**21 * base
    k = (rho*base // 2**30)+1  # k in units of Q
    m = 20*base
    assert a >= 2 and rho >= 2**113*4 and base >= 24
    assert m < k-1-20*base < k < lower_bound
    checked = 0
    for d in (2*base, 3*base):
        assert m+2*d < k
        for j in range(d):
            values = [1]
            for i in range(1, m+1):
                v = 0 if i+j < d else -sum(
                    comb(d, u)*values[i-u] for u in range(1, min(i, d)+1))
                values.append(v)
            assert sum(comb(m+j, m-i)*v for i, v in enumerate(values)) == 0
            assert values[0] == 1
            checked += 1
    return checked


def compressed_moment_test():
    """Cross-check the reduced recursion against ordinary small rectangles."""
    count = 0
    for p, k, d in ((7, 6, 2), (11, 9, 3), (17, 15, 5)):
        moments = {}
        for e in range(k, -1, -1):
            for i in range(k-d+1):
                if e+d > k:
                    v = int(i == 0)
                else:
                    v = -sum(comb(i, j)*comb(e+d, d-j)*moments[i-j, e+j]
                             for j in range(1, min(i, d)+1))
                    v *= pow(comb(e+d, d), -1, p)
                moments[i, e] = v % p
        for h in range(d):
            for i in range(k-d+1):
                v = sum(comb(d, j)*comb(k-h, i-j)*moments[i-j, k-h-i+j]
                        for j in range(min(i, d)+1))
                assert (v - (comb(d, i) if h+i < d else 0)) % p == 0
                count += 1
    return count


def prefix_test(p, d):
    """Enumerate actual character intersections over Z/(p^d)."""
    modulus = p**d
    cases = 0

    def graph(slope):
        return {(x, x*slope % modulus) for x in range(modulus)}

    def digits_in_first(x):
        return next(j for j in range(d+1) if x*p**j % modulus == 0)

    def digits(v):
        return tuple(digits_in_first(x) for x in v)

    for e in range(d):
        line = graph(p**e)
        for a, b in product(range(d+1), repeat=2):
            counted = sum(1 for pair in line
                          if all(i <= j for i, j in zip(digits(pair), (a, b))))
            assert counted == p**min(a, b+e)
            cases += 1
        if e == 0 or p == 2:
            continue
        second = graph(2*p**e)
        assert len(line & second) == p**e
        # The two depths in the proposed closest diagonal presentation.
        mid = ((e, 0), (d, d-e))
        for test in (line, second):
            product_twice = 0
            for a, b in mid:
                length = min(d, a, b+e)
                assert p**length == sum(1 for pair in test
                                        if digits(pair)[0] <= a and digits(pair)[1] <= b)
                product_twice += length
            assert product_twice == e+d
            assert Fraction(d) - Fraction(product_twice, 2) == Fraction(d-e, 2)
        # Exclude an accidental interpretation over a fixed small prime.
        assert len(line & line) != len(line & second)
    return cases


def cut_polynomial_test():
    # Substitute a scaled-down positive d and m in the integral identity.
    # Check all derivatives before reducing. No factorial inversions.
    for d, m in ((3, 10), (20, 62), (40, 82)):
        weights = [0]*(m+d)
        for j in range(d):
            for i in range(j+1):
                weights[m+i] += (-1)**i * comb(m+j-1, j)*comb(j, i)
        assert not any(weights[:m]) and weights[m] != 0
        for r in range(d):
            assert sum(v*comb(i, r) for i, v in enumerate(weights)) == int(r == 0)
    for p in (2, 3, 5, 7):
        assert plus(p, (0, 0), (0, 1)) == (0, 1)
        for i in range(p):
            x = (0, i)
            assert all((plus(p, x, (a, b)) == (a, (i+b) % p))
                       for a, b in product(range(p), repeat=2))
    return 3


def finite_maps(seed=1537):
    """Test the directional bound and the clamped endpoint estimate.

    Reversible coordinate changes are simple noise tests. Here use a
    monotone mean-preserving averaging contraction so that the two maps
    can have nonzero errors. All calculations are exact.
    """
    rng = Random(seed)
    n = 5

    def average(x):
        return tuple((a+b)/2 for a, b in zip(x, x[1:]+x[:1]))

    def rel(x, y):
        return sum((max(a-b, 0) for a, b in zip(x, y)), Fraction(0))/n

    def defect(u):
        a, b, _ = u
        direct = rel(average(a), b)+rel(average(b), a)
        assert direct == rel(a, average(b))+rel(b, average(a))
        return direct

    def binary(op, u, v):
        matrix = tuple(tuple(map(op, x, y)) for x, y in zip(u[:2], v[:2]))
        w = (*matrix, u[2]+v[2])
        assert defect(w) <= defect(u)+defect(v)
        return w

    def jump(a, b, s):
        return Fraction(sum(x >= s and y < -s for x, y in zip(a, b)), n)

    def leaf():
        return (*(tuple(Fraction(rng.randrange(-6, 8)) for _ in range(n))
                  for _ in range(2)), 1)

    count = 0
    for _ in range(32):
        rows = [leaf() for _ in range(5)]
        eta = max(map(defect, rows))
        x = rows[0]
        for j in range(1, 21):
            y = rows[rng.randrange(5)]
            assert abs(rel(x[0], y[0])-rel(x[1], y[1])) <= defect(x)+defect(y)
            s = Fraction(rng.randrange(1, 6), 2)
            err = (x[2]+y[2])*eta/s
            rank = jump(x[0], y[0], 0)
            assert jump(x[1], y[1], s)-err <= rank <= jump(x[1], y[1], -s)+err
            x = binary(min if j % 2 else max, x, y)
            count += 1
    return count


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so all assertions are active")
    for p in (2, 3, 5, 7):
        print(f"p={p}, dual dimension, terms, centre pairs:", transition_test(p, p+4))
    total = sum(hasse_rectangle(*args) for args in
                [(2, 7, 4), (3, 8, 3), (3, 8, 6), (5, 19, 10), (7, 28, 14)])
    try:
        hasse_rectangle(2, 4, 2)
    except ValueError:
        pass
    else:
        raise AssertionError("singular Hasse derivative went undetected")
    print("Monomials tested in translated moments:", total)
    print("Small scaled recurrence checks:", compressed_moment_test())
    print("Full-size pure-component strips, both margins:", full_size_projection())
    print("Prefix intersections:", sum(prefix_test(p, d) for p, d in
                                       [(2, 4), (3, 3), (5, 2), (7, 2)]))
    print("Cut congruences:", cut_polynomial_test())
    print("Alternating finite lattice comparisons:", finite_maps())


if __name__ == "__main__":
    main()
