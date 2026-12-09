"""Independent integer lattice index for the integral tame valuation ideal."""
from itertools import product
from math import comb

from sympy import Matrix, eye, isprime
from sympy.matrices.normalforms import hermite_normal_form


def valuation(x, ell):
    if not x:
        raise ValueError("use a separate zero case")
    n = 0
    while x % ell == 0:
        n += 1
        x //= ell
    return n


def local_order(k, p, ell, a, u):
    matrix = Matrix(k, k + 1, lambda i, j: (
        comb(k-j, i+1-j) * p**j * u**(i+1-j) if j <= i+1 else 0
    ) - int(j == i+1))
    # PB_j for j>=1 form a presentation of lower-coordinate corrections.
    lower = matrix[:, 1:].row_join(ell**a * eye(k))
    with_top = lower.row_join(matrix[:, :1])
    index_lower = hermite_normal_form(lower).det()
    index_with_top = hermite_normal_form(with_top).det()
    return valuation(index_lower // index_with_top, ell)


def prime_for(d, ell):
    if d == 0:
        return 2
    m = 1
    while m % ell == 0 or not isprime(1 + m*ell**d):
        m += 1
    return 1 + m*ell**d


count = 0
for k, ell in [(4, 5), (4, 7), (6, 7), (8, 11)]:
    for d, a, u in product(range(3), range(6), [0, 1, ell, ell**2]):
        p = prime_for(d, ell)
        b = a + d + 1 if u == 0 else valuation(u, ell)
        actual = local_order(k, p, ell, a, u)
        assert actual == min(k*max(0, d-b), max(0, a-b))
        count += 1

for s, (ell, p, B, residue) in product(range(1, 21), [(5, 11, 15, 3), (7, 29, 91, 25)]):
    # For larger s reduce the leading normalized Legendre unit directly.
    unit = pow(256 * B**2, -1, p)
    assert unit == residue and pow(unit, (p-1)//ell, p) != 1
    assert local_order(4, p, ell, s, 1) == min(s, 4)
    count += 2
print("Tame ideal assertions:", count)
