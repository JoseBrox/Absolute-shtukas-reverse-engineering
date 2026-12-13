"""Exact finite checks for IR76. Python 3.12 and SymPy 1.14."""
from itertools import product
from math import gcd

from sympy import I, Poly, Rational, symbols


def levels():
    schedules = 0
    steps = 0
    for bit_loss, node_factor in product((4, 12, 31, 512), (1, 15, 1234)):
        # c = 2**(-bit_loss). Only integer exponents are compared.
        for b in list(range(2, 1025)) + [10**k for k in range(4, 21)]:
            v = node_factor * b * (1 << (2 * bit_loss))
            a0 = min(b, (v * v - 1).bit_length() + 6)
            a = a0
            indices = []
            while a < b:
                new = min(b, (3 * a) // 2)
                assert a < new and (new == b or 3 * new >= 4 * a)
                # (5) after clearing denominators and cancelling the
                # power representing the degree of the new generator.
                assert 2 * a - new >= (v - 1).bit_length()
                indices.append(a)
                steps += 1
                a = new
            assert a == b and sum(indices) <= 4 * b
            schedules += 1
    print(schedules, "cyclotomic schedules,", steps, "Fourier changes")


def exponents():
    # The powers of D from IR76a, all in hundredths. The strict
    # inequalities leave room for every fixed power of log D.
    L, U, low, high, p, q = 51, 44, 1, 46, 14, 105
    # q alone is in thousandths.
    assert 2 * L > 100
    assert (L + U < 100 and 10 * (L + p) + q < 1000)
    assert 100 - L - high > low
    assert 2 * high < 100
    assert min(2 * U, 2 * (100 - L) - high) > L
    assert q + 20 * L - 1000 < 10 * p
    assert 10 * (high - p) + 2 * q > 10 * L
    assert 5 * (100 - p) + q > 10 * L
    assert Rational(10**6 - 1000, 200) > 1004
    assert 1000 * q > 2 * 1000 * 4
    print("All strict extrapolation and degree margins verified")


def trinomials():
    x = symbols("x")
    total = non_torsion = torsion = signed = 0
    for L in range(2, 23):
        roots = (1, -1, I, -I) if L <= 12 else (1, -1)
        for j, b, c in product(range(1, L), roots, roots):
            P = Poly(x**L + b*x**j + c, x, extension=I)
            S = Poly(1 + b.conjugate()*x**(L-j) + c.conjugate()*x**L, x, extension=I)
            G = P.gcd(S)
            g = gcd(L, j)
            assert G.degree() <= 2 * g
            # Every common root satisfies X**(24*g) = 1.
            assert Poly(x**(24*g)-1, x, extension=I).rem(G).is_zero
            for A, exponent in P.factor_list()[1]:
                if S.rem(A).is_zero:
                    assert exponent == 1
                    torsion += 1
                else:
                    assert 2 * A.degree() >= L
                    non_torsion += exponent
                    if b in (1, -1) and c in (1, -1):
                        possible = any(b == (eps**j)*(eta**L) and c == -(eta**L)
                                       for eps, eta in product((1, -1), repeat=2))
                        if possible:
                            assert A.degree() >= j
                            signed += 1
            total += 1
    print(total, "Gaussian trinomials,", non_torsion, "nontorsion factors,",
          torsion, "torsion factors,", signed, "signed factors of degree >= j")


if __name__ == "__main__":
    levels()
    exponents()
    trinomials()
