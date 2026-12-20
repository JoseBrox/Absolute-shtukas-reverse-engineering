"""Exact finite checks for AP-006.10a. Standard library only."""
from functools import lru_cache
from itertools import combinations, product
from math import prod
from random import Random


@lru_cache(maxsize=None)
def vectors(q, dim):
    return tuple(product(range(q), repeat=dim))


def adjoin(group, x, q):
    if x in group:
        return group
    return frozenset(tuple((a + t*b) % q for a, b in zip(y, x))
                     for t in range(q) for y in group)


@lru_cache(maxsize=None)
def subgroups(q, dim):
    first = frozenset({(0,)*dim})
    seen = {first}
    todo = [first]
    while todo:
        g = todo.pop()
        for x in vectors(q, dim):
            if x not in g:
                h = adjoin(g, x, q)
                if h not in seen:
                    todo.append(h)
                    seen.add(h)
    return tuple(seen)


def value(a, x, q):
    return tuple(sum(u*v for u, v in zip(row, x)) % q for row in a)


def images(mats, q):
    return [tuple(value(a, x, q) for a in mats)
            for x in vectors(q, len(mats[0][0]))]


def power_index(x, p):
    n = 0
    while x > 1:
        x, r = divmod(x, p)
        assert not r
        n += 1
    return n


def weight(mats, p, depth):
    q = p**depth
    rows = images(mats, q)
    return min(power_index(len(g)*len(rows)//sum(all(z in g for z in zs)
                                               for zs in rows), p)
               for g in subgroups(q, len(mats[0])))


def by_inputs(mats, q, size):
    """Sum the probabilities that each input maps to zero."""
    rows = images(mats, q)
    dim = len(mats[0])
    denom = q**(dim*size)
    numerator = 0
    for blocks in product(rows, repeat=size):
        g = frozenset({(0,)*dim})
        for zs in blocks:
            for z in zs:
                g = adjoin(g, z, q)
        numerator += denom//len(g)**size
    return numerator, denom


def by_matrices(mats, q, size):
    """Enumerate the random matrices and count their actual kernels."""
    rows = images(mats, q)
    dim = len(mats[0])
    num, den = 0, q**(size*size*len(mats))
    choices = vectors(q, size*len(mats))
    zeros = []
    for row in choices:
        valid = set()
        for tag, blocks in enumerate(product(rows, repeat=size)):
            zs = [z for group in blocks for z in group]
            if all(sum(x*z[j] for x, z in zip(row, zs)) % q == 0
                   for j in range(dim)):
                valid.add(tag)
        zeros.append(valid)
    for matrix in product(zeros, repeat=size):
        num += len(set.intersection(*matrix))
    return num, den


def check_counts():
    examples = [
        (((1, 0), (0, 1)), ((0, 1), (-1, 0))),
        (((2, 0), (1, 1)), ((2, 2), (-1, 0))),
        (((2, 0), (0, 0)), ((0, 0), (0, 3))),
        (((1, 1), (2, 2)), ((2, -1), (4, -2))),
    ]
    nchecks = 0
    for mats, (p, depth, size) in product(
            examples, [(2, 1, 2), (3, 1, 2), (2, 2, 2), (2, 3, 1), (3, 2, 1)]):
        q = p**depth
        a, b = by_inputs(mats, q, size)
        c, d = by_matrices(mats, q, size)
        assert a*d == b*c
        w = weight(mats, p, depth)
        scale = p**(size*(2*depth-w))
        assert scale*b <= a <= scale*b*len(subgroups(q, 2))
        nchecks += 1
    print(nchecks, "exact kernel expectations")


def prefix_ranks(mats):
    # In two rows a rank-at-most-one matrix space over Q has a common
    # image line or a common kernel hyperplane, so increasing block
    # size cannot improve the maximum divided by the size. For these
    # two-arrow pencils a degree-two minor is detected on {0,1,2}^2.
    ranks = [0]
    for width in range(1, len(mats[0][0])+1):
        best = 0
        for a, b in product(range(3), repeat=2):
            cols = [(a*mats[0][0][j]+b*mats[1][0][j],
                     a*mats[0][1][j]+b*mats[1][1][j]) for j in range(width)]
            if any(x*v-y*u for (x,y), (u,v) in combinations(cols, 2)):
                best = 2
                break
            if any(x or y for x, y in cols):
                best = 1
        ranks.append(best)
    return ranks


def bound_det(mats, z):
    # Sum of the two covariances suffices. Tighten to the identity
    # when each arrow acts contractively at the chosen prices.
    def cov(mat):
        x, y = mat
        return (sum(u*u*t for u,t in zip(x,z)),
                sum(u*v*t for u,v,t in zip(x,y,z)),
                sum(v*v*t for v,t in zip(y,z)))
    cs = list(map(cov, mats))
    if all(max(a,d) <= 1 and (1-a)*(1-d) >= b*b for a,b,d in cs):
        return 1
    u, v, w = map(sum, zip(*cs))
    return u*w-v*v


def check_ordered():
    rng = Random(633101)
    cases = [
        (((1,0,0), (0,1,0)), ((0,1,0), (0,0,1))),
        (((2,0,1), (0,3,1)), ((0,0,1), (0,0,0))),
        (((6,0,0), (0,6,0)), ((0,0,0), (0,0,1))),
    ]
    for _ in range(27):
        cases.append(tuple(tuple(tuple(rng.randint(-3, 3) for _ in range(3))
                                 for _ in range(2)) for _ in range(2)))
    tests = strict = joint = 0
    for mats in cases:
        r = prefix_ranks(mats)
        assert r[-1] == 2
        gains = [y-x for x,y in zip(r, r[1:])]
        worst = []
        for p in (2, 3):
            gaps = []
            for t in product(range(3), repeat=3):
                n = sum(t)
                if not 0 < n <= 2:
                    continue
                scaled = [tuple(tuple(x*p**sum(t[:i]) for i, x in enumerate(row))
                                for row in a) for a in mats]
                gap = sum(x*y for x,y in zip(r[1:], t))-weight(scaled, p, n)
                assert gap >= 0
                tests += 1
                strict += gap > 0
                gaps.append(gap)
            worst.append(max(gaps))
        joint += min(worst) > 0
        # The worst durations can be different at the two primes.
        for z in product((1, 4), repeat=3):
            lhs = 2**(2*worst[0])*3**(2*worst[1])*prod(
                price**gain for price, gain in zip(z, gains))
            assert lhs <= bound_det(mats, z)
    assert strict and joint
    print(tests, "ordered tests,", strict, "positive gaps,", joint, "two-prime cases")


def check_skew():
    # The 3 by 3 alternating pencil has scalar rank at most two,
    # and full rank at block size two (use noncommuting substitutions).
    mats = [((0, 1, 0), (-1, 0, 0), (0, 0, 0)),
            ((0, 0, 1), (0, 0, 0), (-1, 0, 0)),
            ((0, 0, 0), (0, 0, 1), (0, -1, 0))]
    xs = [((1, 0), (0, 1)), ((0, 1), (0, 0)), ((0, 0), (1, 0))]
    big = [[sum(m[i][j]*x[u][v] for m,x in zip(mats,xs))
            for j in range(3) for v in range(2)]
           for i in range(3) for u in range(2)]
    for p, n in [(2, 1), (3, 1), (2, 2)]:
        assert weight(mats, p, n) == 3*n
        assert sum(not any(value(big, y, p)) for y in vectors(p, 6)) == 1
    print("Alternating pencil: rank 3 at size two and full length at 2, 3 and 4")


if __name__ == "__main__":
    check_counts()
    check_ordered()
    check_skew()
