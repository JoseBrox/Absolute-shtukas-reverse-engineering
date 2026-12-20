"""Integral certificates for the H42 three-input comparison, AP-006.10c.

Rebuild the selected raw columns of d032/e002/f033 before splitting the
three arms. Every pivot is +1 or -1. Also check the sharp finite lift witnesses.
"""
from collections import Counter, defaultdict
from itertools import combinations, product


PHASES = (0, 1, 5)
GOOD = ("B", "b", "c", "W")
BAD = ("A", "E", "F", "G")
ALL = {(letter, p) for letter in GOOD+BAD for p in range(6)
       if letter not in ("F", "G") or p in PHASES}
MARKS = [("E", j) for j in (2, 3, 4)]
KEPT = sorted(ALL.difference(MARKS))


def basic(a, j):
    return Counter({(a, j % 6): 1})


def raw(a, j):
    # Return the coefficients in the literal d-split basis.
    j %= 6
    out = basic(a, j)
    h = j if j in PHASES else j-3
    if a == "B":
        out.subtract(basic("A", h))
    if a == "b":
        out.subtract(basic("E", h))
        out.subtract(basic("A", h))
    if a == "c":
        out.subtract(basic("F", h))
        out.subtract(basic("A", j))
    if a == "W":
        out.subtract(basic("G", h))
        out.subtract(basic("F", h))
        out.subtract(basic("E", j))
    return out


def build(phases):
    keep, excluded = [], []
    for j in phases:
        # U, U_e, U_f, U_ef, V, V_e, V_f, V_ef.
        sources = [[("B", j)], [("b", j), ("B", j+2)],
                   [("c", j), ("B", j+3)], [("W", j), ("c", j+2), ("b", j+3)],
                   [("A", j), ("B", j+2)],
                   [("E", j), ("b", j+2), ("A", j+2)],
                   [("F", j), ("c", j+2), ("A", j+3)],
                   [("G", j), ("W", j+2), ("F", j+2), ("E", j+3)]]
        for number, terms in enumerate(sources):
            result = Counter()
            for a, p in terms:
                result.update(raw(a, p))
            data = {x: c for x, c in result.items() if c}
            outside = set(data).difference(ALL)
            if outside:
                assert number == 7 and outside == {("F", j+2)}
                excluded.append(j)
            else:
                keep.append(data)
    assert excluded == [j for j in phases if j in (0, 1)]
    return keep


def root(slot):
    letter, j = slot
    if letter in BAD:
        return 0
    return (2, 1, 0, 3, 0, 1)[j]


def certify(columns):
    """Integer column subtraction isolating unit entries, with zero residual."""
    cols = list(columns)
    rows = defaultdict(set)
    bins = defaultdict(set)
    peak = 0

    def queue(i):
        if any(abs(x) == 1 for x in cols[i].values()):
            bins[len(cols[i])].add(i)

    for i, v in enumerate(cols):
        for r, x in v.items():
            assert x
            peak = max(peak, abs(x))
            rows[r].add(i)
        queue(i)

    rank = 0
    while bins:
        size = min(bins)
        if not bins[size]:
            del bins[size]
            continue
        i = bins[size].pop()
        v = cols[i]
        p = min((r for r in v if abs(v[r]) == 1), key=lambda r: len(rows[r]))
        for j in list(rows[p]):
            if j == i:
                continue
            w = cols[j]
            bins[len(w)].discard(j)
            multiplier = w[p]*v[p]
            for r, x in v.items():
                y = w.get(r, 0) - multiplier*x
                peak = max(peak, abs(y))
                if y:
                    w[r] = y
                    rows[r].add(j)
                else:
                    del w[r]
                    rows[r].remove(j)
            queue(j)
        for r in v:
            rows[r].remove(i)
        v.clear()
        rank += 1
    assert not any(cols)
    return rank, peak


def rooted(columns, skip_zero=False):
    for col in columns:
        yield {(root(slot), KEPT.index(slot)): x for slot, x in col.items()
               if slot in KEPT and (not skip_zero or root(slot) != 0)}


