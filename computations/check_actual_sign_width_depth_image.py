#!/usr/bin/env python3
"""Exact principal-branch, sign-chart and marked charge checks (Python 3)."""

from functools import lru_cache
from itertools import product
from math import gcd


def hensel_center(s, n):
    root = 1
    for i in range(1, n):
        modulus = 2 ** (i + 1)
        lifts = [
            a for a in (root, root + 2**i)
            if pow(a, 3**s, modulus) == 3 % modulus
        ]
        assert len(lifts) == 1
        root = lifts[0]
    return root


def principal_and_native_controls():
    modulus = 256
    a, b = hensel_center(3, 8), hensel_center(2, 8)
    delta = (b - a) % modulus
    assert (a % 16, b % 16, delta % 16) == (11, 3, 8)
    assert pow(a, 9, modulus) == hensel_center(1, 8)
    assert pow(b, 9, modulus) == 3
    for h in range(2, 8):
        assert (2 - (2 - 0) ** 2) % 4 == 2  # Actual old-coordinate read.
        assert (2 - pow(2, 2 ** (h + 1), 4)) ** 2 % 4 == 0
        assert (2 - pow(2, 2 ** (h + 1), 8)) ** 2 % 8 == 4
    print("Actual principal centers, foreign ninth-power carry and native W2=0 cut.")
    return delta


def add(x, y, modulus):
    return tuple((u + v) % modulus for u, v in zip(x, y))


def span(generators, modulus):
    out = {(0,) * len(generators[0])}
    for v in generators:
        multiples = {tuple(j * x % modulus for x in v) for j in range(modulus)}
        out = {add(x, y, modulus) for x in out for y in multiples}
    return out


class SignChart:
    """The actual monic X/projective and real charts after a sign read.

    The geometric DVR has the usual i and zeta_3 coefficient directions.
    Index the five integral polynomial parameters as i,zeta_3,t_X,Y,Z.
    """

    def __init__(self, sign):
        self.sign = sign
        self.modulus = 4
        self.exponents = (2, 2, 2, 3, 3)
        self.zero_exp = (0,) * 5
        self.one = {self.zero_exp: 1}
        self.i, self.zeta, self.t, self.Y, self.Z = (
            {tuple(int(j == k) for j in range(5)): 1} for k in range(5)
        )
        self.const = lambda n: {self.zero_exp: n % 4} if n % 4 else {}

        # Choose the p-adic square-root embeddings with roots of -919 and
        # -271 congruent to 1 mod4. This fixes a genuine CP-351 coefficient
        # chart; simultaneous sign names still refer to the same chart.
        root_b = next(r for r in range(1, 64, 4) if (r * r + 919) % 64 == 0)
        root_c = next(r for r in range(1, 64, 4) if (r * r + 271) % 64 == 0)
        self.beta = self.scaled(919 * root_b, self.i)
        self.chi = self.scaled(271 * root_c, self.i)
        # Products of two i terms are reduced literally by i^2=-1.
        self.q = self.const(-919 * root_b * 271 * root_c)
        self.R = self.scaled(sign, self.q)

        C = 271**3
        t2 = self.scaled(pow(C, -1, 4), self.R)
        y3 = self.plus(self.const(919**3 + C), self.scaled(-2, self.R))
        z3 = self.plus(
            {(0, 0, 0, 1, 1): 3},
            self.scaled(2, self.plus(self.beta, self.chi)),
        )
        self.rules = (
            self.const(-1), self.scaled(-1, self.plus(self.one, self.zeta)), t2, y3, z3
        )

    @staticmethod
    def scaled(n, poly):
        return {key: n * x % 4 for key, x in poly.items() if n * x % 4}

    @staticmethod
    def plus(x, y):
        return {
            key: (x.get(key, 0) + y.get(key, 0)) % 4
            for key in x.keys() | y.keys()
            if (x.get(key, 0) + y.get(key, 0)) % 4
        }

    @lru_cache(maxsize=None)
    def reduce(self, power):
        for j in reversed(range(5)):
            if power[j] >= self.exponents[j]:
                fewer = list(power)
                fewer[j] -= self.exponents[j]
                out = {}
                for other, coefficient in self.rules[j].items():
                    reduced = self.reduce(tuple(a + b for a, b in zip(fewer, other)))
                    out = self.plus(out, self.scaled(coefficient, reduced))
                return out
        return {power: 1}

    def multiply(self, x, y):
        out = {}
        for a, u in x.items():
            for b, v in y.items():
                reduced = self.reduce(tuple(a1 + b1 for a1, b1 in zip(a, b)))
                out = self.plus(out, self.scaled(u * v, reduced))
        return out

    def power(self, x, n):
        out = self.one
        for _ in range(n):
            out = self.multiply(out, x)
        return out

    def check(self):
        C = 271**3
        assert 919**3 - C == 9 * 438**3 and gcd(919, 271) == 1
        assert self.power(self.i, 2) == self.const(-1)
        assert not self.plus(self.plus(self.power(self.zeta, 2), self.zeta), self.one)
        assert self.power(self.beta, 2) == self.const(919**3)
        assert self.power(self.chi, 2) == self.const(C)
        assert self.multiply(self.beta, self.chi) == self.q
        assert self.power(self.R, 2) == self.const(919**3 * C)
        assert self.scaled(C, self.power(self.t, 2)) == self.R
        assert self.power(self.t, 4) == self.const(919**3 * pow(C, -1, 4))
        assert not self.power(self.Y, 3)
        assert self.power(self.Z, 3) == self.scaled(3, self.multiply(self.Y, self.Z))
        assert self.const(2)
        assert len(list(product(*(range(n) for n in self.exponents)))) == 72


