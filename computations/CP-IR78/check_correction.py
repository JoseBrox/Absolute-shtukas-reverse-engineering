"""Exact finite checks for IR78. No external packages or floating-point logs."""
from itertools import product
from math import comb, gcd, prod


# R = F_p[h]/h^n, with Witt operations on W_2(R).
class Ring:
    def __init__(self, p):
        self.p = p
        self.n = 4 * p + 1
        self.one = self.lin(1, 0)
        self.zero = self.lin(0, 0)

    def lin(self, x, y):
        return (x % self.p, y % self.p) + (0,) * (self.n - 2)

    def add(self, a, b, scale=1):
        return tuple((x + scale * y) % self.p for x, y in zip(a, b))

    def mul(self, a, b):
        out = [0] * self.n
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b[:self.n - i]):
                    if y:
                        out[i + j] += x * y
        return tuple(x % self.p for x in out)

    def power(self, a, e):
        out = self.one
        while e:
            if e & 1:
                out = self.mul(out, a)
            a = self.mul(a, a)
            e //= 2
        return out

    def inv(self, a):
        # The order of the unit group divides (p-1)*p^a for p^a >= n.
        assert a[0]
        u = 1
        while u < self.n:
            u *= self.p
        b = self.power(a, u * (self.p - 1) - 1)
        assert self.mul(a, b) == self.one
        return b

    def plus(self, x, y):
        a, b = x
        c, d = y
        top = self.add(b, d)
        for i in range(1, self.p):
            term = self.mul(self.power(a, i), self.power(c, self.p - i))
            top = self.add(top, term, -comb(self.p, i) // self.p)
        return self.add(a, c), top

    def times(self, x, y):
        a, b = x
        c, d = y
        return self.mul(a, c), self.add(
            self.mul(self.power(a, self.p), d), self.mul(self.power(c, self.p), b))

    def inverse(self, x):
        a, b = x
        c = self.inv(a)
        y = c, self.add(self.zero, self.mul(b, self.power(c, 2 * self.p)), -1)
        assert self.times(x, y) == (self.one, self.zero)
        return y

    def jac(self, pair):
        (a, b), (c, d) = pair
        return self.add(self.mul(self.power(a, self.p), d),
                        self.mul(self.power(c, self.p), b), -1)


def check_character():
    total = nonzero = failures_if_unscaled = 0
    for p in (3, 5, 7):
        r = Ring(p)
        for k, j in product(range(1, p), range(1, p)):
            x = r.lin(k, j), r.lin(k + j, 1)
            inc = r.lin(0, 1), r.lin(0, 2)
            shifted = r.plus(x, inc)
            gy = r.lin(j, k), r.lin(1, k)
            gz = r.lin(k, j + 1), r.lin(1, k + j)
            ry = x
            rz = r.times(x, x)
            y = shifted, r.times(shifted, shifted)
            z = y[1], r.times(y[1], shifted)

            def scaled(block, g, denom):
                u = r.times(g, r.inverse(denom))
                return tuple(r.times(u, val) for val in block)

            phi = r.mul(r.jac(y), r.jac(z))
            alt = r.mul(r.jac(scaled(y, gy, ry)), r.jac(scaled(z, gz, rz)))
            left = r.mul(r.power(r.mul(gy[0], gz[0]), 2 * p), phi)
            right = r.mul(r.power(r.mul(ry[0], rz[0]), 2 * p), alt)
            assert left == right
            total += 1
            nonzero += left != r.zero
            failures_if_unscaled += left != alt
    assert nonzero and failures_if_unscaled
    print("Witt W2 character with two denominators:", total, "jets,", nonzero,
          "nonzero,", failures_if_unscaled, "fail if denominator powers omitted")


def check_rows():
    count = 0
    for t, x in product((31, 47, 53), range(2, 20)):
        # a=(1,x). Choose one vector per small representative of u.
        rows = []
        for u in range(1, t // 2 + 1):
            v = (u * x + t // 2) % t - t // 2
            assert (v - u * x) % t == 0
            rows.append((max(u, abs(v)), u, v, (v - u * x) // t))
        rows.sort()
        _, u, v, w = rows[0]
        _, l, m, n = next(row for row in rows if row[1] * v != row[2] * u)
        det = u * m - v * l
        for p in (7, 11, 13, 17, 19, 23):
            if det % p == 0:
                continue
            # B(X) = X-x vanishes at x. Some row must give a nonzero common value.
            assert (v - x * u) % p == (w * t) % p
            assert (m - x * l) % p == (n * t) % p
            assert (w * t) % p or (n * t) % p
            count += 1
    print("Vanishing base equation and two independent correction rows:", count)


def check_products():
    cases = 0
    for y, z in product(((2, 3, 5), (21, 14, 35), (4, 8, 24)), repeat=2):
        all_products = [prod(y) * prod(z) // (a * b) for a in y for b in z]
        # Product formula, including content. Compare after exponentiation.
        local_finite = 1
        for a in all_products:
            local_finite = local_finite * a // gcd(local_finite, a)
        assert (min(all_products) * max(y) * max(z)
                == local_finite * gcd(*y) * gcd(*z))
        cases += 1
    print("Every omitted pair and nonprimitive content:", cases)


def check_power_and_split():
    cases = 0
    for s, m, a, b, scale in product(range(2, 7), range(1, 5),
                                     range(2, 7), range(2, 7), (2, 3, 5)):
        jstar = 2 * m * s + 1
        A = s * jstar
        assert min(a * scale * A + A, b * scale * A - A) >= s * jstar
        for K in (11, 97):
            for ly, lz in ((1, K), (K + 1, 1), (K, K + 1)):
                L = A * scale
                D = L * (a * ly + b * lz)
                Dprime = L * ((a - 1) * ly + (b - 1) * lz)
                assert D - Dprime == L * (ly + lz)
                for J in range(1, 11):
                    T = 6 * J + 11
                    for k in range(2 * J + 1):
                        assert T - k - 2 * J >= T - 4 * J
                        assert T - k - 2 * J - J // 2 >= T - 5 * J
                        cases += 1
    print("Denominator, degree and two Taylor cutoffs:", cases)


if __name__ == "__main__":
    check_character()
    check_rows()
    check_products()
    check_power_and_split()
