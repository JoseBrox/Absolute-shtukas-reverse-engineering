"""Exact controls for peano-effectivity-gates.md (Python + SymPy 1.14)."""
from collections import defaultdict
from functools import lru_cache
from math import gcd, lcm, prod

import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form

from check_witt_coherent_domains import partitions, rho


def rows(n):
    a = sp.eye(n)
    for i in range(n - 1):
        a[i, i + 1], a[i + 1, i] = 1, -1
    b = a.copy()
    b[:, 0] = sp.eye(n)[:, n - 1]
    return a, b


def fibonacci(k):
    a, b = 0, 1
    for _ in range(k):
        a, b = b, a + b
    return a


@lru_cache(None)
def basis(d, n):
    if n == 0:
        return ((),) if d == 0 else ()
    out = []
    for k in range(d + 1):
        for local in partitions(k):
            for rest in basis(d - k, n - 1):
                out.append(rest + tuple((n - 1, j) for j in local))
    return tuple(out)


def multiply(left, right):
    out = defaultdict(int)
    for a, x in left.items():
        for b, y in right.items():
            out[tuple(sorted(a + b))] += x * y
    return {k: v for k, v in out.items() if v}


def gamma(d, matrix):
    """Expand the actual h_j(B e_i) as coefficients of integer powers of H."""
    source, target = basis(d, matrix.cols), basis(d, matrix.rows)
    positions = {e: k for k, e in enumerate(target)}
    result = sp.zeros(len(target), len(source))

    @lru_cache(None)
    def generator(j, col):
        coeffs = {(): 1}
        for k in range(matrix.rows):
            part = {(): 1}
            for w in range(1, j + 1):
                for lam in partitions(w):
                    count = {v: lam.count(v) for v in set(lam)}
                    value = sp.binomial(matrix[k, col], len(lam))
                    value *= sp.factorial(len(lam)) / prod(sp.factorial(t) for t in count.values())
                    if value:
                        assert value == int(value)
                        part[tuple((k, v) for v in lam)] = int(value)
            coeffs = {mon: v for mon, v in multiply(coeffs, part).items() if sum(w for _, w in mon) <= j}
        return {mon: v for mon, v in coeffs.items() if sum(w for _, w in mon) == j}

    for col, term in enumerate(source):
        coeffs = {(): 1}
        for i, j in term:
            coeffs = multiply(coeffs, generator(j, i))
        for mon, value in coeffs.items():
            result[positions[mon], col] = value
    return result


def check_rows():
    certs = 0
    for n in range(1, 19):
        a, b = rows(n)
        assert a.det() == fibonacci(n + 1)
        smith = smith_normal_form(a, domain=sp.ZZ)
        assert [abs(smith[i, i]) for i in range(n)] == [1] * (n - 1) + [fibonacci(n + 1)]
        assert abs(b.det()) == 1
        assert (a - b).rank() <= 1
        certs += 1
    primes = list(sp.primerange(2, 50))
    for j, r in enumerate(primes):
        for s in primes[j + 1:]:
            assert gcd(fibonacci(r), fibonacci(s)) == 1
            certs += 1
    for n in range(1, 6):
        a, b = rows(n)
        for d in range(1, 4):
            g, h = gamma(d, a), gamma(d, b)
            first = [sum(i == 0 for i, _ in mon) for mon in basis(d, n)]
            assert abs(g.det()) == fibonacci(n + 1)**sum(first)
            assert abs(h.det()) == 1
            assert all(g[:, j] == h[:, j] for j, l in enumerate(first) if l == 0)
            certs += 1
    return certs


def coherent_basis(d):
    b = len(partitions(d))
    dual = sp.eye(b)
    for n in sp.divisors(d):
        if n > 1:
            dual = dual.row_join(rho(d, int(n)).T)
    clearing = lcm(*(x.q for x in dual))
    z = clearing * dual
    assert all(x.q == 1 for x in z)
    h = hermite_normal_form(z.applyfunc(sp.Integer))
    basis_matrix = clearing * h.T.inv()
    assert all(x.q == 1 for x in basis_matrix)
    return basis_matrix


def verschiebung(d, p_power):
    a, b = partitions(d), partitions(d // p_power)
    m = sp.zeros(len(b), len(a))
    for j, mon in enumerate(a):
        if all(e % p_power == 0 for e in mon):
            m[b.index(tuple(e // p_power for e in mon)), j] = 1
    return m


def check_divisibility():
    certs = 0
    for d in range(1, 11):
        source = coherent_basis(d)
        for p in (2, 3, 5, 7):
            p_power = p
            while p_power <= d and d % p_power == 0:
                lower_weight = d // p_power
                lowered = verschiebung(d, p_power) * source / p_power
                coords = coherent_basis(lower_weight).inv() * lowered
                assert all(x.q == 1 for x in coords), (d, p, p_power)
                certs += 1
                p_power *= p
    return certs


if __name__ == '__main__':
    print(f'{check_rows()} exact finite Smith, gcd and actual Witt determinant controls passed')
    print(f'{check_divisibility()} exact HNF checks of divided Verschiebung on coherent bases passed')
