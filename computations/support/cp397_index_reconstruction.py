"""AP-007.34x8i2. Exact CP397 reconstruction from integer indices.

Requires Python 3 and SymPy with smith_normal_decomp. No external data.
The generator uses the five rows. Only the resulting integers, the
physical multiplicities and the one named sum enter the inverse.
Run with assertions enabled.
"""
from itertools import combinations_with_replacement, permutations, product
from math import isqrt, lcm

from sympy import Matrix, Rational, ZZ, diag, eye, zeros
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp

tags = ["".join(w) for w in permutations("0123")]
weights = [4]*18+[3]*6
metric = diag(*weights)
total = Matrix([[3]*18+[2]*6])


def generators():
    """Obtain a primitive basis only for producing and checking the data."""
    digit = Matrix([[int(w[0] == str(i)) for w in tags] for i in range(4)])
    held = ["0123", "1023", "2013", "3012"]
    pin = eye(24)[[tags.index(w) for w in held], :]
    contrast = zeros(1, 24)
    rows = [[184,-184,204,-204,0], [220,-220,220,-220,0],
            [0]*5, [9,-9,0,0,0]]
    for i, row in enumerate(rows):
        others = [w for w in tags if w[0] == str(i) and w not in held]
        for w, a in zip(others, row):
            contrast[tags.index(w)] = a
    y = Matrix([[2,1,0,0], [0,2,1,0], [0,0,2,1], [1,0,0,1]]) * digit
    assert total == Matrix([[1]*4]) * y
    a = Matrix.vstack(pin[0,:], pin[2,:]+2*pin[1,:],
                      5*pin[1,:]+3*pin[3,:], 85*pin[1,:]-y[1,:],
                      Matrix([[-153,-18,21,-36]]) * digit + contrast)
    smith, left, right = smith_normal_decomp(DomainMatrix.from_Matrix(a).convert_to(ZZ))
    d, u, v = (s.to_Matrix() for s in (smith, left, right))
    assert u*a*v == d and all(d[i,i] for i in range(5))
    return v[:,5:], a, y


def indices(basis):
    # A tag and every one of its tied copies give the same additional row.
    gram = basis.T * metric * basis
    y = total * basis
    add = y.T*y
    copies = [basis[i,:].T * basis[i,:] for i in range(24)]
    table = {}
    for size in range(3):
        for axes in combinations_with_replacement(range(24), size):
            g = sum((copies[i] for i in axes), gram)
            table[axes] = (g.det(method="domain-ge"), (g+add).det(method="domain-ge"))
    # Each free unit axis contributes a factor two on a single duplication;
    # every killed axis contributes one. Neither affects the observed sum.
    return table


def reconstruct(table):
    def d(*axes):
        return Rational(table[axes][0], table[()][0])

    def k(*axes):
        return Rational(table[axes][1], table[axes][0])-1

    def root(a):
        s = Rational(isqrt(a.p), isqrt(a.q))
        assert s*s == a
        return s

    magnitudes = Matrix([root(d(i)*(k()-k(i))) for i in range(24)])
    active = [i for i in range(24) if magnitudes[i]]
    assert len(active) == 23 and sum(weights[i] for i in active) == 86
    assert all(d(i) == 1 for i in range(24) if i not in active)
    p = zeros(24)
    for i,j in combinations_with_replacement(active, 2):
        numerator = (d(j)*magnitudes[i]**2+d(i)*magnitudes[j]**2
                     -d(i,j)*(k()-k(i,j)))
        p[i,j] = p[j,i] = numerator / (2*magnitudes[i]*magnitudes[j])
        assert p[i,j]**2 == d(i)*d(j)-d(i,j)
    assert p*metric*p == p
    # In the independent signs from positive roots solve P*diag(total)*s=|u|.
    # Only the free signs of this exact linear system need to be enumerated.
    system = p[:,active]*diag(*(total[i] for i in active))
    reduced, pivots = system.row_join(magnitudes).rref()
    assert len(pivots) == 19 and max(pivots) < len(active)
    free = [i for i in range(len(active)) if i not in pivots]
    solutions = []
    for values in product([-1,1], repeat=len(free)):
        s = [0]*len(active)
        for i,v in zip(free, values):
            s[i] = v
        for row,i in enumerate(pivots):
            s[i] = reduced[row,-1]-sum(reduced[row,j]*s[j] for j in free)
        if all(abs(a) == 1 for a in s):
            signed = [1]*24
            for i,v in zip(active, s):
                signed[i] = v
            solutions.append(diag(*signed))
    assert len(solutions) == 1
    sign = solutions[0]
    return sign*p*sign, sign*magnitudes


if __name__ == "__main__":
    basis, a, y = generators()
    table = indices(basis)
    p, u = reconstruct(table)
    # Independent checks using the original equations after reconstruction.
    assert p == p.T and p*metric*p == p
    assert a*p == zeros(5,24) and p*metric*basis == basis
    assert p*total.T == u
    denominator = lcm(*(int(x.q) for x in u))
    print("Pairs of index values:", len(table), "  Empty set:", table[()])
    print("Common denominator:", denominator)
    print("Numerators:", list(denominator*u))
    print("Reconstruction agrees on every source tag and every tied copy.")
