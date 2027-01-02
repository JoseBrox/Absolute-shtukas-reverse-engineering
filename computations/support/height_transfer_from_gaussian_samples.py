"""Finite exact tests for AP-007.34x8j36. Run with Python 3, no dependencies.

These test discrete identities, not the height axioms or a limiting filtration.
All probabilities use Fraction. The two-dimensional triangle test uses a
periodic array, as specified below. Real Gaussian tails are treated in the text.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product


def profile_lists():
    """Decompose the two shifted profiles and test the legal increments."""
    count = 0
    for q, h, k, r in product((2, 3, 5), (1, 2, 3, 5), range(1, 18), range(1, 31)):
        freq = [F(q + 1, 2 * q ** (i // h)) for i in range(k)]
        m = min(k, r)
        total = [sum(freq[i:m], F()) for i in range(k)]
        first = [max(r - i, 0) * a for i, a in enumerate(freq)]
        second = [max(r - i - 1, 0) * a for i, a in enumerate(freq)]
        rest = [a - s for a, s in zip(first, total)]
        assert all(a >= b for a, b in zip(rest, rest[1:] + [0]))
        assert [x + w for x, w in zip(total[1:] + [0], rest)] == second
        for b in {0, 1, r // 2, min(k, r), r}:
            increment = [x - max(b - i, 0) * a
                         for i, (x, a) in enumerate(zip(first, freq))]
            assert all(x >= y for x, y in zip(increment, increment[1:] + [0]))
            assert max(increment) <= (r - b) * freq[0]
            count += 1
    # Without the common remainder the two profiles can be wrong even at k = 1.
    first, second = 4, 3
    assert (first-1, second-0) == (3, 3)
    return count


def lengths(n, h, boundary):
    ans = []
    left = n
    while left >= 2 * h:
        if boundary and 2 * boundary <= left <= 4 * boundary:
            length = left - boundary
            boundary = 0
        else:
            length = (left + 1) // 2
        ans.append(length)
        left -= length
    return ans + [left]


def block_windows():
    count = 0
    for h in range(1, 19):
        for k in (0, 2*h, 2*h+1, 4*h+3):
            start = max(2*h, 4*k+1)
            for n in list(range(start, start+175)) + [1025, 60001]:
                ds = lengths(n, h, k)
                assert ds == sorted(ds, reverse=True)
                assert 3*ds[0] >= n and h <= ds[-1] < 2*h
                left, seen = n, {0}
                for d in ds:
                    if left != d:
                        assert left <= 4*d <= 3*left
                    left -= d
                    seen.add(n-left)
                assert not left and n-k in seen
                count += 1
    return count


def hybrid_words():
    """Check all aligned changes for arbitrary lifts, including negative words."""
    count = 0
    for q, n, h, k in [(2, 11, 1, 2), (3, 21, 2, 4), (5, 44, 4, 9)]:
        ds = lengths(n, h, k)
        for f in [-3*q**n-1, -101, -1, 0, 11, q**n+77]:
            for delta in (-23, 0, 14):
                for b in (n, n-k):
                    end = 0
                    ys = []
                    for i, d in enumerate(ds):
                        if end == b:
                            break
                        u = (13*i*i+7) % q**d
                        y = (f // q**end) % q**d
                        ys.append((u, y, d, end))
                        end += d
                    assert end == b
                    j = f - q**b*delta
                    for u, y, d, i in ys:
                        j2 = j + (u-y)*q**i
                        assert (j2 - j) % q**i == 0
                        assert (j2 // q**i) % q**d == u
                        j = j2
                    w = f // q**b - delta
                    for u, y, d, i in reversed(ys):
                        w = u + q**d*w
                    assert j == w
                    count += 1
    return count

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


def conditional_blocks():
    total = 0
    for q in (2, 3):
        ks = (q**2, q, q)
        # A non-product law on the upper quotient, blocks and target.
        raw = {(d, f): 1+(f*f+5*d*f+d)%13 for f in range(-q**4, q**4)
               for d in (-1, 0, 1)}
        law = Counter({(d, f, ()): F(m) for (d, f), m in raw.items()})
        for i in reversed(range(len(ks))):
            k = ks[i]
            offset = 1
            for z in ks[:i]:
                offset *= z
            by_upper = defaultdict(Counter)
            for (d, f), mass in raw.items():
                by_upper[d, f//(offset*k)][f//offset % k] += mass
            matrix = {key: correction(k, hist) for key, hist in by_upper.items()}
            corrected = Counter()
            for (d, f, old), mass in law.items():
                key = d, f//(offset*k)
                x = f//offset % k
                for y in range(k):
                    w = matrix[key][x, y]
                    if w:
                        corrected[d, f, (y,)+old] += mass*w/by_upper[key][x]
            # Exact independence given D, the higher quotient and all higher outputs.
            test = defaultdict(Counter)
            for (d, f, out), mass in corrected.items():
                test[d, f//(offset*k), out[1:]][out[0]] += mass
            for row in test.values():
                assert len(row) == k and len(set(row.values())) == 1
                total += 1
            law = corrected
        check = defaultdict(Counter)
        for (d, _, out), mass in law.items():
            check[d][out] += mass
        for row in check.values():
            assert len(row) == q**4 and len(set(row.values())) == 1
    return total


def plus(f, a, step=1):
    return tuple(x+step*y for x, y in zip(f, a))


def triangle_test(dim, modulus, steps):
    """Use a periodic rational array so every oriented triangle stays in the test.

    The vertex and signed step tests use different aggregations of every edge.
    The analytic estimates on the infinite Gaussian are not used in this test.
    """
    radius = modulus//2
    pts = list(product(range(-radius, radius+1), repeat=dim))
    def move(f, d, times=1):
        return tuple((v+radius) % modulus - radius for v in plus(f, d, times))
    def rep(d):
        return next((x > 0 for x in d if x), False)
    def edge(x, y):
        return tuple(sorted((x, y)))
    # Triangular difference law, positive on all required jumps.
    side = 2*steps+1
    assert modulus >= 2*side+1
    p = {}
    for d in product(range(1-side, side), repeat=dim):
        p[d] = F(1)
        for x in d:
            p[d] *= F(side-abs(x), side**2)
    assert sum(p.values()) == 1
    zero = (0,)*dim
    counts = {x: 4000+sum((j+2)*v*v for j, v in enumerate(x)) for x in pts}
    norm = sum(counts.values())
    q = {x: F(c, norm) for x, c in counts.items()}
    w = Counter()
    marginal = Counter({x: q[x]*p[zero] for x in pts})
    for a in list(filter(rep, p)):
        trial = {}
        for x in pts:
            y = move(x, a)
            trial[x] = q[x]*q[y]/(q[x]+q[y])
        den = sum(trial.values())
        for x, u in trial.items():
            y = move(x, a)
            val = p[a]*u/den
            w[edge(x, y)] += val
            marginal[x] += val
            marginal[y] += val
            assert val >= p[a]*min(q[x], q[y])
    err = {x: q[x]-marginal[x] for x in pts}
    assert sum(err.values()) == 0 and any(err.values())
    small = [a for a in p if rep(a) and max(map(abs, a)) <= steps]
    for x in pts:
        for a in small:
            sign = 1 if sum(u*v for u, v in zip(x, a)) >= 0 else -1
            y = move(x, a, -sign)
            z = move(x, a, -2*sign)
            inc = err[x]/(2*len(small))
            w[edge(x, y)] += inc
            w[edge(x, z)] += inc
            w[edge(y, z)] -= inc
    vertices = Counter({x: q[x]*p[zero] for x in pts})
    jumps = Counter({zero: p[zero]})
    for (x, y), mass in w.items():
        assert mass > 0
        vertices[x] += mass
        vertices[y] += mass
        jumps[move(x, y, -1)] += mass
        jumps[move(y, x, -1)] += mass
    assert vertices == q and jumps == p
    return len(w)

def original_cut():
    """Integrate literal digits and check both sums over Taylor orders."""
    runs = 0
    for n in range(1, 21):
        lsum = 0
        degree = F()
        from_endpoints = F()
        for k in range(1, n+1):
            gaps = [(F(2*k, i), F(10*k, i)) for i in range(k+1, 2*k+1)]
            cuts = sorted({z for pair in gaps for z in pair})
            mass = F()
            for a, b in zip(cuts, cuts[1:]):
                depth = sum(left < b <= right for left, right in gaps)
                assert 0 < depth <= k
                mass += depth*(b-a)
                runs += 1
            assert mass == sum(F(8*k, a) for a in range(k+1, 2*k+1))
            for l in range(34*n):
                p = max(34*n-l-2*k, 0)
                pnext = max(34*n-l-2*(k+1), 0) if k != n else 0
                assert p >= pnext >= 0
                lsum += k*(p-pnext)
                degree += (p-pnext)*mass
                from_endpoints += (p-pnext)*sum((b-a for a, b in gaps), F())
            # p = 0 on all Taylor orders omitted from the calculation.
        assert degree == from_endpoints
        exact = sum((34*n-2*k)*(34*n-2*k+1)//2 for k in range(1, n+1))
        assert lsum == exact
        # The leading coefficient before multiplying by 8 log 2.
        assert F(exact, 16*n) == F(817, 24)*n*n - F(33, 32)*n - F(1, 96)
    return runs


if __name__ == "__main__":
    print("short-list increments:", profile_lists())
    print("word partitions:", block_windows())
    print("hybrid words:", hybrid_words())
    print("conditional uniformity tests:", conditional_blocks())
    print("exact corrected edges:", sum(triangle_test(*t) for t in
          [(1, 15, 2), (1, 21, 3), (2, 9, 1), (2, 13, 2)]))
    print("CP397 constant-depth intervals:", original_cut())
