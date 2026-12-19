#!/usr/bin/env python3
"""Exact controls for ordinary integral normalized Schanuel pivots.

Uses only the Python standard library. The genuine one-parameter solution is
computed from the closed exponential, separately from the prime-to-p log
recursion. Ramified coefficients use the exact relations eta^2=eta+1 and
pi^e=p, not floating p-adic approximations.
"""

from fractions import Fraction as Q
from itertools import product
from math import factorial, gcd, inf


def integer_valuation(n, p):
    if n == 0:
        return inf
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def rational_valuation(a, p):
    return integer_valuation(a.numerator, p) - integer_valuation(a.denominator, p)


def residue_rational(a, p):
    assert rational_valuation(a, p) >= 0
    return a.numerator * pow(a.denominator, -1, p) % p


def mul_two(a, b, degree):
    out = {}
    for (i, j), x in a.items():
        for (k, l), y in b.items():
            if i + j + k + l <= degree:
                power = (i + k, j + l)
                out[power] = out.get(power, Q(0)) + x * y
    return {power: value for power, value in out.items() if value}


def solve_two(degree, c, P, feedback, omit_prime=None):
    """Solve (1+c+feedback)w + P - log(1+w)=0 by exact substitution."""
    w = {}
    for d in range(1, degree + 1):
        wp = mul_two(w, w, d)
        correction = mul_two(feedback, w, d)
        for k in range(2, d + 1):
            if omit_prime is None or k % omit_prime:
                for index, value in wp.items():
                    correction[index] = (
                        correction.get(index, Q(0)) + (-1) ** k * value / k
                    )
            wp = mul_two(wp, w, d)
        for i in range(d + 1):
            index = (i, d - i)
            value = -(P.get(index, Q(0)) + correction.get(index, Q(0))) / c
            if value:
                w[index] = value
    return w


