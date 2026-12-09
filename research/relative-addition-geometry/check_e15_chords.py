"""Finite exact tests of RA113's affine-frame extraction and Tate log chords.

Uses only integer and rational arithmetic. The cyclotomic unit test works
at all primes over the tested rational prime, including the ramified prime.
The determinant tests concern the indicated truncations, not cohomology.
"""

from fractions import Fraction
from functools import lru_cache
from itertools import permutations
from math import comb


def order(value, prime):
    value = Fraction(value)
    if not value:
        raise ValueError('valuation of zero')
    result = 0
    for n, sign in ((abs(value.numerator), 1), (value.denominator, -1)):
        while n % prime == 0:
            n //= prime
            result += sign
    return result


def add(left, right, sign=1):
    return [a + sign*b for a, b in zip(left, right)]


def multiply(left, right):
    size = len(left)
    result = [0]*size
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[(i+j) % size] += a*b
    return result


def reduced(poly):
    # z^(P-1) = -(1+...+z^(P-2)).
    return [x - poly[-1] for x in poly[:-1]]


def strip(poly):
    while poly and poly[-1] == 0:
        poly.pop()
    return poly


def coprime_mod_p(left, right, p):
    a, b = strip(left.copy()), strip(right.copy())
    while b:
        while a and len(a) >= len(b):
            scalar = a[-1]*pow(b[-1], -1, p) % p
            shift = len(a) - len(b)
            for i, coefficient in enumerate(b):
                a[shift+i] = (a[shift+i] - scalar*coefficient) % p
            strip(a)
        a, b = b, a
    return len(a) == 1


def cyclotomic_order(poly, p, hecke):
    coefficients = reduced(poly)
    if p == hecke:
        # z-1 is a uniformizer, and 1,...,(z-1)^(P-2) is an integral basis.
        basis = [sum(comb(n, j)*c for n, c in enumerate(coefficients) if j <= n)
                 for j in range(hecke-1)]
        return min(order(c, p)+Fraction(j, hecke-1) for j, c in enumerate(basis) if c)
    exponent = min(order(c, p) for c in coefficients if c)
    scaled = [Fraction(c)*Fraction(p)**(-exponent) for c in coefficients]
    residues = [c.numerator*pow(c.denominator, -1, p) % p for c in scaled]
    # Verify a unit in every component of Z_p[z]/Phi_P.
    assert coprime_mod_p(residues, [1]*hecke, p)
    return exponent


@lru_cache(maxsize=None)
def sigma5(n):
    return sum(d**5 for d in range(1, n+1) if n % d == 0)


