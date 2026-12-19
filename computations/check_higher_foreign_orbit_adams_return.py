#!/usr/bin/env python3
"""Exact orbit, marked width, trace, and charge controls (Python 3)."""

from itertools import product
from math import comb, gcd


def powers_mod(base, modulus):
    powers = [1]
    nxt = base % modulus
    while nxt != 1:
        powers.append(nxt)
        nxt = nxt * base % modulus
    return powers


def exponent_controls():
    tests = 0
    for m, f in product(range(1, 7), (2, 4, 6, 8, 12, 18, 30, 54)):
        order = 3**m
        all_roots = powers_mod(2, order)
        g = len(all_roots)
        orbit = set(powers_mod(pow(2, f, order), order))
        r = next(t for t in range(1, g+1) if pow(2, t, order) in orbit)
        M = len(orbit)
        assert g == 2 * 3**(m-1)
        assert r == gcd(f, g) and r*M == g
        assert set(powers_mod(pow(2, r, order), order)) == orbit
        u = 0
        n = f
        while n % 3 == 0:
            n //= 3
            u += 1
        u = min(m, 1 + u)
        assert M == 3 ** (m-u)
        assert len({(M * a) % order for a in all_roots}) == r
        assert len({(M * a) % order for a in orbit}) == 1
        tests += 1
    print(f"{tests} independent exponent-orbit return controls.")


def gf2_rem(a, b):
    while a and a.bit_length() >= b.bit_length():
        a ^= b << (a.bit_length() - b.bit_length())
    return a


def gf2_gcd(a, b):
    while b:
        a, b = b, gf2_rem(a, b)
    return a


def gf2_mul(a, b, polynomial):
    product = 0
    while b:
        if b & 1:
            product ^= a
        a <<= 1
        b >>= 1
    return gf2_rem(product, polynomial)


def rank_binary(columns):
    pivots = {}
    for value in columns:
        while value:
            i = value.bit_length() - 1
            if i not in pivots:
                pivots[i] = value
                break
            value ^= pivots[i]
    return len(pivots)


def hensel_center(s, n):
    center = 1
    for i in range(1, n):
        modulus = 2 ** (i + 1)
        lifted = [a for a in (center, center + 2**i)
                  if pow(a, 3**s, modulus) == 3 % modulus]
        assert len(lifted) == 1
        center = lifted.pop()
    return center


