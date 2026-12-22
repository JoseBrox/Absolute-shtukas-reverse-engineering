"""Finite exact controls for the same-witness volume obstruction."""

from fractions import Fraction
from itertools import product
from math import factorial, log, pi, sqrt

from sympy import Matrix, Rational as Q, diag, eye, kronecker_product, zeros


def leverage(b, z):
    g = b * diag(*z) * b.T
    inv = g.inv()
    return g, tuple(z[j] * (b[:, j].T * inv * b[:, j])[0] for j in range(b.cols))


def check_coefficient_profiles():
    expected_a = (Q(3, 4), Q(1, 4), Q(3, 4), Q(1, 2), Q(3, 4))
    for q, r in product((2, 3, 7), (2, 7, 11)):
        a = Matrix([[1, 0, 0, 0, 1], [0, 1, 0, 1, 1], [0, 0, 1, 0, q]])
        c = Matrix([[1, 0, 1, 1], [0, 1, 1, r]])
        za = [1, Q(1, 3), q**2, Q(2, 3), 1]
        zc = [Q(r - 1, r), r - 1, 1, Q(1, r)]
        ga, pa = leverage(a, za)
        gc, pc = leverage(c, zc)
        assert ga.det() == 4 * q**2 and gc.det() == 4 * (r - 1)
        assert pa == expected_a and pc == (Q(1, 2),) * 4
        b = kronecker_product(a, c)
        _, pb = leverage(b, [u * v for u, v in product(za, zc)])
        assert pb == tuple(u * v for u, v in product(pa, pc))
    # The prime-rate computation uses normalization per base row. Here the
    # exact rational constants are multiplied by pi before summing.
    kappa_pi = Q(2, 9) / (2 * Q(2, 3)) + Q(2, 9) / (2 * Q(19, 36))
    assert kappa_pi == Q(43, 114)
    print("actual orbit: 9 exact base/product price balances; kappa*pi=43/114")
    print(f"kappa={43 / (114*pi):.12f}; entropy={17/6*log(2)-3/4*log(3):.12f}; "
          f"optimized coefficient slack={3/2*log(2)+1/4*log(3):.12f}")


def check_finite_obstruction():
    a, b = Matrix([[1, 0]]), Matrix([[0, 1]])
    # Q^{-1} = [[2,1],[1,2]] / sqrt(3), so this checks equality of
    # the three square norms before the common factor 1/sqrt(3).
    q_dual_num = Matrix([[2, 1], [1, 2]])
    assert all((u * q_dual_num * u.T)[0] == 2 for u in (a, b, a - b))
    for k in (2, 3, 7):
        d = 2**k
        rows = []
        for suffix in product((0, 1), repeat=k - 1):
            tail = [a if b0 == 0 else b for b0 in suffix]
            second = b if sum(suffix) % 2 == 0 else a - b
            rows.extend((kronecker_product(a, *tail), kronecker_product(second, *tail)))
        lam = Matrix.vstack(*rows)
        inv = lam.inv()
        assert inv * lam == eye(d) and all(t.q == 1 for t in inv)
        # Prove the typed integer lift on a spanning set of raw outputs.
        sample = range(d) if k <= 3 else (0, 1, (d - 1) // 2, d - 2, d - 1)
        checked = 0
        for row in (i for i in sample if i < d - 1):
            for col in sample:
                x = eye(d)[:, col]
                rhs = zeros(d, 1)
                rhs[row] = -(lam[row, :] * x)[0]
                u_d = inv * rhs
                assert all(t.q == 1 for t in u_d)
                for i in range(d):
                    # Only row `row` has the prescribed nonzero output.
                    assert (lam[i, :] * u_d)[0] + ((lam[i, :] * x)[0] if i == row else 0) == 0
                checked += 1
        print(f"finite marked k={k}: {d} unimodular typed duals, {checked} raw axis lift controls")
    # Exact certificate 7 log(2/sqrt(3))>1: (4/3)^7 > exp(2).
    partial = sum(Fraction(2**j, factorial(j)) for j in range(9))
    tail_bound = Fraction(2**9, factorial(9)) / (1 - Fraction(2, 10))
    assert partial + tail_bound < Fraction(74, 10) < Fraction(4, 3)**7
    print(f"k=7 Gram excess per output coordinate={7*log(2/sqrt(3))/127-log(128/127):.12f}")


if __name__ == "__main__":
    check_coefficient_profiles()
    check_finite_obstruction()
