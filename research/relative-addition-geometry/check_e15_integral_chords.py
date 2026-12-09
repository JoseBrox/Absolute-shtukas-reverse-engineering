"""Smith certificates for the affine-frame weight differences over Z (SymPy)."""

from math import comb
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form


def affine_orbit(p, k):
    weights = {pow(2*m, -1, p): (-1)**(k-1-m) * comb(k+1, m+2)
               for m in range(-2, k) if m}
    orbit = []
    for scale in range(1, p):
        for origin in range(p):
            v = [0]*p
            for at, weight in weights.items():
                v[(scale*at+origin) % p] = weight
            orbit.append(v)
    return orbit


def smith_in_augmentation(coordinates):
    # Every generator sums to zero. Dropping the last coordinate identifies
    # that primitive hyperplane integrally with Z^(N-1).
    base, *others = coordinates
    columns = [[x-y for x, y in zip(v[:-1], base[:-1])] for v in others]
    hnf = hermite_normal_form(Matrix(columns).T)
    assert hnf.rows == hnf.cols == len(base)-1
    snf = smith_normal_form(hnf, domain=ZZ)
    return [abs(int(snf[j,j])) for j in range(snf.rows)]


def check(p, k, all_fibers=False):
    orbit = affine_orbit(p, k)
    w = comb(k+1, 2)
    assert {sum(v) for v in orbit} == {w}
    within = smith_in_augmentation(orbit)
    assert within == [1]*(p-1)
    if all_fibers:
        tagged = [[0]*(d*p) + v + [0]*((p-d)*p)
                  for d in range(p+1) for v in orbit]
        all_values = smith_in_augmentation(tagged)
        assert all_values == [1]*(p*p-1) + [w]*p
        return f'P={p}, k={k}: within {p-1} ones; all tagged fibers {p*p-1} ones, {p} entries {w}'
    return f'P={p}, k={k}: within {len(within)} ones'


if __name__ == '__main__':
    for p,k,full in ((7,4,True), (11,4,False), (11,6,False), (13,8,False)):
        print(check(p,k,full))