class Cyclotomic:
    """A literal coefficient model Z/q[T]/(T^(2d)+T^d+1), d=3^(m-1)."""

    def __init__(self, m, q):
        self.q = q
        self.d = 3 ** (m-1)
        self.n = 2 * self.d
        self.order = 3**m
        self.polynomial = (1 << self.n) | (1 << self.d) | 1
        self.zero = (0,) * self.n
        self.one = self.root_power(0)

    def root_power(self, k):
        a = [0] * self.n
        k %= self.order
        if k >= self.n:
            a[k - self.n] = a[k - self.d] = (-1) % self.q
        else:
            a[k] = 1
        return tuple(a)

    def add(self, x, y):
        return tuple((a+b) % self.q for a, b in zip(x, y))

    def sub(self, x, y):
        return tuple((a-b) % self.q for a, b in zip(x, y))

    def trace_root_power(self, k, f, M):
        trace = self.zero
        for i in range(M):
            trace = self.add(trace, self.root_power(k * pow(2, f*i, self.order)))
        return trace

    def scaled_one(self, multiple):
        return (multiple % self.q,) + (0,) * (self.n-1)

    def validate_closed_field(self):
        # Independent binary irreducibility test at the actual cyclotomic.
        powers = [2]
        for _ in range(self.n):
            powers.append(gf2_mul(powers[-1], powers[-1], self.polynomial))
        assert powers[self.n] == 2
        for prime in (2, 3):
            if self.n % prime == 0:
                assert gf2_gcd(self.polynomial, powers[self.n // prime] ^ 2) == 1

    def residue_power(self, k):
        return gf2_rem(1 << (k % self.order), self.polynomial)


def verify_residue_width_basis(ring, f, M, width):
    """The actual monic local basis, after T=xi(1+X) over the residue field."""
    jet = 2 + width
    cols = []
    # In these fixtures lambda=xi^M generates the fixed field F_{2^f}.
    assert f * M == ring.n
    for a, b in product(range(f), range(M * jet)):
        root_power = ring.residue_power(M*a + b)
        value = sum(
            root_power << (ring.n*j)
            for j in range(min(b+1, jet))
            if comb(b, j) % 2
        )
        cols.append(value)
    assert rank_binary(cols) == ring.n * jet
    # T^M - lambda maps to lambda times X times a unit; the linear
    # coefficient is M*lambda nonzero and the constant is zero.
    lambda_value = ring.residue_power(M)
    h_image = [
        lambda_value if k <= M and comb(M, k) % 2 else 0
        for k in range(jet)
    ]
    h_image[0] ^= lambda_value
    assert h_image[0] == 0 and h_image[1] == lambda_value != 0


def orbit_fixtures():
    fixtures = [
        # m, fixed f, closed orbit size, sharp geometric return
        (2, 2, 3, 2),
        (3, 2, 9, 2),
        (3, 6, 3, 6),
        (4, 2, 27, 2),
        (4, 6, 9, 6),
        (4, 18, 3, 18),
    ]
    for m, f, M, r in fixtures:
        field = Cyclotomic(m, 2)
        field.validate_closed_field()
        for width in (1, 2):
            verify_residue_width_basis(field, f, M, width)

        for q in (4, 8, 16):
            ring = Cyclotomic(m, q)
            assert ring.root_power(M * pow(2, r, ring.order)) == ring.root_power(M)
            for t in range(1, r):
                wrong_label = ring.sub(
                    ring.root_power(M * pow(2, t, ring.order)), ring.root_power(M)
                )
                assert any(x % 2 for x in wrong_label)
            root_exponents = {
                pow(2, f*i, ring.order) for i in range(M)
            }
            assert root_exponents == {pow(2, r*i, ring.order) for i in range(M)}
            assert len({ring.root_power(i) for i in root_exponents}) == M
            assert ring.trace_root_power(0, f, M) == ring.scaled_one(M)
            assert all(ring.trace_root_power(i, f, M) == ring.zero for i in range(1, M))
            # The actual independent plus-sign unit xi and minus-sign zero
            # pass a trace test but have distinct common residues modulo 2.
            assert M > 1 and ring.trace_root_power(1, f, M) == ring.zero
            assert any(a % 2 for a in ring.root_power(1))

        # Fixing a base of degree f does not change the actual literal
        # F,G at height m+1 in the chosen examples.
        modulus = 256
        a = hensel_center(m+1, 8)
        b = hensel_center(m, 8)
        assert pow(a, 3**m, modulus) == hensel_center(1, 8)
        assert pow(b, 3**m, modulus) == 3
        assert (b-a) % 16 == 8
        scale = 2**r
        for center in (a, b):
            coefficient = pow(pow(center, -1, modulus), scale-1, modulus)
            assert coefficient * pow(center, scale, modulus) % modulus == center
            assert coefficient * scale * pow(center, scale-1, modulus) % modulus == scale % modulus
        assert (scale-1) % 2 == 1  # Same minimal repair at the internal return.
    print("Six actual order-9/27/81 fixed fields: exact widths, traces, returns and slopes.")


def span(generators, modulus):
    seen = {(0,) * len(generators[0])}
    for v in generators:
        multiples = {tuple(i*a % modulus for a in v) for i in range(modulus)}
        seen = {tuple((a+b) % modulus for a, b in zip(x, y))
                for x, y in product(seen, multiples)}
    return seen


def width_charge():
    # Test the original CP-362 relation map on one literal coefficient basis
    # direction; all orbit coefficients are free repetitions of this map.
    mod = 32
    relations = span([(8, 2), (0, 8)], mod)
    remaining = set(product(range(mod), repeat=2))
    basis = []
    while remaining:
        a = min(remaining)
        basis.append(a)
        remaining -= {tuple((x+y) % mod for x, y in zip(a, b)) for b in relations}
    # The sign-stage presentation has coefficient ring Z/4, no promoted
    # sign quotient. It is generated by c of order 4 and x of order 2.
    sign_charge = {(c, x) for c in range(4) for x in range(2)}
    exact_images = []
    for n in range(1, 7):
        multiple = 2**n
        integral_annihilator = {
            (c, x) for c, x in basis
            if (multiple*c % mod, multiple*x % mod) in relations
        }
        before_sign = {c % 4 for c, _ in integral_annihilator}
        after_sign = {
            c for c, x in sign_charge
            if multiple*c % 4 == 0 and multiple*x % 2 == 0
        }
        exact_images.append((before_sign, after_sign))
        if n == 3:
            assert {c % 8 for c, _ in integral_annihilator} == {0, 4}
            assert {(c % 4, x % 2) for c, x in integral_annihilator} == {(0, 0), (0, 1)}
    assert exact_images == [
        ({0}, {0, 2}),
        ({0}, set(range(4))),
        ({0}, set(range(4))),
        ({0, 2}, set(range(4))),
        (set(range(4)), set(range(4))),
        (set(range(4)), set(range(4))),
    ]
    print("Original integral/actual mod-4 sign images verified at charged depths 1..6.")


if __name__ == "__main__":
    exponent_controls()
    orbit_fixtures()
    width_charge()
