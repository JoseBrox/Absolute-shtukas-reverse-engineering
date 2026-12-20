"""Exact replay of the integral two-generator encoding, AP-006.12c.

Use genuinely noncommuting data and test all columns over Z.  In particular
the polynomial identities checked here survive mod 2, mod 3 and all depths.
"""
from collections import defaultdict


DATA = (((0, 1), (0, 0)), ((1, 0), (1, 0)), ((0, 1), (-1, 1)))
START = 16


def minus(x, y):
    out = defaultdict(int, x)
    for k, v in y.items():
        out[k] -= v
    return {k: v for k, v in out.items() if v}


def power(op, n, x):
    for _ in range(n):
        x = op(x)
    return x


def test(count, prime, other):
    assert prime >= count+2 and prime != other
    length = 32*prime
    shifts = {START: None, START+4: None}
    for i, data in enumerate(DATA[:count], 1):
        shifts[START*(i+1)] = data

    def u(x):
        out = defaultdict(int)
        for (r, j, b), z in x.items():
            if r < 2:
                out[r, (-j-r) % length, b] += z
                continue
            out[r, j, b] += -z if j % 2 else z
            k = min(j, length-j)
            if k not in shifts:
                continue
            target = j+1 if j == k else j-1
            if shifts[k] is None:
                out[r, target, b] += z
            else:
                for a, row in enumerate(shifts[k]):
                    out[r, target, a] += z*row[b]
        return {k: v for k, v in out.items() if v}

    def v(x):
        return {((r-1) % 3, j, b): z for (r,j,b),z in x.items()}

    def b(x):
        return v(u(v(v(x))))

    def c(x):
        return v(v(u(v(x))))

    def f(x):
        return u(b(x))

    def g(x):
        return b(u(x))

    def delta(x):
        return minus(g(c(x)), f(c(g(g(x)))))

    def selector(x):
        return minus({}, delta(power(g, 6, delta(power(f, 6, x)))))

    def corner(x):
        h = selector(x)
        if not h:
            return {}
        h = selector(g(minus(b(c(b(c(h)))), h)))
        return minus({}, selector(minus(f(f(h)), h)))

    for r in range(3):
        for j in range(length):
            for i in range(2):
                x = {(r, j, i): 1}
                assert u(u(x)) == v(v(v(x))) == x
                e = corner(x)
                assert e == (x if (r,j) == (0,START) else {})
                if not e:
                    continue
                assert corner(power(f, length, e)) == e
                assert corner(power(f, 32*other, e)) == {}
                for k, data in enumerate(DATA[:count], 1):
                    h = power(f, START*k, e)
                    h = corner(power(g, START*k, delta(h)))
                    assert h == {(0,START,a): row[i] for a,row in enumerate(data) if row[i]}
    print("Verified", 6*length, "basis vectors with", count, "named operations.")


if __name__ == "__main__":
    test(1, 3, 5)
    test(3, 5, 3)