def sign_controls():
    plus, minus = SignChart(1), SignChart(-1)
    for chart in (plus, minus):
        chart.check()
    q = plus.q[plus.zero_exp]
    assert q % 2 == 1 and plus.R != minus.R
    assert (2 * q) % 4 != 0
    assert (q - (-q)) % 2 == 0
    # In the linked chart before the sign, the t_X exponents are 0..3.
    # Per common monomial with t_X exponent 0 or 1, evaluate its multiple
    # by R (a unit times t_X^2) at the two signs.
    joint = {(a + b * q, a - b * q) for a, b in product(range(4), repeat=2)}
    joint = {(a % 4, b % 4) for a, b in joint}
    assert joint == {(a, b) for a, b in product(range(4), repeat=2) if a % 2 == b % 2}
    print("Both genuine mod-4 signs are monic; joint linked reads share mod-2 values.")


def coset_representatives(modulus, generators):
    relations = span(generators, modulus)
    remaining = set(product(range(modulus), repeat=len(generators[0])))
    representatives = []
    while remaining:
        a = min(remaining)
        representatives.append(a)
        remaining -= {add(a, r, modulus) for r in relations}
    return representatives, relations


def charge_controls():
    before, relations = coset_representatives(32, [(8, 2), (0, 8)])
    after, sign_relations = coset_representatives(4, [(8, 2), (0, 8)])
    assert len(before) == 64 and len(after) == 8

    differing_images = []
    for n in range(1, 7):
        multiple = 2**n
        torsion = {(y, z) for y, z in before
                   if (multiple * y % 32, multiple * z % 32) in relations}
        lifted_after = {(y, z) for y, z in after
                        if (multiple * y % 4, multiple * z % 4) in sign_relations}
        pre = {y % 4 for y, _ in torsion}
        post = {y % 4 for y, _ in lifted_after}
        assert pre <= post
        differing_images.append(len(post) // len(pre))
        if n == 3:
            assert {y % 8 for y, _ in torsion} == {0, 4}
            assert {(y % 4, z % 2) for y, z in torsion} == {(0, 0), (0, 1)}
            assert pre == {0} and post == set(range(4))
            assert (0, 2) not in relations and (0, 2) in sign_relations
    assert differing_images == [2, 4, 4, 2, 1, 1]
    print("Original marked charge cosets: before/after index sequence 2,4,4,2,1,1.")


def embedded_and_abstract(delta):
    modulus = 4
    assert delta % modulus == 0
    for lower_width in (1, 2):
        one = (1, 0, 1, 0)
        U = (0, 1, delta % modulus, int(lower_width == 2))
        C = D = (0, 0, 0, 0)
        N = (0, 1, 0, int(lower_width == 2))
        linked = span([one, U], modulus)
        repair = span([one, C, N, D], modulus)
        assert linked == repair and len(repair) == 16

        # The same abstract repair has independent basis 1,C,N,(D).
        # The linked generator is C+N, with square 2D and cube zero.
        linked_generators = [(1, 0, 0), (0, 1, 1)]
        if lower_width == 2:
            linked_generators = [v + (0,) for v in linked_generators]
            linked_generators.append((0, 0, 0, 2))
        abstract_linked_image = span(linked_generators, modulus)
        phi_U = (0, 1, 2) + ((0,) if lower_width == 2 else ())
        assert phi_U not in abstract_linked_image
    print("Zero embedded charges; repaired abstract operator preserves neither linked image.")


if __name__ == "__main__":
    delta = principal_and_native_controls()
    sign_controls()
    charge_controls()
    embedded_and_abstract(delta)
