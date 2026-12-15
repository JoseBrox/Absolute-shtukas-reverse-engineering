"""CP104. Deterministic finite checks only. Python >= 3.10, standard library."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product, combinations
from math import comb, factorial, prod
import json


def rank(rows, p):
    pivots = {}
    for row in rows:
        a = [x % p for x in row]
        for j in range(len(a)):
            b = a[j]
            if not b:
                continue
            if j in pivots:
                a = [(x-b*y) % p for x, y in zip(a, pivots[j])]
            else:
                pivots[j] = [(x*pow(b, -1, p)) % p for x in a]
                break
    return len(pivots)


def det(a):
    rows = [list(map(F, r)) for r in a]
    d = F(1)
    for i, row in enumerate(rows):
        if not row[i]:
            k = next((j for j in range(i+1, len(a)) if rows[j][i]), None)
            if k is None:
                return F(0)
            rows[i], rows[k] = rows[k], rows[i]
            row = rows[i]
            d *= -1
        d *= row[i]
        for j in range(i+1, len(a)):
            t = rows[j][i] / row[i]
            if t:
                rows[j] = [x-t*y for x, y in zip(rows[j], row)]
    return d


def a5():
    # Character entries are pairs (a,b) for a+b sqrt(5). Use doubled characters.
    def sign(g):
        return sum(x > y for i, x in enumerate(g) for y in g[i+1:]) % 2
    group = [g for g in permutations(range(5)) if not sign(g)]
    def mul(g, h):
        return tuple(g[i] for i in h)
    def inv(g):
        return tuple(g.index(j) for j in range(5))
    def closure(H, g):
        gens = list(H) + [g]
        out, todo = set(), [group[0]]
        while todo:
            x = todo.pop()
            if x in out:
                continue
            out.add(x)
            todo.extend(mul(x, a) for a in gens)
        return frozenset(out)
    start = frozenset(group[:1])
    todo, subs = [start], {start}
    while todo:
        H = todo.pop()
        if len(H) == 60:
            continue
        for g in group:
            if g in H:
                continue
            K = closure(H, g)
            if K not in subs:
                todo.append(K)
                subs.add(K)
    assert len(subs) == 59
    r = (1, 2, 3, 4, 0)
    cls = {mul(mul(g, r), inv(g)) for g in group}
    assert len(cls) == 12
    V, T, W = {}, {}, {}
    for g in group:
        fixed = sum(i == j for i, j in enumerate(g))
        V[g] = {5:(6, 0), 2:(0, 0), 1:(-2, 0), 0:(1, 1 if g in cls else -1)}[fixed]
        W[g] = (2*(fixed-1), 0)
        T[g] = (W[g][0], -2*V[g][1])
    def conv(H, f, u, g):
        x = y = 0
        for h in H:
            a, b = f[mul(g, inv(h))]
            c, d = u[h]
            x += a*c + 5*b*d
            y += a*d + b*c
        return x, y
    def times(s, v):
        return tuple(s*t for t in v)
    assert tuple(map(sum, zip(*T.values()))) == (0, 0)
    assert all(conv(group, T, V, g) == times(-40, V[g]) for g in group)
    for H in subs:
        if len(H) == 60:
            continue
        if len(H) % 5:
            assert all(T[h] == W[h] for h in H)
        else:
            assert len(H) in (5, 10)
            # On C5, 2 times two distinct linear characters. On D5, twice one irrep.
            assert all(conv(H, T, T, g) == times(20, T[g]) for g in H)
            assert all(T[g] == T[inv(g)] for g in H)
    return dict(subgroups_by_size=dict(sorted(Counter(map(len, subs)).items())),
                signed_convolution_eigenvalue=-20, proper_pass=len(subs)-1)


def square():
    def flatten(cut, t):
        p = cut + [i for i in range(4) if i not in cut]
        B = [[0]*4 for _ in range(4)]
        for w in product(range(2), repeat=4):
            i, j, k, l = (w[x] for x in p)
            B[2*i+j][2*k+l] = t(*w)
        return B
    def T(a, b, c, d):
        return int(a == c and b == d)
    def S(a, b, c, d):
        return int(a == d and b == c)
    def R(*w):
        return T(*w)-S(*w)
    for p in (2, 3, 5, 7):
        ranks = [[rank(flatten(C, t), p) for t in (T, S, R)] for C in ([0, 1], [0, 3])]
        assert ranks == [[4, 4, 1], [4, 1, 4]]
    def budget(n):
        return sum(F(comb(n, k), 4**max(k, n-k)) for k in range(n+1))
    return dict(ranks_TSR=ranks, normalized_budget={n:str(budget(n)) for n in (1, 2, 10, 64)})


def simplex():
    count = 0
    for r, d, m in product((1, 2, 3), range(1, 5), (0, 1, 3)):
        indices = sorted((x for x in product(range(d+1), repeat=r) if sum(x) <= d), key=sum)
        a = [[prod(((j-2)+(2**m)*b)**e for j, (b, e) in enumerate(zip(beta, alpha)))
              for alpha in indices] for beta in indices]
        assert det(a) == prod((2**(m*sum(x)))*prod(map(factorial, x)) for x in indices)
        count += 1
    return count


def parts(n, bound):
    if n == 0:
        yield ()
    for k in range(min(n, bound), 0, -1):
        for other in parts(n-k, k):
            yield (k,) + other


def ballot():
    # All higher coefficients of each adjacent elementary shear are constrained.
    tests = 0
    for n in range(1, 8):
        for ell in parts(n, n):
            if len(ell) > 3:
                continue
            alphabet = [i for i, c in enumerate(ell) for _ in range(c)]
            words = sorted(set(permutations(alphabet)))
            def good(w):
                return all(w[:j].count(i) >= w[:j].count(i+1)
                           for i in range(len(ell)-1) for j in range(1, n+1))
            dim = sum(map(good, words))
            for p in (2, 3, 5, 101):
                equations = {}
                for col, w in enumerate(words):
                    for i in range(1, len(ell)):
                        positions = [t for t, a in enumerate(w) if a == i]
                        for r in range(1, len(positions)+1):
                            for subset in combinations(positions, r):
                                u = tuple(a-(j in subset) for j, a in enumerate(w))
                                eq = equations.setdefault((i, u), [0]*len(words))
                                eq[col] += 1
                assert len(words)-rank(equations.values(), p) == dim
                tests += 1
    return tests


def support():
    # Test nonzero small vectors on the ballot coordinates with coefficients
    # in {-1,0,1}. Evaluate the prefix-minor orbit on every labeled set allocation.
    tests, equality, largest = 0, 0, 0
    def allocate(S, heights):
        if not heights:
            yield ()
        else:
            for J in combinations(sorted(S), heights[0]):
                for rest in allocate(S.difference(J), heights[1:]):
                    yield (J,) + rest
    for heights in ((2, 1), (2, 2), (3, 1), (3, 2), (3, 2, 1), (2, 2, 1), (2, 2, 2), (3, 3)):
        n, d = sum(heights), max(heights)
        ell = [sum(k > i for k in heights) for i in range(d)]
        words = sorted(set(permutations([i for i, c in enumerate(ell) for _ in range(c)])))
        words = [w for w in words if all(w[:j].count(i) >= w[:j].count(i+1)
                                        for i in range(d-1) for j in range(1, n+1))]
        def value(J, w):
            y = [w[i] for i in J]
            if sorted(y) != list(range(len(J))):
                return 0
            return (-1)**sum(x > z for i, x in enumerate(y) for z in y[i+1:])
        evals = [[prod(value(J, w) for J in assn) for w in words]
                 for assn in allocate(set(range(n)), heights)]
        R = prod(map(factorial, ell))
        assert len(evals)*prod(map(factorial, heights)) == factorial(n)
        assert sum(row[0] != 0 for row in evals) == R
        # The 16-dimensional (3,2,1) example is checked through support size 3.
        largest = max(largest, len(words))
        for k in range(1, (3 if len(words) > 6 else len(words))+1):
            for loc in combinations(range(len(words)), k):
                for tail in product((-1, 1), repeat=k-1):
                    co = list(zip(loc, (1,)+tail))
                    size = sum(sum(c*row[j] for j, c in co) != 0 for row in evals)
                    assert size >= R
                    equality += size == R
                    tests += 1
    return dict(vectors=tests, equality=equality, max_dimension=largest)


def arithmetic():
    # Check the displayed rational chart, with a conservative all-rational
    # upper bound on the constant in (2) using log x <= x and log 2 < 1.
    k, t, h, m, a, g = 32, 1, 2, 2, 3, F(1, 20)
    count = 0
    for n, d in product((1, 2, 7, 64), (1, 2)):
        M = 10**6
        delta = F(1, 16*M)
        H = t*(k*k+d*k)*h
        C = 1+comb(m+h, h)
        Cp = k*(1+comb(a+k, k)+k*C)+d*k*C
        F0 = (H+1)**m + t*Cp
        Q = 10**12
        assert (n*k+H)*delta + F(F0+comb(m+H, H)+H*C+t*Cp, Q) < F(1,k)
        assert g+F(1,k) <= F(1,8)-2*delta < F(1,5)
        assert F(1,16)+delta < F(1,5)
        count += 1
    return count


if __name__ == '__main__':
    print(json.dumps(dict(A5=a5(), square=square(), simplex=simplex(), shears=ballot(),
                          support=support(), rational_chart=arithmetic()), indent=2))