def series(t, phase, hecke, cutoff):
    f, g = [0]*hecke, [0]*hecke
    for n in range(1, cutoff+1, 2):
        f[(n*phase) % hecke] -= Fraction(16*sigma5(n), n)*t**n
    for j in range(1, cutoff//2+1):
        v = order(j, 2)
        coefficient = Fraction(384 * 2**(5*v) * sigma5(j >> v), j)
        # Independent AP35a difference of the two Eisenstein divisor sums.
        assert coefficient == Fraction(384*(sigma5(j) - (sigma5(j//2) if j % 2 == 0 else 0)), j)
        g[(2*j*phase) % hecke] += coefficient*t**(2*j)
    return f, g


def check_chord(p, hecke, depth, unit, cutoff):
    t = unit*p**depth
    (f1, g1), (f2, g2), (f3, g3) = [series(t, r, hecke, cutoff) for r in (1, 2, 3)]
    d1 = multiply(add(f2, f1, -1), add(g3, g1, -1))
    d2 = multiply(add(f3, f1, -1), add(g2, g1, -1))
    actual = cyclotomic_order(add(d1, d2, -1), p, hecke)
    correction = Fraction(3, hecke-1) if p == hecke else 0
    assert actual == 3*depth + order(16*384, p) + correction


def check_three_chords(p, hecke, depth, unit, cutoff):
    t = unit*p**depth
    matrices = []
    for r in (1, 2, 3, 4):
        f, g = series(t, r, hecke, cutoff)
        h, eta = [0]*hecke, [0]*hecke
        for j in range(1, cutoff//2+1):
            eta[(2*j*r) % hecke] -= Fraction(252*sigma5(j), j)*t**(2*j)
        for j in range(1, cutoff//4+1):
            h[(4*j*r) % hecke] -= Fraction(126*sigma5(j), j)*t**(4*j)
        assert h == add(eta, [Fraction(21, 32)*c for c in g])
        matrices.append((f, g, h))
    rows = [[add(a, b, -1) for a, b in zip(row, matrices[0])] for row in matrices[1:]]
    determinant = [0]*hecke
    for perm in permutations(range(3)):
        inversions = sum(perm[i] > perm[j] for i in range(3) for j in range(i+1, 3))
        triple = multiply(multiply(rows[0][perm[0]], rows[1][perm[1]]), rows[2][perm[2]])
        determinant = add(determinant, triple, (-1)**inversions)
    expected = 7*depth+order(16*384*126, p)+(Fraction(6, hecke-1) if p == hecke else 0)
    assert cyclotomic_order(determinant, p, hecke) == expected


def check_three_transverse(p, hecke, depth):
    period = hecke**2
    cutoff = 2*period+4
    delta = Fraction(depth, period)
    minima = []
    for k in (1, 2, 4):
        terms = []
        for j in range(1, cutoff//k+1):
            if k == 1 and j % 2 == 0:
                continue
            if k == 2:
                v = order(j, 2)
                numerator = 2**(5*v)*sigma5(j >> v)
            else:
                numerator = sigma5(j)
            terms.append((k*j*delta+order(Fraction(numerator, j), p), k*j))
        terms.sort()
        assert terms[0][0] < terms[1][0]
        exponent = k
        if p > 2 or k == 4:
            while (p-1)*exponent*delta < 1:
                exponent *= p
        assert terms[0][1] == exponent
        minima.append(exponent % period)
    assert 0 not in minima and len(set(minima)) == 3


def check_affine(hecke):
    weights = [0]*hecke
    for m in (-2, -1, 1, 2, 3):
        weights[pow(2*m, -1, hecke)] = (-1)**(3-m)*comb(5, m+2)
    assert sum(weights) == 10 and sum(c*c for c in weights) == 152
    gram = [[0]*hecke for _ in range(hecke)]
    sums = [0]*hecke
    for origin in range(hecke):
        for scale in range(1, hecke):
            inverse = pow(scale, -1, hecke)
            row = [weights[(i-origin)*inverse % hecke] for i in range(hecke)]
            for i, a in enumerate(row):
                sums[i] += a
                for j, b in enumerate(row):
                    gram[i][j] += a*b
    assert len(set(sums)) == 1
    assert all(gram[i][j] == (152*(hecke-1) if i == j else -52)
               for i in range(hecke) for j in range(hecke))
    assert gram[0][0] - gram[0][1] == 152*hecke-100


def check_full_fourier(hecke):
    # Full transverse origin s modulo P^2. The two rows pick exponents
    # congruent to 1 and 2, respectively. Test the determinant support
    # and its rational coefficient bounds after using width d/P^2.
    period = hecke**2
    cutoff = 8*period + 2
    determinant = {}
    for r, u, sign in ((1, 2, 1), (2, 1, -1)):
        odds = [n for n in range(r, cutoff+1, period) if n % 2]
        evens = [m for m in range(u, cutoff+1, period) if m % 2 == 0]
        for n in odds:
            for m in evens:
                exponent = n + m
                if exponent > cutoff:
                    continue
                j = m//2
                a = Fraction(sigma5(n), n)
                b = Fraction(2**(5*order(j, 2)) * sigma5(j >> order(j, 2)), j)
                determinant[exponent] = determinant.get(exponent, 0) + sign*a*b
    assert determinant[3] == 1
    assert all((n-3) % (2*period) == 0 for n in determinant)
    for p in (2, 3, 5, 7, 11, 13, 17, 127):
        # Integer conservative choice d with p^d > (2P)^6.
        depth = 1
        while p**depth <= (2*hecke)**6:
            depth += 1
        for n, coefficient in determinant.items():
            if n > 3 and coefficient:
                assert Fraction((n-3)*depth, period) + order(coefficient, p) > 0


def main():
    cases = 0
    transverse_cases = 0
    for hecke in (7, 11, 13, 17):
        check_affine(hecke)
        check_full_fourier(hecke)
        for p in (2, 3, 5, 7, 11, 13, 17, 19, 127):
            for depth, unit in ((1, 1), (1, p+1), (3, -1)):
                for cutoff in (7, 18):
                    check_chord(p, hecke, depth, unit, cutoff)
                    check_three_chords(p, hecke, depth, unit, cutoff)
                    cases += 1
            if p != hecke:
                for depth in (1, 2, 3, 7, hecke, hecke**2):
                    check_three_transverse(p, hecke, depth)
                    transverse_cases += 1
    print(f'4 full affine Gram matrices, 4 full-period Fourier supports, {cases} each of exact two- and three-chord valuations, and {transverse_cases} transverse minima passed.')


if __name__ == '__main__':
    main()
