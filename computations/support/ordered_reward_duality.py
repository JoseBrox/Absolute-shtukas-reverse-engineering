"""Exact examples for AP-007.34x8j10 (standard library, no optimized mode).

The path check compares three separate procedures:
    * minimization over scalar subspaces,
    * enumeration of bases on a fixed pair of copies,
    * descent on actual lattices for the selected lists.
The calculations are finite tests, not proofs of the uniform assertions.
"""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, permutations, product
from math import floor, gcd


def det(columns):
    if not columns:
        return 1
    return sum((-1)**j * v[0] *
               det([w[1:] for i, w in enumerate(columns) if i != j])
               for j, v in enumerate(columns) if v[0])


def val(x, p):
    assert x
    n = 0
    while x % p == 0:
        n += 1
        x //= p
    return n


def subsets(indices):
    return [s for k in range(len(indices) + 1) for s in combinations(indices, k)]


def line(v):
    x, y = v
    d = gcd(x, y)
    if x < 0 or (not x and y < 0):
        d = -d
    return (x // d, y // d)


def basis_table(columns):
    n = len(columns[0])
    table = {}
    for I in combinations(range(len(columns)), n):
        value = det([columns[j] for j in I])
        if value:
            table[I] = abs(value)
    return table


# One full atom and three atoms on the two axes and their diagonal.
COLS = ((2, 0), (1, 7), (1, 0), (3, 7), (0, 1), (1, 1))
ATOMS = ((Q(1), (0, 1)), (Q(1, 2), (2, 3)),
         (Q(1, 2), (4,)), (Q(1, 2), (5,)))
POINTS = {line(v) for v in COLS}


@cache
def scalar_rank(prefix):
    costs = {None: Q(0), **{u: Q(1) for u in POINTS}}
    for weight, atom in ATOMS:
        present = {line(COLS[j]) for j in atom if j in prefix}
        costs[None] += weight*min(len(present), 2)
        for u in POINTS:
            costs[u] += weight*bool(present - {u})
    return min(Q(2), *costs.values())


def decide(w, reverse=False):
    """Use a common half-interval, optionally reversing the second entry."""
    law = Counter()
    for mass, atom in ATOMS:
        for tick in (0, 1):
            chosen = []
            for index, j in enumerate(atom):
                test = (1-tick) if reverse and index else tick
                if test < 2*w[j]/mass:
                    chosen.append(j)
            law[tuple(chosen)] += mass/2
    assert sum(m*len(I) for I, m in law.items()) == 2
    for j in range(len(COLS)):
        assert sum(m for I, m in law.items() if j in I) == w[j]
    for u in POINTS:
        assert sum(m for I, m in law.items() if len(I) == 2 or
                   (I and line(COLS[I[0]]) == u)) <= 1
    return tuple(sorted(law.items()))


@cache
def lattice_value(law, p):
    # Current columns in a lattice basis. Only homotheties and actual
    # one-line enlargements are needed. The input spans are primitive
    # before the residue test; contents are retained in the objective.
    cols, b = list(COLS), 0
    for step in range(100):
        cost = Q(-b)
        full = Q(0)
        by_line = Counter()
        for I, mass in law:
            if len(I) == 2:
                full += mass
                cost += mass*val(det([cols[j] for j in I]), p)
            elif I:
                x, y = cols[I[0]]
                t = val(gcd(x, y), p)
                cost += mass*t
                x, y = (x // p**t) % p, (y // p**t) % p
                a = y*pow(x, -1, p) % p if x else None
                by_line[a] += mass
        assert full <= 1
        bad = [a for a, mass in by_line.items() if full + mass > 1]
        if not bad:
            return cost
        assert len(bad) == 1
        a = bad[0]
        if a is None:
            cols = [(x, p*y) for x, y in cols]
        else:
            cols = [(p*x, y-a*x) for x, y in cols]
        b += 1
    raise AssertionError("Unexpected descent length in the finite example")


def path_check():
    marks = (((1, 0), (0, 1)), ((1, 0),), ((0, 1),), ((1, 1),))
    names, enlarged = [], []
    for (_, atom), vectors in zip(ATOMS, marks):
        for j in atom:
            for a, b in vectors:
                x, y = COLS[j]
                names.append(j)
                enlarged.append((a*x, a*y, b*x, b*y))
    table = basis_table(enlarged)
    table = [(tuple(names[j] for j in I), value) for I, value in table.items()]
    for P in subsets(range(len(COLS))):
        observed = max(sum(j in P for j in names) for names, _ in table)
        assert observed == 2*scalar_rank(frozenset(P))

    changed = 0
    for order in permutations(range(len(COLS))):
        w = [Q(0)]*len(order)
        for k, j in enumerate(order):
            w[j] = (scalar_rank(frozenset(order[:k+1])) -
                    scalar_rank(frozenset(order[:k])))
        laws = [decide(w), decide(w, reverse=True)]
        changed += laws[0] != laws[1]
        z = {j: 100*(len(order)-k) for k, j in enumerate(order)}
        values = [(sum(z[j] for j in labels), value) for labels, value in table]
        target = 2*sum(w[j]*z[j] for j in z)
        assert target == max(r for r, _ in values)
        for p in (2, 3, 5, 7):
            loss = (target - max(r-val(b, p) for r, b in values))/2
            assert all(lattice_value(law, p) == loss for law in laws)
    assert changed
    print(f"64 rank tests, 720 paths at four primes, {changed} paths with different laws")


def rounding_check():
    basis = ((2, 1), (0, 7))
    columns = basis + COLS[:4]
    table = basis_table(columns)

    def evaluate(y, p):
        gain = sum(y[:2]) - val(det(basis), p)
        best = max(sum(y[j] for j in I)-val(c, p) for I, c in table.items())
        # For a single column c_I is the minimum over two possible
        # omitted basis coordinates.
        orders = []
        for j in range(2, len(columns)):
            orders.append(min(y[i]+val(table[1-i, j], p)-val(det(basis), p)
                              for i in range(2) if (1-i, j) in table))
        return [gain, best-gain] + orders

    for p in (2, 7):
        for k in range(1, 100):
            y = [Q(((k+5*i)**3 % 131)-65, 17) for i in range(len(columns))]
            tests = [evaluate([floor(x+Q(j, 17)) for x in y], p)
                     for j in range(17)]
            assert evaluate(y, p) == [Q(sum(values), 17) for values in zip(*tests)]
    print("198 exact common-rounding tests")


def plane_check():
    b = [(1, 0, 0), (0, 1, 0), (0, 0, 1),
         (1, 2, -1), (-1, 2, 2), (-2, -1, -2)]
    ordinary = basis_table(b)
    assert len(ordinary) == 20 and all(x % 7 for x in ordinary.values())
    zero = (0, 0, 0)
    full = ([v+zero for v in b[:2]] + [zero+v for v in b[2:4]]
            + [v+v for v in b[4:]])
    assert abs(det(full)) == 14
    labels = (0, 16, 21, 25)
    for p in (2, 3, 5):
        assert sorted(Counter(x % p for x in labels).values()) == [2, 2]
    assert all(any((a-b) % p == 0 for p in (2, 3, 5))
               for a, b in combinations(labels, 2))
    print("All 20 ordinary minors are units at seven. The common determinant is 14")


def conflict_check():
    for h in range(1, 51):
        u, v = 2**h, 7**h
        a = u*pow(u, -1, v*v)
        assert a % u == 0 and a % (v*v) == 1
        b = [(1, 0, 0), (v, a, u*((a-1)//v)), (0, 1, 0),
             (0, v, u), (0, 0, 1), (u, 0, v)]
        candidates = []
        for j in (2, 3, 5, 6):
            first = (1, j, 4)
            second = [k for k in range(1, 7) if k not in first]
            x = abs(det([b[k-1] for k in first]))
            y = abs(det([b[k-1] for k in second]))
            assert all(t % u == 0 or t % v == 0 for t in (x, y))
            if j == 2:
                assert x == y == u
            if j == 5:
                assert x % 2 and y % 2
            if x*y:
                candidates.append(x*y)
        assert min(candidates) == u*u
    print("Two-prime conflict for h = 1,...,50: separate 0, common h log 2")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so assertions are enabled")
    path_check()
    rounding_check()
    plane_check()
    conflict_check()
