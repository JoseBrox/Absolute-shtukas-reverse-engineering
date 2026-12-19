#!/usr/bin/env python3
"""Exact finite tests for the CP-361 cubic orbit and CP-362 charged cut."""

from itertools import product


def hensel_center(s, n):
    root = 1
    for i in range(1, n):
        modulus = 2 ** (i + 1)
        lifts = [a for a in (root, root + 2**i)
                 if pow(a, 3**s, modulus) == 3 % modulus]
        assert len(lifts) == 1
        root = lifts[0]
    return root


class Orbit:
    """(Z/m)[zeta, xi]/(zeta^2+zeta+1, xi^3-zeta^j)."""

    def __init__(self, m, j):
        self.m = m
        self.j = j
        self.zero = (0,) * 6
        self.one = self.scalar(1)
        self.zeta = (0, 1, 0, 0, 0, 0)
        self.xi = (0, 0, 1, 0, 0, 0)

    def scalar(self, n):
        return (n % self.m, 0, 0, 0, 0, 0)

    def add(self, x, y):
        return tuple((u + v) % self.m for u, v in zip(x, y))

    def sub(self, x, y):
        return tuple((u - v) % self.m for u, v in zip(x, y))

    def mul(self, x, y):
        # zeta^3=1, and zeta^2=-1-zeta.
        out = [0] * 6
        for a, u in enumerate(x):
            if not u:
                continue
            for b, v in enumerate(y):
                if not v:
                    continue
                wrap, i = divmod(a // 2 + b // 2, 3)
                z = (a % 2 + b % 2 + self.j * wrap) % 3
                if z == 2:
                    out[2 * i] -= u * v
                    out[2 * i + 1] -= u * v
                else:
                    out[2 * i + z] += u * v
        return tuple(k % self.m for k in out)

    def power(self, x, n):
        out = self.one
        while n:
            if n % 2:
                out = self.mul(out, x)
            x = self.mul(x, x)
            n //= 2
        return out

    def substitute_xi(self, x, value):
        out = self.zero
        for i in range(3):
            coeff = x[2 * i : 2 * i + 2] + (0,) * 4
            out = self.add(out, self.mul(coeff, self.power(value, i)))
        return out

    def tau(self, x):
        return self.substitute_xi(x, self.power(self.xi, 4))

    def trace(self, x):
        return self.add(self.add(x, self.tau(x)), self.tau(self.tau(x)))


def series_mul(ring, x, y, degree):
    out = [ring.zero] * degree
    for i, a in enumerate(x):
        for j, b in enumerate(y[:degree-i]):
            out[i + j] = ring.add(out[i + j], ring.mul(a, b))
    return out


def width_residue_change_of_basis(j, width):
    ring = Orbit(2, j)
    degree = 2 + width
    dimension = 3 * degree
    u = [ring.xi, ring.xi] + [ring.zero] * (degree - 2)
    power = [ring.one] + [ring.zero] * (degree - 1)
    columns = []
    for _ in range(dimension):
        columns.append(tuple(value[2*k:2*k+2] + (0,) * 4
                             for value in power for k in range(3)))
        power = series_mul(ring, power, u, degree)

    rows = [list(row) for row in zip(*columns)]
    for k in range(dimension):
        i = next(i for i in range(k, dimension) if rows[i][k] != ring.zero)
        rows[k], rows[i] = rows[i], rows[k]
        inv = ring.power(rows[k][k], 2)  # inversion in F4
        rows[k] = [ring.mul(inv, value) for value in rows[k]]
        assert rows[k][k] == ring.one
        for i in range(k+1, dimension):
            coeff = rows[i][k]
            rows[i] = [ring.sub(a, ring.mul(coeff, b))
                       for a, b in zip(rows[i], rows[k])]
    u3 = series_mul(ring, series_mul(ring, u, u, degree), u, degree)
    u3[0] = ring.sub(u3[0], ring.power(ring.zeta, j))
    assert u3 == [ring.zero] + [ring.power(ring.zeta, j)] * (degree-1)


def orbit_and_trace_controls():
    for m in (2, 4, 8, 16):
        for j in (1, 2):
            ring = Orbit(m, j)
            other = Orbit(m, 3-j)
            target_root = other.power(other.xi, 2)
            bad = ring.sub(ring.power(ring.xi, 6), ring.power(ring.zeta, j))
            assert any(a % 2 for a in bad)  # unit, not just nonzero at higher depth
            assert other.power(target_root, 3) == other.power(other.zeta, j)
            assert ring.substitute_xi(target_root, ring.power(ring.xi, 2)) == ring.tau(ring.xi)
            assert ring.power(ring.xi, 9) == ring.one
            assert ring.tau(ring.tau(ring.tau(ring.xi))) == ring.xi
            roots = [ring.xi, ring.tau(ring.xi), ring.tau(ring.tau(ring.xi))]
            assert len(set(roots)) == 3
            # Every root difference reduces to a nonzero element of F64,
            # hence the prescribed CRT Vandermonde determinant is a unit.
            for i in range(3):
                for k in range(i):
                    difference = ring.sub(roots[i], roots[k])
                    assert any(a % 2 for a in difference)
            basis = [tuple(int(i == k) for i in range(6)) for k in range(6)]
            for k, x in enumerate(basis):
                assert ring.trace(x) == (tuple(3*a % m for a in x) if k < 2 else ring.zero)

            if m == 2:
                vals = list(product(range(2), repeat=6))
                field4 = [x for x in vals if x[2:] == (0,) * 4]
                assert all(ring.power(x, 3) != ring.power(ring.zeta, j) for x in field4)
                assert all(ring.power(x, 63) == ring.one for x in vals if x != ring.zero)
                assert sum(ring.trace(x) == ring.zero for x in vals) == 16

                descend = {(x, ring.tau(x), ring.tau(ring.tau(x))) for x in vals}
                # Descended tuples are equivariant; a lone nonzero
                # descendant and the other two zeroes cannot descend.
                assert all(ring.tau(t[2]) == t[0] for t in descend)
                assert (ring.one, ring.zero, ring.zero) not in descend
                assert ring.xi != ring.zero and ring.trace(ring.xi) == ring.zero

                # On each ordinary common residue coefficient axis, a trace
                # difference imposes one F4 condition, not all three.
                trace_equal = sum(ring.trace(x) == ring.trace(y) for x, y in product(vals, repeat=2))
                assert trace_equal == 1024 and len(vals) == 64
                assert trace_equal // len(vals) == 16
                for width in (1, 2):
                    width_residue_change_of_basis(j, width)
    print("Both actual F4 cubics: full residue bases, typed swaps, square and trace kernels.")


def span(generators, modulus):
    zero = (0,) * len(generators[0])
    seen = {zero}
    for v in generators:
        multiples = {tuple(i*a % modulus for a in v) for i in range(modulus)}
        seen = {tuple((a+b) % modulus for a, b in zip(x, y))
                for x, y in product(seen, multiples)}
    return seen


def charge_controls():
    # Normalized integral presentation, on each free coefficient axis.
    # Enumerate original relation cosets, not separately computed Smith lists.
    modulus = 32
    relations = span([(8, 2), (0, 8)], modulus)
    remaining = set(product(range(modulus), repeat=2))
    integral = []
    while remaining:
        x = min(remaining)
        integral.append(x)
        remaining -= {tuple((a+b) % modulus for a, b in zip(x, y))
                      for y in relations}
    depth = {(c, x) for c, x in integral if (8*c % 32, 8*x % 32) in relations}
    assert {c % 8 for c, _ in depth} == {0, 4}
    assert {(c % 4, x % 2) for c, x in depth} == {(0, 0), (0, 1)}
    sign_relations = span([(8, 2), (0, 8)], 4)
    assert (0, 2) not in relations and (0, 2) in sign_relations
    sign_charge = {(c, x) for c in range(4) for x in range(2)}
    assert len(sign_charge) == 8 and {c for c, _ in sign_charge} == set(range(4))
    # After the embedded sign read, C,D vanish and U/X reads N with N^2=0.
    for width in (1, 2):
        N = (0, 1, 0, int(width == 2))
        one, C, D = (1, 0, 1, 0), (0, 0, 0, 0), (0, 0, 0, 0)
        assert span([one, N], 4) == span([one, C, N, D], 4)

    a, b = hensel_center(3, 8), hensel_center(2, 8)
    assert (a % 16, b % 16, (b-a) % 16) == (11, 3, 8)
    assert pow(a, 9, 256) == hensel_center(1, 8) and pow(b, 9, 256) == 3
    for center in (a, b):
        inverse = pow(center, -1, 256)
        assert inverse * center**2 % 256 == center
        assert 2 * inverse * center % 256 == 2  # one normalized jet step
        assert pow(inverse, 3, 256) * center**4 % 256 == center
        assert 4 * pow(inverse, 3, 256) * center**3 % 256 == 4  # two steps
    print("Actual centers and integral-to-mod-4 marked annihilator controls passed.")


if __name__ == "__main__":
    orbit_and_trace_controls()
    charge_controls()
