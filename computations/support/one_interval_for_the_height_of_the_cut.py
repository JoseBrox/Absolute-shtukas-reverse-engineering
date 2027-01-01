#!/usr/bin/env python3
"""AP-007.34x8j30. Exact finite checks with Python 3.11+, standard library.

These check algebra, counts and finite laws. They are not verifications of
the arithmetic cone, the product inequality or a bound on the supremum.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
from math import ceil, comb

counts = Counter()


def rank(rows):
    a = [list(map(Q, row)) for row in rows]
    n = 0
    for j in range(len(a[0])):
        k = next((i for i in range(n, len(a)) if a[i][j]), None)
        if k is None:
            continue
        a[k], a[n] = a[n], a[k]
        for i in range(n+1, len(a)):
            c = a[i][j]/a[n][j]
            a[i] = [x-c*y for x, y in zip(a[i], a[n])]
        n += 1
    return n


def intersection(l, m, line):
    assert rank(l+m) == len(line)
    assert rank(l)+rank(m) == len(line)+1
    assert rank(l+[line]) == rank(l) and rank(m+[line]) == rank(m)
    assert any(line)
    counts["incidences"] += 1


def incidence():
    e1, e2, e3 = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    intersection([(1, 0, 1), (0, 1, 1)], [e1, e2], (1, -1, 0))
    slopes = [Q(n, d) for d in (1, 3) for n in range(-4, 5)]
    for s, t in product(slopes, repeat=2):
        intersection([(1, s, 0), (0, 1, t)], [e1, e3], (1, 0, -s*t))
        intersection([(1, s, 0), e3], [(1, 0, 1), e2], (1, s, 1))
        intersection([(1, s, 1), (0, -t, 1)], [e1, e2], (1, s+t, 0))
        intersection([(1, s, 0, 0), (0, 0, 1, t)],
                     [(1, 0, t, 0), (0, 1, 0, 0), (0, 0, 0, 1)],
                     (1, s, t, t*t))


def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))


def couple(law, side):
    """Check all atoms including the zero difference and unused mixture."""
    zero = (0,)*len(next(iter(law)))
    assert sum(law.values()) == 1
    assert all(law[v] == law[sub(zero, v)] for v in law)
    cube = set(product(range(side), repeat=len(zero)))
    joint = Counter()
    left = Q(1)
    for v in law:
        if v <= zero:
            continue
        assert sum(map(abs, v)) <= side*law[zero]
        perm = {}
        for a in cube:
            if sub(a, v) in cube:
                continue
            x = a
            while x in cube:
                y = sub(x, sub(zero, v))
                if y in cube:
                    perm[x], perm[y] = y, x
                else:
                    perm[x] = x
                x = sub(y, sub(zero, v))
        assert set(perm) == set(perm.values()) == cube
        assert all(perm[perm[x]] == x for x in cube)
        m = Q(sum(x != perm[x] for x in cube), len(cube))
        assert m >= 1-law[zero]
        weight = 2*law[v]/m
        for a in cube:
            joint[a, perm[a]] += weight/len(cube)
        left -= weight
    assert left >= 0
    for a in cube:
        joint[a, a] += left/len(cube)
    first, second, difference = Counter(), Counter(), Counter()
    for (a, b), weight in joint.items():
        first[a] += weight
        second[b] += weight
        difference[sub(a, b)] += weight
    assert first == second and set(first.values()) == {Q(1, len(cube))}
    assert difference == law
    counts["couplings"] += 1
    counts["pairs in couplings"] += len(joint)


def all_couplings():
    couple({(0,): Q(1)}, 3)
    for dim in (1, 2, 3):
        zero = (0,)*dim
        for v in product((-1, 0, 1), repeat=dim):
            if v > zero:
                couple({zero: Q(1, 2), v: Q(1, 4), sub(zero, v): Q(1, 4)},
                       2*sum(map(abs, v)))
        alphabet = list(product((0, 1), repeat=dim))
        for weights in [[1]*len(alphabet), list(range(1, len(alphabet)+1))]:
            out = Counter()
            for (x, a), (y, b) in product(zip(alphabet, weights), repeat=2):
                out[sub(x, y)] += Q(a*b, sum(weights)**2)
            couple(out, ceil(dim/out[zero]))
    # The shifted letters used in the proof are *not* independent.
    pairs = Counter((x+3*a, y+3*(1-a)) for a in range(2)
                    for x, y in product(range(3), repeat=2))
    assert len(pairs) == 18 and len(set(a for a, _ in pairs)) == 6
    assert len(set(b for _, b in pairs)) == 6


def taylor_matrix(g, h):
    """Work over Q[T]/g exactly, using the ordinary polynomial coordinates."""
    d = len(g)-1
    r = d+h-2
    zero, one = (0,)*d, (1,)+(0,)*(d-1)

    def add(a, b):
        return tuple(x+y for x, y in zip(a, b))

    def scale(u, x):
        return tuple(u*a for a in x)

    def mul(a, b):
        v = [0]*(2*d-1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                v[i+j] += x*y
        for n in range(2*d-2, d-1, -1):
            for i, c in enumerate(g):
                v[i+n-d] -= c*v[n]
        return tuple(v[:d])

    beta = (0, 1)+(0,)*(d-2)
    powers = [one]
    for _ in range(max(d, r)):
        powers.append(mul(powers[-1], beta))
    dg = zero
    for i, c in enumerate(g[1:]):
        dg = add(dg, scale((i+1)*c, powers[i]))
    assert dg != zero

    # Columns 1,T,...,T^(d-1),g(T),Tg(T),...
    columns = [[int(i == j) if j < d else
                g[i-j+d] if j-d <= i <= j else 0
                for i in range(r+1)] for j in range(r+1)]
    for j, col in enumerate(columns):
        assert col[j] == 1 and not any(col[j+1:])

    def jet(col, l):
        out = zero
        for k in range(l, r+1):
            out = add(out, scale(col[k]*comb(k, l), powers[k-l]))
        return out

    assert [jet(col, 0) for col in columns] == powers[:d]+[zero]*(h-1)
    mat = [[jet(col, l) for col in columns[d:]] for l in range(1, h)]
    det = zero
    for idx in permutations(range(h-1)):
        inv = sum(a > b for j, a in enumerate(idx) for b in idx[j+1:])
        term = scale((-1)**inv, one)
        for i, j in enumerate(idx):
            term = mul(term, mat[i][j])
        det = add(det, term)
    expected = one
    for _ in range(h-1):
        expected = mul(expected, dg)
    assert det == expected and det != zero
    counts["Taylor determinants"] += 1


def masks():
    """Test endpoint conventions, including both ends of all periods."""
    for n in (1, 2, 3, 5, 9, 16, 25):
        breaks = {Q(1), Q(2), Q(5), Q(10)}
        periods = [[]]
        for h in range(1, n+1):
            a = [(Q(2*h, k), Q(10*h, k)) for k in range(h+1, 2*h+1)]
            periods.append(a)
            for s, t in a:
                breaks.update([s, t])
        edges = sorted(breaks)
        tests = breaks | {(x+y)/2 for x, y in zip(edges, edges[1:])}
        for x in tests:
            f = [sum(a < x <= b for a, b in p) for p in periods]
            for h in range(1, n+1):
                assert f[h]-f[h-1] in (0, 1)
                assert f[h] == (2*h-(2*h)//x if x <= 2 else
                                h if x <= 5 else (10*h)//x-h)
                counts["period counts"] += 1
            by_level = [0]+[34*n-2*i for i in range(1, n+1)]+[0]
            for j in range(f[-1]):
                first = next(i for i, y in enumerate(f) if y > j)
                val = by_level[first]
                assert val == 32*n+2*sum(j < y for y in f[1:-1])
                for i in range(1, n+1):
                    a = max(0, val-by_level[i+1])
                    delta = by_level[i]-by_level[i+1]
                    assert min(a, delta) == delta*(j < f[i])
                    assert a <= delta or j < f[i-1]
                    counts["two cuts"] += 1
        for l in range(34*n):
            p = [0]+[max(0, 34*n-l-2*i) for i in range(1, n+1)]+[0]
            for i in range(1, n+1):
                assert p[i] >= p[i+1] and p[i] == max(0, 32*n-l+2*(n-i))
                counts["prefix coefficients"] += 1

    # All possible changes by 0 or 1 up to depth 10, including gaps.
    for h in range(1, 11):
        for increases in product((0, 1), repeat=h):
            f = [sum(increases[:h-i]) for i in range(h+1)]
            for omega in (2, 5, 10):
                for d in (2, 3, 6):
                    r, m = d+h-2, 2*(d+h-2)*omega
                    above = [[max(0, l*omega*(j < f[0]) +
                                  m*(l < h and j < f[l])-r*omega)
                              for j in range(h)] for l in range(r+1)]
                    assert above[0] == [(m-r*omega)*(j < f[0]) for j in range(h)]
                    assert all(not any(row) for row in above[h:])
                    for row in above:
                        assert row == sorted(row, reverse=True)
                    counts["Taylor profiles"] += 1

    for n in range(1, 101):
        cap = max(3*n-1, 4*n-4)
        used = []
        for h in range(1, n+1):
            total = (n if h < n else 0)+3*h-1
            assert n <= total <= cap and h <= 3*h-1
            used.append(total)
            counts["digit partitions"] += 1
        assert max(used) == cap


def square(side):
    assert side % 2 == 1
    return product(range(-(side//2), side//2+1), repeat=2)


def gaussian():
    """Choose actual shortest representatives by rounding in a rotated square."""
    for n in (1, 2, 3):
        q = 5**n
        a, b = 1, 0
        for _ in range(n):
            a, b = 2*a-b, a+2*b
        assert a*a+b*b == q

        def rep(x, y, width):
            div = q*width
            u = (a*x+b*y+div//2)//div
            v = (a*y-b*x+div//2)//div
            return x-width*(a*u-b*v), y-width*(a*v+b*u)

        small = {rep(j, 0, 1) for j in range(q)}
        assert len(small) == q
        for x, y in small:
            assert 2*abs(x*a+y*b) < q
            assert 2*abs(y*a-x*b) < q
        # The whole rotated square for pi^n 5^n is inside this rational box.
        limit = (abs(a)+abs(b))*q//2
        span = range(-limit, limit+1)
        total = 0
        for x, y in product(span, repeat=2):
            if rep(x, y, q) != (x, y):
                continue
            u, v = rep(x, y, 1)
            assert (u, v) in small
            m, s = divmod(a*(x-u)+b*(y-v), q)
            l, t = divmod(a*(y-v)-b*(x-u), q)
            assert s == t == 0 and max(abs(m), abs(l)) <= q//2
            assert (x, y) == (u+a*m-b*l, v+a*l+b*m)
            # Reconstruction proves injectivity, so the count suffices.
            total += 1
        assert total == q**3
        counts["Gaussian representatives"] += total
        for h in range(1, n+1):
            z = 5**h

            def centered(x):
                return (x+z//2) % z-z//2

            split = {(centered(x), centered(y), (x-centered(x))//z,
                      (y-centered(y))//z) for x, y in square(q)}
            assert split == {lo+hi for lo in square(z) for hi in square(q//z)}
            counts["centered block splittings"] += 1


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions by running Python without -O.")
    incidence()
    all_couplings()
    masks()
    for g in [[-2]+[0]*(d-1)+[1] for d in range(2, 7)]+[[1, 0, 1], [-1, -1, 0, 1]]:
        for h in range(1, 8):
            taylor_matrix(g, h)
    gaussian()
    for what, count in counts.items():
        print(f"{what}: {count:,}")
    print("All checks passed.")


if __name__ == "__main__":
    main()
