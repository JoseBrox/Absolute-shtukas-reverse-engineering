"""Finite checks for Lifting Witt flags to the lattice tower.

AP-007.34x8j24. Python 3.10+, standard library. Run without -O.
Use explicit subgroups for the primal calculations, independent minors
for the mixed ranks, and integer enumeration for the dual problems.
The limit arguments and the identifications in the arithmetic model
are outside the scope of these checks.
"""

from functools import cache
from itertools import combinations, product
from math import gcd
from random import Random


def length(size, p):
    assert size > 0
    answer = 0
    while size > 1:
        size, remainder = divmod(size, p)
        assert not remainder
        answer += 1
    return answer


def valuation(x, p):
    assert x
    a = 0
    while x % p == 0:
        a += 1
        x //= p
    return a


def determinant(rows):
    if not rows:
        return 1
    return sum((-1)**j * x * determinant(
        [row[:j] + row[j+1:] for row in rows[1:]]
    ) for j, x in enumerate(rows[0]) if x)


def content(rows, width):
    k = len(rows)
    return gcd(*(determinant([tuple(row[j] for j in cols) for row in rows])
                 for cols in combinations(range(width), k)))


def mixed_rank(rows, c, p):
    """The minor formula (15.3), for H = 0."""
    width = len(rows[0])
    result = 0
    for k in range(1, min(len(rows), width)+1):
        for I in combinations(range(len(rows)), k):
            g = content([rows[i] for i in I], width)
            if g:
                result = max(result, sum(c[i] for i in I)-valuation(g, p))
    return result


class Space:
    def __init__(self, p, n, dim=2):
        self.p = p
        self.n = n
        self.modulus = p**n
        self.dim = dim
        self.zero = frozenset({(0,)*dim})

    def add(self, x, y):
        return tuple((a+b) % self.modulus for a, b in zip(x, y))

    def cyclic(self, v, j):
        factor = self.p**(self.n-j)
        return frozenset(tuple(k*factor*a % self.modulus for a in v)
                         for k in range(self.p**j))

    @cache
    def join(self, x, y):
        if x <= y:
            return y
        if y <= x:
            return x
        return frozenset(self.add(a, b) for a in x for b in y)

    def span(self, modules):
        result = self.zero
        for module in modules:
            result = self.join(result, module)
        return result

    def rank(self, group):
        return length(len(group), self.p)

    def labels(self, rows):
        return [self.cyclic(row, j) for row in rows
                for j in range(1, self.n+1)]

    def sums(self, labels):
        values = [self.zero]
        for sub in labels:
            values += [self.join(x, sub) for x in values]
        return values

    def subgroups(self):
        lines = {self.cyclic(row, self.n) for row in
                 product(range(self.modulus), repeat=self.dim)}
        assert self.dim == 2
        return list({self.join(a, b) for a in lines for b in lines})


def rank_check():
    rng = Random(21761)
    count = 0
    for p, n, dim, tries in [(2, 3, 2, 25), (2, 2, 3, 10),
                              (3, 2, 2, 12), (7, 2, 2, 2)]:
        M = Space(p, n, dim)
        for _ in range(tries):
            rows = []
            while len(rows) < 3:
                v = tuple(rng.randrange(p**n) for _ in range(dim))
                if any(a % p for a in v):
                    rows.append(v)
            for c in product(range(n+1), repeat=3):
                V = M.span(M.cyclic(v, j) for v, j in zip(rows, c))
                assert M.rank(V) == mixed_rank(rows, c, p)
                count += 1
        M.join.cache_clear()
    return count

def primal(rank, n, heights, alpha, fixed=(), chains=None):
    """Enumerate all integer differences. Optionally enforce nesting by DP."""
    cap = max((x for row in heights for x in row), default=0)
    top = max((*fixed, cap*n))
    result = -rank[-1]*top
    for gaps in product(range(cap+1), repeat=len(heights)*n):
        b, value = [], 0
        for i, row in enumerate(heights):
            segment = gaps[i*n:(i+1)*n]
            for j, g in enumerate(segment):
                value += alpha[i]*sum(min(g, h) for h in row[:j+1])
                b.append(sum(segment[j:]))
        b.extend(fixed)
        path = [sum(1 << j for j, u in enumerate(b) if u >= t)
                for t in range(1, top+1)]
        cost = sum(rank[I] for I in path)
        if chains is not None:
            # At every step compare with all decreasing submodule flags.
            groups, costs, lower = chains
            dp = [0]*len(groups)
            for I in reversed(path):
                dp = [costs[I][k]+min(dp[l] for l in lower[k])
                      for k in range(len(groups))]
            assert cost == min(dp)
        result = max(result, value-cost)
    return result