def check_feedback():
    limit = 12
    cases = 0
    for p, order, c, coeff in product((2, 3, 5), (1, 2), (1, 7), (0, 1, 2, 3, 5)):
        assert gcd(p, c) == 1
        P = {(order, 0): Q(coeff), (0, order): Q(p), (1, order): Q(2 * coeff)}
        feedback = {(0, 1): Q(2), (2, 0): Q(1)}
        approx = solve_two(limit, c, P, feedback, p)
        actual = solve_two(limit, c, P, feedback)
        assert all(rational_valuation(v, p) >= 0 for v in approx.values())
        d = min(
            (sum(a) for a, v in approx.items() if rational_valuation(v, p) == 0),
            default=limit + 1,
        )
        first = min(
            (sum(a) for a, v in actual.items() if rational_valuation(v, p) < 0),
            default=limit + 1,
        )
        assert first == min(p * d, limit + 1)
        for i in range(first):
            for j in range(first - i):
                key = (i, j)
                assert residue_rational(actual.get(key, Q(0)), p) == residue_rational(
                    approx.get(key, Q(0)), p
                )
        if first <= limit:
            for i in range(first + 1):
                j = first - i
                expected = 0
                if i % p == j % p == 0:
                    expected = pow(
                        residue_rational(approx.get((i // p, j // p), Q(0)), p),
                        p,
                        p,
                    )
                assert residue_rational(p * actual.get((i, j), Q(0)), p) == (
                    (-1) ** (p - 1) * expected * pow(c, -1, p)
                ) % p
        cases += 1

    w = solve_two(10, 5, {(2, 0): Q(2)}, {})
    assert [w[k, 0] for k in (2, 4, 6)] == [Q(-2, 5), Q(-2, 125), Q(-52, 9375)]
    assert all(rational_valuation(v, 2) >= 0 for v in w.values())
    assert min(sum(a) for a, v in w.items() if rational_valuation(v, 3) < 0) == 6
    print(f"{cases} exact two-parameter feedback cases and the explicit (2,3) chart.")



def check_residue_germ():
    # In the explicit chart the eliminated t-coordinate is x=u. Clearing the
    # unit denominator gives (2u^2+6w)(1+w^p)-sum((-1)^(j-1)w^j/j).
    # At p=2 this equation is -w, so the colon test is positive globally.
    assert 2 % 2 == 6 % 2 == 0
    assert residue_rational(-Q(1), 2) != 0

    # At p=3 there is a local test map to F3[u]/(u^3), with w=2u^2.
    # It kills the graph equation but not w and preserves center units,
    # certifying nonvanishing in the localized polynomial quotient.
    w = {(2, 0): Q(2)}
    w2 = mul_two(w, w, 2)
    w3 = mul_two(w2, w, 2)
    lhs = mul_two({(2, 0): Q(2) + 6 * w[(2, 0)]}, {(0, 0): Q(1), **w3}, 2)
    fn = {key: lhs.get(key, Q(0)) - w.get(key, Q(0)) + w2.get(key, Q(0)) / 2
          for key in lhs.keys() | w.keys() | w2.keys()}
    assert all(residue_rational(coefficient, 3) == 0 for coefficient in fn.values())
    assert residue_rational(w[(2, 0)], 3) != 0
    print("Explicit smooth residue-germ colon test: zero at 2; local nonzero witness at 3.")

class Ramified:
    """Q(eta, pi), with inert eta and Eisenstein pi for the marked place."""

    def __init__(self, p, e):
        self.p, self.e = p, e
        assert all((a * a - a - 1) % p for a in range(p))
        self.zero = (Q(0),) * (2 * e)
        self.one = self.basis(0, 0)
        self.eta = self.basis(0, 1)
        self.pi = self.basis(1, 0) if e > 1 else self.scale(p, self.one)

    def basis(self, i, j):
        x = list(self.zero)
        x[2 * i + j] = Q(1)
        return tuple(x)

    @staticmethod
    def add(x, y):
        return tuple(a + b for a, b in zip(x, y))

    @staticmethod
    def scale(a, x):
        return tuple(a * b for b in x)

    def subtract(self, x, y):
        return self.add(x, self.scale(-1, y))

    def multiply(self, x, y):
        out = list(self.zero)
        for a, u in enumerate(x):
            if not u:
                continue
            for b, v in enumerate(y):
                if not v:
                    continue
                wrap, i = divmod(a // 2 + b // 2, self.e)
                j = a % 2 + b % 2
                coefficient = u * v * self.p**wrap
                if j == 2:
                    out[2 * i] += coefficient
                    out[2 * i + 1] += coefficient
                else:
                    out[2 * i + j] += coefficient
        return tuple(out)

    def power(self, x, n):
        out = self.one
        for _ in range(n):
            out = self.multiply(out, x)
        return out

    def valuation(self, x):
        return min(
            (i // 2 + self.e * rational_valuation(a, self.p)
             for i, a in enumerate(x) if a),
            default=inf,
        )

    def residue(self, x):
        assert self.valuation(x) >= 0
        return tuple(residue_rational(a, self.p) for a in x[:2])

    def mul_series(self, x, y, degree):
        out = [self.zero] * (degree + 1)
        for i, a in enumerate(x):
            if a != self.zero:
                for j, b in enumerate(y[:degree - i + 1]):
                    if b != self.zero:
                        out[i + j] = self.add(out[i + j], self.multiply(a, b))
        return out

    def exp_minus_one(self, x, degree):
        out = [self.zero] * (degree + 1)
        power = [self.one] + [self.zero] * degree
        for n in range(1, degree + 1):
            power = self.mul_series(power, x, degree)
            out = [
                self.add(a, self.scale(Q(1, factorial(n)), b))
                for a, b in zip(out, power)
            ]
        return out

    def log_replacement_inverse(self, x, degree):
        w = [self.zero] * (degree + 1)
        for s in range(1, degree + 1):
            power = w[:s + 1]
            coeff = x[s]
            for j in range(2, s + 1):
                power = self.mul_series(power, w[:s + 1], s)
                if j % self.p:
                    coeff = self.subtract(coeff, self.scale(Q((-1) ** (j-1), j), power[s]))
            w[s] = coeff
        return w

    def coupled_coordinate(self, w, z, degree):
        zz = self.mul_series(z, z, degree)
        return [
            self.subtract(w[i], self.add(z[i], self.add(z[i-1] if i else self.zero, zz[i])))
            for i in range(degree + 1)
        ]


def check_coupled():
    cases = 0
    for p in (2, 3, 7):
        for e in range(1, p):
            ring = Ramified(p, e)
            eta_plus_one = ring.add(ring.one, ring.eta)
            for d, c1, c2 in product(
                range(1, 4), (ring.one, ring.eta), (ring.eta, eta_plus_one)
            ):
                degree = p * d
                Z1 = [ring.zero] * (degree + 1)
                Z2 = Z1.copy()
                Z1[1] = ring.pi
                Z1[d] = ring.add(Z1[d], c1)
                Z2[d], Z2[d + 1] = c2, ring.one

                # x=t-1; the actual logarithm inputs are
                # w1=y+z+x*z+z*z, w2=z, with subgroup b1=b2=0.
                W = ring.exp_minus_one(Z1, degree)
                Z = ring.exp_minus_one(Z2, degree)
                Y = ring.coupled_coordinate(W, Z, degree)
                Wr = ring.log_replacement_inverse(Z1, degree)
                Zr = ring.log_replacement_inverse(Z2, degree)
                Yr = ring.coupled_coordinate(Wr, Zr, degree)
                assert all(ring.valuation(q) >= 0 for q in Yr + Zr)
                for actual, approx in ((Y, Yr), (Z, Zr)):
                    assert all(
                        ring.residue(actual[i]) == ring.residue(approx[i])
                        for i in range(degree)
                    )
                assert min(ring.valuation(Y[degree]), ring.valuation(Z[degree])) == -e
                # The inverse residue pivot matrix is [[-1,1],[0,-1]].
                t = (-1) ** (p - 1)
                c1p, c2p = ring.power(c1, p), ring.power(c2, p)
                assert ring.residue(ring.scale(p, Y[degree])) == ring.residue(
                    ring.scale(t, ring.subtract(c2p, c1p))
                )
                assert ring.residue(ring.scale(p, Z[degree])) == ring.residue(
                    ring.scale(-t, c2p)
                )
                cases += 1
    print(f"{cases} coupled closed-exponential cases over inert/residue and ramified rings.")


def check_sharp_boundary():
    for p in (2, 3, 5, 7, 11):
        for e in range(1, 2 * p + 2):
            assert all(
                ell - e * integer_valuation(ell, p) >= 1
                for ell in range(1, 2 * p * p)
            ) == (e < p)
            if e >= p:
                first = next(
                    n for n in range(1, p * p + 1)
                    if n - e * integer_valuation(factorial(n), p) < 0
                )
                assert first == (p * p if e == p else p)

    ring = Ramified(3, 4)
    z = [ring.zero, ring.pi, ring.one] + [ring.zero] * 4
    actual = ring.exp_minus_one(z, 6)
    approx = ring.log_replacement_inverse(z, 6)
    assert next(i for i, x in enumerate(approx) if ring.valuation(x) == 0) == 2
    assert next(i for i, x in enumerate(actual) if ring.valuation(x) < 0) == 3
    assert ring.valuation(actual[3]) == -1
    print("Sharp e=p and e>p boundaries and the finite-d ramified failure.")


if __name__ == "__main__":
    check_feedback()
    check_residue_germ()
    check_coupled()
    check_sharp_boundary()
