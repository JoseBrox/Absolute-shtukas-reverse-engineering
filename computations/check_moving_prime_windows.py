"""Exact finite checks of the local interpolation and budget formulas in AP-006.7."""

from fractions import Fraction as Q
from itertools import product
from math import floor
from random import Random


rng = Random(630067)


def points(steps):
    bounds = sorted({Q(), Q(1)} | {s - floor(s) for s in steps})
    for left, right in zip(bounds, bounds[1:]):
        yield (left + right) / 2, right - left


def phase_check():
    """A chain in a split free lattice, and two lines of arbitrary contact."""
    for _ in range(500):
        e = Q(rng.randint(1, 25), rng.randint(1, 17))
        weights = [Q(rng.randint(-12, 12), 5) for _ in range(5)]
        anchor = Q(rng.randint(-16, 16), 6)
        center = Q(rng.randint(-12, 12), 7)
        width = Q(rng.randint(0, 18), 6)
        contact = rng.randint(0, 12)
        breaks = [e * t for t in (weights + [anchor, center, center + width])]
        positive = negative = loss = Q()
        for phase, dx in points(breaks):
            coordinates = [floor(phase - e * t) for t in weights]
            origin = floor(phase - e * anchor)
            positive += dx * sum(max(origin - v, 0) for v in coordinates) / e
            negative += dx * sum(max(v - origin, 0) for v in coordinates) / e
            depth = floor(phase - e * center) - floor(phase - e * (center + width))
            loss += dx * min(contact, depth) / e
        assert positive == sum(max(t - anchor, 0) for t in weights)
        assert negative == sum(max(anchor - t, 0) for t in weights)
        assert loss == min(width, Q(contact) / e)


def value(slopes, t):
    return sum(s * min(1, max(0, t - j)) for j, s in enumerate(slopes))


def budgets():
    # The integer costs permit independent exhaustive maximization in cost units.
    table = []
    for _ in range(50):
        prices = [rng.randint(1, 4) for _ in range(3)]
        slopes = [sorted((Q(rng.randrange(9), 8) for _ in range(5)), reverse=True)
                  for _ in prices]
        breaks = sorted({Q(), Q(1)} | set().union(*slopes))
        costs = [[w * value(row, Q(c, w)) for c in range(13)]
                 for w, row in zip(prices, slopes)]
        for h in range(1, 13):
            opt, spent = max((sum(costs[i][v] for i, v in enumerate(allocation)), allocation)
                             for allocation in product(range(h + 1), repeat=3)
                             if sum(allocation) == h)
            layers = sum((y - x) * min(h, sum(
                w * sum(s > x for s in row) for w, row in zip(prices, slopes)))
                         for x, y in zip(breaks, breaks[1:]))
            assert opt == layers
            table.append((prices, slopes, h, spent, opt))
            # The rational mixture of two distinct depth choices cannot beat this.
            first = Q(rng.randrange(6), 5)
            splittings = [[Q(rng.randrange(6), 5) for _ in prices] for _ in range(2)]
            for row, u, v in zip(slopes, *splittings):
                assert (first * value(row, u) + (1 - first) * value(row, v)
                        <= value(row, first * u + (1 - first) * v))

        # One place, simultaneously, for the last twelve different budgets.
        requests = table[-12:]
        average = [sum(Q(spent[i], 12 * h * prices[i])
                       for _, _, h, spent, _ in requests) for i in range(3)]
        assert sum(w * d for w, d in zip(prices, average)) == 1
        for _, _, h, _, opt in requests:
            assert sum(w * value(row, d * 12 * h)
                       for w, row, d in zip(prices, slopes, average)) >= opt
    print(len(table), "budgets passed by exhaustive allocation, layers and pooling")


if __name__ == "__main__":
    phase_check()
    print("500 exact common-phase checks passed")
    budgets()