def feasible(rank):
    """Integer vectors in the polymatroid, testing all subsets as we go."""
    def extend(w, sums):
        bit = len(sums)
        if bit == len(rank):
            yield w
            return
        bound = min(rank[bit+i]-a for i, a in enumerate(sums))
        for x in range(bound+1):
            yield from extend(w+(x,), sums+[a+x for a in sums])

    yield from extend((), [0])


def dual(rank, n, heights, alpha, fixed=()):
    best = None
    for w in feasible(rank):
        value = -sum(x*u for x, u in zip(w[len(heights)*n:], fixed))
        for i, row in enumerate(heights):
            q = 0
            for l in range(n):
                q += w[i*n+l]
                for j, h in enumerate(row[:l+1], 1):
                    value += h*min(alpha[i], max(0, j*alpha[i]-q))
        if best is None or value < best:
            best = value
    return best


def fixed_check():
    M = Space(2, 2)
    labels = M.labels([(1, 0), (0, 1)])
    count = 0
    for low, high in product(M.subgroups(), repeat=2):
        if not high <= low:
            continue
        rank = list(map(M.rank, M.sums(labels+[low, high])))
        for heights in [((2, 1), (2,)), ((), (2, 2)), ((1,), (1, 1))]:
            data = rank, 2, heights, (1, 1), (1, 2)
            a, b = primal(*data), dual(*data)
            assert a == b
            C = M.span(M.cyclic(axis, len(row)) for axis, row in
                       zip([(1, 0), (0, 1)], heights))
            upper = M.rank(C & low) + M.rank(C & high)
            assert 0 <= a + M.rank(low) + M.rank(high) <= upper
            count += 1
    M.join.cache_clear()
    return count


def two_axes():
    # Multiply all heights by four in the example with nu = 3/4.
    M = Space(2, 3)
    A = M.cyclic((2, 4), 3)
    B = M.join(M.cyclic((1, 0), 3), M.cyclic((0, 1), 1))
    assert A < B and M.rank(A) == 2 and M.rank(B) == 4
    for v, expected in [((1, 0), (3, 1)), ((1, 1), (1, 0))]:
        E = M.cyclic(v, 3)
        assert (M.rank(E & B), M.rank(E & A)) == expected
    labels = M.labels([(1, 0), (0, 1)])+[A, B]
    rank = list(map(M.rank, M.sums(labels)))
    J, increments = 0, []
    for i in [0, 3, 6, 1, 4, 7, 2, 5]:
        increments.append(rank[J | 1 << i]-rank[J])
        J |= 1 << i
    assert increments == [1, 1, 1, 0, 1, 1, 0, 1]
    heights = ((3, 3, 3),)*2
    data = rank, 3, heights, (1, 1), (8, 4)
    assert 24 + primal(*data) == 24 + dual(*data) == 21
    separate = 0
    for axis in (labels[:3], labels[3:6]):
        r = list(map(M.rank, M.sums(axis+[A, B])))
        separate += 24+dual(r, 3, heights[:1], (1,), (8, 4))
    assert separate == 19
    M.join.cache_clear()

def allocated(rank, n, heights, uniform_cut_only=False):
    """Enumerate strictly increasing subsets, then pad with n+1."""
    choices = [[slots+(n+1,)*(len(row)-d) for d in range(len(row)+1)
                for slots in combinations(range(1, n+1), d)] for row in heights]
    cuts = {}
    for c in product(range(n+1), repeat=len(heights)):
        if uniform_cut_only and len(set(c)-{0}) > 1:
            continue
        mask = sum(((1 << a)-1) << (n*i) for i, a in enumerate(c))
        cuts[c] = rank[mask]
    return min(
        sum((l-j)*h for v, row in zip(slots, heights)
            for j, (l, h) in enumerate(zip(v, row), 1))
        for slots in product(*choices)
        if all(sum(l <= a for v, a in zip(slots, c) for l in v) <= r
               for c, r in cuts.items())
    )


