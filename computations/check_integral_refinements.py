"""Exact checks for AP-006.6. Standard library only."""

from fractions import Fraction
from itertools import permutations, product
from math import prod


def check_matching():
    """An upper bound on the squared amplitude error, using no square roots."""
    upper = Fraction()
    n = 8192
    raw = [Fraction(1, h) for h in range(1, n + 1)]
    for period in ((1, 3), (0, 0, 3), (1, 1, 22), (1, 2, 0, 5), (0, 0, 0, 1)):
        factors = [Fraction(len(period) * k, sum(period)) for k in period]
        mixed = sorted((factors[i % len(period)] * x for i, x in enumerate(raw)),
                       reverse=True)
        bound = sum(abs(a - b) for a, b in zip(raw, mixed)) / sum(raw)
        assert bound < Fraction(1, 3)
        upper = max(upper, bound)
    # Display an upper rounding, without converting to floating point.
    print("Squared harmonic matching error at N = 8192 is at most",
          (upper.numerator * 1000 + upper.denominator - 1) // upper.denominator,
          "thousandths")


letters = tuple(range(3))
sym = tuple(permutations(letters))
identity = sym[0]
inverse = {g: tuple(g.index(i) for i in letters) for g in sym}
multiply = {(a, b): tuple(a[b[i]] for i in letters) for a in sym for b in sym}


def act(g, state):
    x, z = state
    return (tuple(t[i] for t, i in zip(g, x)),
            tuple(multiply[t, h] for t, h in zip(g, z)))


def spread(cells, group):
    return tuple(identity if i is None else group[i] for i in cells)


def chart(cells):
    """Match one representative per cell, extending over the free orbits."""
    p = max(cells) + 1
    source = tuple(range(p)) + (None,) * (3 - p)
    first = tuple(cells.index(i) for i in range(p))
    order = first + tuple(i for i in letters if i not in first)

    def convert(state):
        _, z = state
        motion = z[:p]
        # Removing the motion at the source gives a unique orbit representative.
        x0, z0 = act(spread(source, tuple(inverse[t] for t in motion)), state)
        x1 = tuple(x0[order.index(i)] for i in letters)
        z1 = tuple(z0[order.index(i)] for i in letters)
        result = act(spread(cells, motion), (x1, z1))
        assert tuple(result[0][i] for i in first) == state[0][:p]
        return result

    states = tuple(product(product(letters, repeat=3), product(sym, repeat=3)))
    forward = {s: convert(s) for s in states}
    backward = {v: k for k, v in forward.items()}
    assert len(backward) == len(states)
    # Two generators in each factor of the nonabelian product.
    for j in range(p):
        for t in (sym[1], sym[2]):
            g = tuple(t if i == j else identity for i in range(p))
            a, b = spread(source, g), spread(cells, g)
            for s in states:
                assert forward[act(a, s)] == act(b, forward[s])
    return forward, backward


def check_charts():
    whole = chart((0, 0, 0))
    left = chart((0, 0, 1))
    right = chart((0, 1, 1))
    leaves = chart((0, 1, 2))

    def move(a, b, point):
        return b[1][a[0][point]]

    for s in whole[0]:
        target = move(whole, leaves, s)
        for middle in (left, right):
            assert move(middle, leaves, move(whole, middle, s)) == target
        for g in sym:
            origin = act((g, identity, identity), s)
            assert move(whole, leaves, origin) == act((g, g, g), target)

    def fixed_raw(g):
        return prod(sum(t[i] == i for i in letters) for t in g)

    assert fixed_raw((sym[1], identity, identity)) == 9
    assert fixed_raw((sym[1],) * 3) == 1
    print(len(whole[0]), "states passed conjugacy and both refinement routes")


if __name__ == "__main__":
    check_matching()
    check_charts()
