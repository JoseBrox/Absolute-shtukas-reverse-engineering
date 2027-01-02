"""Exact finite tests for AP-007.34x8j36a, using only the standard library.

Periodic rational arrays check the linear corrections, not Gaussian tails.
All vector differences keep their directed labels even on a periodic grid.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import permutations, product


def add(x, y, sign=1):
    return tuple(a + sign*b for a, b in zip(x, y))


def sub(x, y):
    return add(x, y, -1)


def iid(letter):
    def weight(t):
        x, y, z = t
        return letter[x]*letter[y]*letter[z]
    return {t: weight(t) for t in product(letter, repeat=3)}


def triangle_checks(triples, radius, rounds=4):
    """Use a nonconstant rational vertex law of small relative variation."""
    dim = len(next(iter(triples))[0])
    vertices = list(product(range(-radius, radius+1), repeat=dim))
    def move(x, y):
        return tuple((a+radius) % (2*radius+1)-radius for a in add(x, y))
    def score(f, x):
        return sum(a*b for a, b in zip(f, x))
    def peak(r):
        return max(abs(r[f])/q[f] for f in vertices)
    def marginals(a):
        u, v = Counter(), Counter()
        for (f, d), m in a.items():
            u[f] += m
            v[d] += m
            assert a[move(f, sub(zero, d)), sub(zero, d)] == m
        return u, v

    zero = (0,)*dim
    pairs = list(permutations(range(3), 2))
    jumps = []
    assert sum(triples.values()) == 1
    for i, j in pairs:
        law = Counter()
        for t, m in triples.items():
            law[sub(t[i], t[j])] += m
        jumps.append(law)
    p = jumps[0]
    assert all(law == p for law in jumps)
    raw = {f: 20000+(score(f, tuple(range(1, dim+1))) + score(f, f)) % 7
           for f in vertices}
    size = sum(raw.values())
    q = {f: F(m, size) for f, m in raw.items()}
    w, small = {}, {}
    for d in p:
        for f in vertices:
            v = q[move(f, sub(zero, d))]
            w[f, d] = q[f]*v/(q[f]+v)
            small[f, d] = min(q[f], v)
        den = sum(w[f, d] for f in vertices)
        for f in vertices:
            w[f, d] /= den
    a = {key: p[key[1]]*m for key, m in w.items()}
    u, v = marginals(a)
    assert v == p
    r = {f: q[f]-u[f] for f in vertices}
    assert sum(r.values()) == 0 and 0 < peak(r) <= F(2, 1024)
    changed = False
    for _ in range(rounds):
        tr = Counter()
        for f in vertices:
            for t, prob in triples.items():
                root = max(range(3), key=lambda i: score(f, t[i]))
                mass = prob*r[f]/2
                for i, j in pairs:
                    assert score(f, sub(t[i], t[root])) <= 0
                    y, d = move(f, sub(t[i], t[root])), sub(t[i], t[j])
                    tr[y, d] += mass if root in (i, j) else -mass
        check, z = marginals(tr)
        assert check == r and sum(z.values()) == 0
        changed |= any(z.values())
        for d in p:
            assert abs(z[d]) <= 3*p[d]*sum(map(abs, r.values()))
            for f in vertices:
                a[f, d] += tr[f, d]-z[d]*w[f, d]
                assert F(1, 2) <= a[f, d]/(p[d]*small[f, d]) <= 4
        u, v = marginals(a)
        assert v == p
        rnext = {f: q[f]-u[f] for f in vertices}
        assert all(rnext[f] == sum(w[f, d]*z[d] for d in p) for f in vertices)
        assert peak(rnext) <= F(6, 1024)*peak(r)
        r = rnext
    assert changed
    return rounds*len(a)


def triangles():
    fixed = {(t[0], t[1], t[2]): F(1, 6)
             for t in permutations([(0,), (1,), (2,)])}
    return sum(triangle_checks(t, r) for t, r in (
        (fixed, 5),
        (iid({(-1,): F(1, 101), (2,): F(100, 101)}), 4),
        (iid({(0, 0): F(1, 3), (2, 1): F(2, 3)}), 3),
        (iid({(-1, 0): F(1, 10001), (1, 1): F(9999, 10001),
              (0, -1): F(1, 10001)}), 3),
        (iid({(0, 0, 0): F(1, 6), (0, 1, 0): F(2, 6),
              (1, 0, 1): F(3, 6)}), 2)))

def correction(k, hist):
    """Joint masses of a maximal coupling to a uniform block."""
    size = sum(hist.values())
    target = F(size, k)
    kept = [min(hist[x], target) for x in range(k)]
    to_move = size - sum(kept)
    ans = Counter()
    for x, y in product(range(k), repeat=2):
        mass = kept[x] if x == y else F()
        if to_move:
            mass += (hist[x]-kept[x]) * (target-kept[y]) / to_move
        if mass:
            ans[x, y] = mass
    for x in range(k):
        assert sum(ans[x, y] for y in range(k)) == hist[x]
        assert sum(ans[y, x] for y in range(k)) == target
    assert sum(m for (x, y), m in ans.items() if x != y) == to_move
    return ans



def sequential(dim, widths):
    """Correct original coordinates in order, jointly testing higher outputs."""
    side = 1
    for k in widths:
        side *= k
    raw = Counter()
    for x in product(range(-side//2, side//2), repeat=dim):
        if (sum(x)+x[0]) % 5 == 0:
            continue
        d = (sum(x) % 3-1, (x[0]-x[-1]) % 2)
        raw[d, x] = F(1+(sum(a*a for a in x) + x[0]*x[-1]) % 13)
    law = Counter({(d, x, ()): m for (d, x), m in raw.items()})
    offset, count = side, 0
    for k in reversed(widths):
        offset //= k
        def data(x):
            return tuple(v//(offset*k) for v in x)
        def block(x):
            return tuple(v//offset % k for v in x)
        law = Counter({(d, x, (), above): m for (d, x, above), m in law.items()})
        for j in range(dim):
            def key(d, x):
                return d, data(x), block(x)[:j]
            rows = defaultdict(Counter)
            for (d, x), m in raw.items():
                rows[key(d, x)][block(x)[j]] += m
            mat = {z: correction(k, row) for z, row in rows.items()}
            out = Counter()
            for (d, x, prefix, above), m in law.items():
                z, a = key(d, x), block(x)[j]
                for b in range(k):
                    w = mat[z][a, b]
                    if w:
                        out[d, x, prefix+(b,), above] += m*w/rows[z][a]
            check = defaultdict(Counter)
            for (d, x, prefix, above), m in out.items():
                check[key(d, x), prefix[:-1], above][prefix[-1]] += m
            for row in check.values():
                assert len(row) == k and len(set(row.values())) == 1
                count += 1
            law = out
        law = Counter({(d, x, (u,)+above): m for (d, x, u, above), m in law.items()})
    test = defaultdict(Counter)
    for (d, x, out), m in law.items():
        test[d][out] += m
    for row in test.values():
        assert len(row) == side**dim and len(set(row.values())) == 1
    return count


def words():
    count = mid = 0
    for q, h, n in [(2, 1, 21), (3, 5, 37), (5, 4, 99), (7, 9, 127)]:
        ds = []
        left = n
        while left >= 2*h:
            ds.append((left+1)//2)
            left -= ds[-1]
        ds.append(left)
        assert h <= left < 2*h and ds == sorted(ds, reverse=True)
        for i in range(len(ds)-1):
            assert 16*ds[i+1] >= sum(ds[i:])
        # Two directions, distinct depths and a common lower block.
        for b in range(ds[0]+1, n+1):
            for f, z in product((-q**n-3, -1, 0, q**n+9), (-11, 0, 3)):
                end, blocks = 0, []
                for i, d in enumerate(ds):
                    u = (5*i*i+144*f+13) % q**d
                    blocks.append((end, d, u))
                    end += d
                    if end >= b:
                        break
                j = f-q**b*z
                for l, d, u in blocks:
                    v = f//q**l % q**d
                    j += (u-v)*q**l
                    assert j % q**(l+d) == (sum(q**x*y for x, _, y in blocks)
                                               - q**b*z) % q**(l+d)
                l, d, u = blocks[-1]
                r = b-l
                w = u+q**d*(f//q**end)-q**r*z
                assert (w-u) % q**r == 0
                for l, d, u in reversed(blocks[:-1]):
                    w = u+q**d*w
                    assert (w-u) % q**d == 0
                assert j == w
                count += 1
                mid += int(end > b)
    for q, d in ((2, 5), (3, 4), (5, 3)):
        for r in range(1, d):
            for z in range(-4, 5):
                assert len({(u-q**r*z) % q**d for u in range(q**d)}) == q**d
    return count, mid


def groups():
    total = 0
    for n in range(1, 53):
        size = 2**(16*n)
        for k in range(1, n+1):
            for m in {1, 2**(15*k), size, size-1, size//3+1, 3**k+1}:
                a, b = divmod(size, m)
                used = (a+bool(b))*m
                assert 1 <= m <= size <= used < 2*size
                assert (used-size) == (-size) % m
                total += 1
    return total


if __name__ == "__main__":
    print("directed edges after corrections:", triangles())
    print("conditional laws:", sequential(2, (2, 2, 2)) + sequential(3, (2, 2)))
    print("words and strictly interior endings:", words())
    print("partitions of the cut:", groups())
