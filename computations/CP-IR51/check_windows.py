"""Small exact checks of ERH Lemmas 19.1–19.4, using only the Python standard library.

Matrices act on column vectors.  Clocks and window endpoints are integral.
The first code path factors squarefree series by an ordered degree recursion.
A separate implementation uses the one-cut fast recurrence and color counts.
The checks exercise cancellation with repeated letters and after splitting a slot
into generally noncommuting pieces, and the bit identity for idempotent M.
"""

from itertools import product
from math import comb
from random import Random

rng = Random(538219)
times = (-9, -1, 0, 3, 5)
R = range(len(times))
zero = tuple(tuple(0 for _ in R) for _ in R)
one = tuple(tuple(int(i == j) for j in R) for i in R)


def add(*xs):
    return tuple(tuple(sum(x[i][j] for x in xs) for j in R) for i in R)


def scale(s, x):
    return tuple(tuple(s * a for a in row) for row in x)


def mul(x, y):
    return tuple(tuple(sum(x[i][k] * y[k][j] for k in R) for j in R) for i in R)


def select(x, test):
    return tuple(tuple(x[i][j] if test(times[i] - times[j]) else 0 for j in R) for i in R)


def matrix_product(xs):
    a = one
    for x in xs:
        a = mul(a, x)
    return a


def split_multiplication(f, g, b):
    # Coefficient in f g with index set b. Missing coefficients are zero.
    total = zero
    u = b
    while True:
        if u in f and (b ^ u) in g:
            total = add(total, mul(f[u], g[b ^ u]))
        if not u:
            break
        u = (u - 1) & b
    return total


def direct(letters, a, b):
    """Three-interval factorization. The inputs may be noncommuting."""
    n = len(letters)
    e = {m: matrix_product(x for i, x in enumerate(letters) if (m >> i) & 1)
         for m in range(1 << n)}
    high, mid, low, pair, w = ({0: one} for _ in range(5))
    for mask in range(1, 1 << n):
        j = mask.bit_count()
        pair[mask] = split_multiplication(high, mid, mask)
        rem = add(e[mask], scale(-1, split_multiplication(pair, low, mask)))
        high[mask] = select(rem, lambda s: s >= b * j)
        mid[mask] = select(rem, lambda s: a * j <= s < b * j)
        low[mask] = select(rem, lambda s: s < a * j)
        pair[mask] = add(pair[mask], high[mask], mid[mask])
        w[mask] = scale(-1, split_multiplication(mid, w, mask))
        assert w[mask] == select(w[mask], lambda s: a * j <= s < b * j)
    return low, w


def colored(letters, target, a, b):
    """One-cut fast recursion with grouped colors, for commuting inputs."""
    indices = sorted(product(*(range(d + 1) for d in target)), key=sum)
    empty = indices[0]
    e = {eta: matrix_product(x for x, j in zip(letters, eta) for _ in range(j))
         for eta in indices}

    def split(eta):
        for rho in product(*(range(d + 1) for d in eta)):
            sigma = tuple(d - r for d, r in zip(eta, rho))
            weight = 1
            for d, r in zip(eta, rho):
                weight *= comb(d, r)
            yield rho, sigma, weight

    def fast(t):
        f, inv = {empty: one}, {empty: one}
        for eta in indices[1:]:
            ft = add(*(scale((-1) ** (sum(rho) + 1) * w, mul(e[rho], f[sigma]))
                       for rho, sigma, w in split(eta) if rho != empty))
            f[eta] = select(ft, lambda s: s >= t * sum(eta))
            inv[eta] = add(*(scale(-w, mul(f[rho], inv[sigma]))
                             for rho, sigma, w in split(eta) if rho != empty))
        return f, inv

    wf = fast(a)[1]
    hf = fast(b)[0]
    return add(*(scale(w, mul(wf[rho], hf[sigma])) for rho, sigma, w in split(target)))


def diagonal(vals):
    return tuple(tuple(vals[i] if i == j else 0 for j in R) for i in R)


def conjugating_pair():
    l, linv = one, one
    for _ in range(12):
        i, j = rng.sample(list(R), 2)
        e = tuple(tuple(int(r == i and c == j) for c in R) for r in R)
        s = rng.choice((-2, -1, 1, 2))
        l = mul(l, add(one, scale(s, e)))
        linv = mul(add(one, scale(-s, e)), linv)
    assert mul(l, linv) == one
    return l, linv


def test():
    count = sides = nonzero = bit_count = noncomm = 0
    for _ in range(7):
        l, linv = conjugating_pair()
        conj = lambda x: mul(mul(l, x), linv)
        m = conj(diagonal((0, 1, 0, 1, 1)))
        assert mul(m, m) == m
        x, y = (conj(diagonal([rng.randrange(-5, 6) for i in R])) for _ in range(2))
        for a, b, target in [(-2, 1, (1, 2)), (1, 3, (2, 2)), (-1, 5, (2, 2)), (0, 4, (1, 3))]:
            i, j = target
            letters = [x] * i + [y] * j
            last = (1 << len(letters)) - 1
            direct_w = direct(letters, a, b)[1][last]
            assert direct_w == colored([x, y], target, a, b)
            count += 1
            nonzero += direct_w != zero
            for first in (x, y):
                others = list(letters)
                others.remove(first)
                for side in ('upper', 'lower'):
                    part = select(first, (lambda s: s >= b) if side == 'upper' else (lambda s: s < a))
                    rest = add(first, scale(-1, part))
                    noncomm += mul(part, others[0]) != mul(others[0], part)
                    order = (lambda r: [r] + others) if side == 'upper' else (lambda r: others + [r])
                    assert direct(order(part), a, b)[1][last] == zero
                    assert direct(order(rest), a, b)[1][last] == direct_w
                    sides += 1
        for k in (2, 3):
            n = 2 * k - 1
            a = [sum(comb(n, u) * comb(n - u, d - u) * (-1) ** (d - u) for u in range(k, d + 1))
                 for d in range(n + 1)]
            for v in (1, 2, 4):
                low, w = direct([m] * n, v, 1000)
                recovered = zero
                for d in range(1, n + 1):
                    mask = (1 << d) - 1
                    f = add(scale(-a[d], one), scale((1 + (-1) ** d) * a[d], m))
                    recovered = add(recovered, scale(a[d], low[mask]), mul(w[mask], f))
                assert recovered == m
                bit_count += 1
    print(f'{count} grouped recurrences, {nonzero} nonzero outputs')
    print(f'{sides} one-slot cancellations, {noncomm} selected parts failing to commute with another letter')
    print(f'{bit_count} bit identities')


if __name__ == '__main__':
    test()
