#!/usr/bin/env python3
"""Replay BRIDGE-001's marked middle comparison at q=1+e in F3[e]/e^h."""

from functools import lru_cache, reduce
from itertools import product
from math import comb


def replay(h):
    # Ring coefficients are tuples in the ordered basis 1,e,...,e^(h-1).
    def mon(c, j=0):
        return tuple(c % 3 if k == j else 0 for k in range(h))

    def plus(a, b):
        return tuple((x + y) % 3 for x, y in zip(a, b))

    def times(a, b):
        return tuple(sum(a[i] * b[j-i] for i in range(j+1)) % 3 for j in range(h))

    def relation(n, d):
        """Ascending coefficients of prod_i(X-((1+e)^(d*i)-1))."""
        f = [mon(1)]
        for i in range(n):
            minus_root = tuple((-comb(d*i, j)) % 3 if j else 0 for j in range(h))
            f = [plus(times(minus_root, x), y)
                 for x, y in zip(f + [mon(0)], [mon(0)] + f)]
        return f

    class Chart:
        def __init__(self, *factors):
            self.dims = tuple(n for n, _ in factors)
            self.poly = tuple(relation(n, d) for n, d in factors)
            self.basis = tuple(product(*(range(n) for n in self.dims)))
            self.index = {e: k for k, e in enumerate(self.basis)}
            self.zero = (mon(0),) * len(self.basis)
            self.one = (mon(1),) + self.zero[1:]

        @staticmethod
        def add(a, b):
            return tuple(map(plus, a, b))

        @staticmethod
        def scale(c, a):
            return tuple(times(c, x) for x in a)

        @lru_cache(None)
        def term(self, e):
            for i, n in enumerate(self.dims):
                if e[i] >= n:
                    # Monic reduction in the i-th named tensor factor.
                    return reduce(self.add, (
                        self.scale(times(mon(-1), self.poly[i][j]),
                                   self.term(e[:i] + (e[i]-n+j,) + e[i+1:]))
                        for j in range(n)), self.zero)
            r = list(self.zero)
            r[self.index[e]] = mon(1)
            return tuple(r)

        def var(self, i):
            return self.term(tuple(int(i == j) for j in range(len(self.dims))))

        def mul(self, a, b):
            out = self.zero
            for x, u in zip(a, self.basis):
                if not any(x):
                    continue
                for y, v in zip(b, self.basis):
                    if any(y):
                        out = self.add(out, self.scale(
                            times(x, y), self.term(tuple(i+j for i, j in zip(u, v)))))
            return out

        def star(self, a, b):
            # (1+a)(1+b)-1 in shifted variables.
            return self.add(self.add(a, b), self.mul(a, b))

        def powers(self, x, n):
            a = self.one
            for _ in range(n):
                yield a
                a = self.mul(a, x)

        def evaluate(self, f, x):
            return reduce(self.add, (self.scale(c, v)
                                     for c, v in zip(f, self.powers(x, len(f)))), self.zero)

        def substitute(self, values, basis, images):
            tables = [list(self.powers(x, 1 + max(e[i] for e in basis)))
                      for i, x in enumerate(images)]
            return reduce(self.add, (self.scale(c, reduce(self.mul,
                          (table[j] for table, j in zip(tables, e)), self.one))
                          for c, e in zip(values, basis)), self.zero)

    # Each factor is (number of marked powers, exponent d in A_n(q^d)).
    L, R = Chart((4, 1), (2, 4)), Chart((2, 1), (4, 2))
    T = Chart((2, 1), (2, 2), (2, 4))
    s, t = L.var(0), L.var(1)
    u, sp = R.var(0), R.var(1)          # sp is s' (the right quartic variable).
    a, b, c = (T.var(i) for i in range(3))
    ab, bc = T.star(a, b), T.star(b, c)
    wL, wR, wT = L.star(s, t), R.star(u, sp), T.star(ab, c)
    assert wT == T.star(a, bc)
    assert all(H.evaluate(relation(8, 1), x) == H.zero
               for H, x in ((L, wL), (R, wR), (T, wT)))
    assert T.evaluate(relation(4, 1), ab) == T.zero
    assert T.evaluate(relation(4, 2), bc) == T.zero
    PL, PR, PT = (tuple(H.powers(x, 8)) for H, x in ((L, wL), (R, wR), (T, wT)))
    for l, r, terminal in zip(PL, PR, PT):
        assert T.substitute(l, L.basis, (ab, c)) == terminal
        assert T.substitute(r, R.basis, (a, bc)) == terminal

    # Expand the action on the 8h source basis e^j w^k, then eliminate over F3.
    def columns(H, powers):
        return [tuple(x for v in H.scale(mon(1, j), p) for x in v)
                for p in powers for j in range(h)]

    def rank(cols):
        pivots = {}
        for v in cols:
            for i in range(len(v)):
                x = v[i]
                if not x:
                    continue
                if i not in pivots:
                    pivots[i] = tuple(x*y % 3 for y in v)
                    break
                v = tuple((y-x*z) % 3 for y, z in zip(v, pivots[i]))
        return len(pivots)

    CL, CR = columns(L, PL), columns(R, PR)
    ranks = rank(CL), rank(CR), rank(l+r for l, r in zip(CL, CR))

    if h == 5:
        # f = w^6 + (e^2+e^4)w^4 + e^4 w^2.
        f = [mon(0)] * 7
        f[2], f[4], f[6] = mon(1, 4), plus(mon(1, 2), mon(1, 4)), mon(1)
        assert L.evaluate(f, wL) == L.zero
        assert R.evaluate(f, wR) == R.scale(mon(2, 4), R.term((1, 3)))
        # g = f + e^4 w^4.
        f[4] = plus(f[4], mon(1, 4))
        assert L.evaluate(f, wL) == L.scale(mon(1, 4), L.term((3, 1)))
        assert R.evaluate(f, wR) == R.zero

    return (*ranks, rank(columns(T, PT)))


if __name__ == "__main__":
    expected = [(5, 5, 5, 3), (10, 10, 10, 6), (15, 15, 15, 10), (20, 20, 20, 14), (26, 26, 27, 19), (32, 32, 34, 24)]
    print("depth left right joint terminal")
    for h, row in enumerate(expected, 1):
        actual = replay(h)
        assert actual == row, (h, actual, row)
        print(h, *actual)
    print("monic relations, all terminal powers and both depth-5 witnesses verified")