def many_check():
    M = Space(2, 2)
    rows = [(1, 0), (1, 2), (0, 1)]
    labels = M.labels(rows)
    sums = M.sums(labels)
    masks = range(len(sums))
    modules = M.subgroups()
    lower = [[j for j, Y in enumerate(modules) if Y <= X] for X in modules]
    count = 0
    for H in (M.zero, M.cyclic((1, 1), 1)):
        for price, mul in [(1, (1, 1, 1)), (2, (1, 1, 1)),
                           (2, (2, 1, 1)), (3, (1, 3, 2))]:
            costs = []
            for I in masks:
                V = [sums[I & (3 << (2*i))] for i in range(3)]
                costs.append([
                    price*(M.rank(U)-M.rank(U & H))+
                    sum(a*(M.rank(X)-M.rank(X & U)) for X, a in zip(V, mul))
                    for U in modules
                ])
            rank = list(map(min, costs))
            assert all(rank[i]+rank[j] >= rank[i | j]+rank[i & j]
                       for i, j in product(masks, repeat=2))
            if price == 1:
                assert rank == [M.rank(X)-M.rank(X & H) for X in sums]
            for heights in [((1, 1), (1, 1), (1,)), ((2, 1), (1,), (2, 2))]:
                args = rank, 2, heights, mul
                a = primal(*args, chains=(modules, costs, lower))
                assert a == dual(*args)
                if price == 1:
                    assert a == allocated(rank, 2, heights)
                    if H == M.zero and heights[0][0] == 1:
                        assert a == 3
                        assert allocated(rank, 2, heights, True) == 2
                count += 1
    M.join.cache_clear()
    return count

def signed_matrix_check():
    """Rank one projection on a marked plane, including failed inclusions."""
    M = Space(2, 2)
    subgroups = M.subgroups()
    count = failures = 0
    for a, b in [(1, 0), (1, 1), (2, 1), (1, 3)]:
        K = M.cyclic((-b, a), 2)
        for E in subgroups:
            for k, f in product(range(3), repeat=2):
                excess = None
                for d in range(2, 3+k):
                    mod = 2**d
                    P = {(2**k*(a*i+b*j)) % mod
                         for x, y in E for i in range(x, mod, 4)
                         for j in range(y, mod, 4)}
                    Q = set(range(0, mod, 2**f))
                    common = length(len(P & Q), 2)
                    extra = length(len(P), 2)-common
                    missing = length(len(Q), 2)-common
                    if excess is None:
                        excess = extra
                    assert extra == excess
                    gain_S = M.rank(E)-4
                    gain_K = M.rank(E & K)-2
                    e = missing-extra + f+gain_S-gain_K
                    assert min(k, d-2) <= e <= min(k, d)
                    if d >= 2+k:
                        assert missing-extra == k-f-gain_S+gain_K
                failures += (excess > 0)
                count += 1
    assert 0 < failures < count
    M.join.cache_clear()
    return count, failures


def copies_check():
    """Three copies of M = (Z/4)^2 identified over H = <(2,2)>."""
    M = Space(2, 2)
    H = M.cyclic((1, 1), 1)
    modules = M.subgroups()
    count = 0
    # In the quotient by h_i-h_1 use (sum x_i, x_2 mod H, x_3 mod H).
    def canonical(x):
        return min(M.add(x, h) for h in H)

    def image(U, i):
        z = (0, 0)
        return frozenset((x, canonical(x) if i == 2 else z,
                          canonical(x) if i == 3 else z) for x in U)

    def plus(U, V):
        return frozenset((M.add(x, y), canonical(M.add(u, v)), canonical(M.add(a, b)))
                         for x, u, a in U for y, v, b in V)

    for A, B in product(modules, repeat=2):
        if not A <= B:
            continue
        def step(t):
            return A if t == 2 else B if t == 1 else M.zero

        D = [None, image(B, 1), image(A, 1)]
        for m in (2, 3):
            new = [None]
            for t in range(1, 2*m+1):
                # The sum of filtrations calculated from the intersection formula.
                total = image(step(t), m)
                if t < len(D):
                    total = plus(total, D[t])
                for s in range(max(t-2, 1), min(t, len(D))):
                    total = plus(total, D[s] & image(step(t-s), m))
                expected = image(step((t+m-1)//m) & H, 1)
                for i in range(1, m+1):
                    expected = plus(expected, image(step(t), i))
                assert total == expected
                new.append(total)
            D = new
            def norm2(U, V):
                return M.rank(V)+3*M.rank(U)

            squared = sum((2*t-1)*M.rank(D[t]) for t in range(1, len(D)))
            low = norm2(A & H, B & H)
            assert squared == m*m*low+m*(norm2(A, B)-low)
            count += 1
    M.join.cache_clear()
    return count

def main():
    if not __debug__:
        raise SystemExit("Run without -O to keep the checks enabled.")
    print("Explicit subgroup ranks compared with minors:", rank_check())
    print("Signed matrix cases and failed inclusions:", signed_matrix_check())
    print("Sums and squared norms of copies over a subgroup:", copies_check())
    print("Fixed-flag primal and integer dual optima:", fixed_check())
    two_axes()
    print("Two-row optimum 21/4, separate optima total 19/4.")
    print("Joint optima, including weighted costs:", many_check())
    print("Mixed-depth optimum 3, common-depth relaxation 2.")


if __name__ == "__main__":
    main()