def arms(types):
    n = len(KEPT)
    r = len(types)
    for i, family in enumerate(types):
        stride = n**(r-1-i)
        for spectators in product(range(n), repeat=r-1):
            t = spectators[:i]+(0,)+spectators[i:]
            index = sum(v*n**(r-1-j) for j,v in enumerate(t))
            for col in family:
                yield {a*n**r+index+b*stride: c for (a,b),c in col.items()}


def quadratic(s, t):
    return (1, s, t, s*s, s*t, t*t)


def helly():
    """Check all small-ring exceptions and integral interpolation identities."""
    for modulus, points in [
        (2, list(product(range(2), repeat=2))),
        (3, list(product(range(3), range(2)))),
        (4, [(0, 0), (2, 0), (0, 1), (0, 3), (1, 0), (3, 2), (1, 1)])
    ]:
        n = len(points)
        width = 3 if modulus == 2 else 6
        values = set()
        for coeff in product(range(modulus), repeat=width):
            values.add(tuple(sum(x*y for x,y in zip(coeff, quadratic(s,t))) % modulus
                             for s,t in points))
        goal = (0,)*(n-1)+(1,)
        assert goal not in values
        for i in range(n):
            assert any(row[:i]+row[i+1:] == goal[:i]+goal[i+1:] for row in values)
        print("Minimal failure mod", modulus, "length", n, "image size", len(values))

    points = [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (0, 2), (2, 2)]
    weights = (3, -4, 1, -4, 4, 1)
    assert all(sum(x*y for x,y in zip(weights, col)) == col[-1]
               for col in zip(*(quadratic(s,t) for s,t in points)))
    for i, coeff in enumerate([
        (4, -6, -6, 2, 4, 2), (0, -6, 0, 3, 3, 0), (0, -6, 0, 6, 0, 0),
        (0, 0, -6, 0, 3, 3), (0, 0, 0, 0, 3, 0), (0, 0, -6, 0, 0, 6)
    ]):
        for j, (s,t) in enumerate(points):
            y = sum(x*z for x,z in zip(coeff, quadratic(s,t)))
            assert y == (12 if j == 6 else 12//weights[i] if j == i else 0)
    print("Integral seven-point relation and proper-sublist lifts verified.")


def main():
    helly()
    p, c = build([0]), build(PHASES)
    assert (len(ALL), len(KEPT), len(p), len(c)) == (42, 39, 7, 22)
    for col in p+c:
        assert not any(col.get(slot) for slot in MARKS[1:])
        assert sum(col.get(x, 0) for x in (("G", 1), ("E", 2), ("b", 4))) == 0
    assert certify(({s: x for s, x in v.items() if s[0] in BAD} for v in c))[0] == 16

    for cols, dim, moved in [(p, 7, 4), (c, 22, 15)]:
        assert certify(rooted(cols))[0] == dim
        assert certify(rooted(cols, True))[0] == moved
    print("Primitive columns and root-zero dimensions 3, 7. Visible bad span 16.")

    a, b = list(rooted(p)), list(rooted(c))
    for families, expected in [([a, a], 537), ([a,b], 1110), ([a,b,a], 52738)]:
        rank, peak = certify(arms(families))
        assert rank == expected
        print("Arms", [len(u) for u in families], "rank", rank, "largest entry", peak)

    dims = [7*39**2, 22*39**2, 7*39**2]
    common = 3*7*3
    pair = {(0,1): 21*39, (0,2): 9*39, (1,2): 21*39}
    planes = sum(dims)-sum(pair.values())+common-52738
    exclusive = [d-sum(x for ij,x in pair.items() if i in ij)+common-planes
                 for i,d in enumerate(dims)]
    assert planes == 92 and exclusive == [9448, 31795, 9448]
    print("Three-slot multiplicities", exclusive, [x-common for x in pair.values()],
          common, "planes", planes)

    # Accumulate the one-spectator pieces, separating all pairs.
    totals = [0, 0, 0]
    for i, j in combinations(range(3), 2):
        overlap = pair[i,j]//39
        for h in (i, j):
            totals[h] += dims[h]//39-overlap
    assert totals == [516, 1674, 516]
    assert sum(totals)+sum(pair.values())//39 == 2757
    assert 9448+516+7 == 9971
    assert 52738+2757+36 == 55531
    print("One-spectator exclusive multiplicities", totals)


if __name__ == "__main__":
    main()
