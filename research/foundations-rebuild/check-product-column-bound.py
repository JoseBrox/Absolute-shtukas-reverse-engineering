"""Exact interval checks for the constants in AP-007.29x, section 3."""

from fractions import Fraction as Q
from math import comb


def log_bounds(q):
    """Bound log(q) by the power series for twice the inverse hyperbolic tangent."""
    assert q >= 1
    x = (Q(q) - 1) / (Q(q) + 1)
    n = 240  # All arguments here are at most 40.
    lo = 2 * sum(x ** (2*i + 1) / (2*i + 1) for i in range(n))
    tail = 2 * x ** (2*n + 1) / ((2*n + 1) * (1 - x*x))
    return lo, lo + tail


def entropy_bounds(j):
    """Lower and upper bounds on binary entropy at j/40."""
    if j == 0:
        return Q(0), Q(0)
    p = Q(j, 40)
    a, b = log_bounds(1/p)
    c, d = log_bounds(1/(1-p))
    return p*a + (1-p)*c, p*b + (1-p)*d


def main():
    c = Q("1.38628")
    assert log_bounds(4)[0] > c
    assert log_bounds(2)[1] < Q("0.6932")
    assert log_bounds(5)[1] < Q("1.6095")
    bounds = [46763, 32644, 27148, 23480, 20675, 18376, 16407, 14671]
    values = [entropy_bounds(j) for j in range(9)]
    total = Q(0)
    for j, b in enumerate(bounds, start=1):
        w = Q(b, 10_000)
        assert 40 * (values[j][1] - values[j-1][0]) < w
        assert w > c
        total += sum(w * Q(comb(2*i, i), 4**i * (2*i+1)) * (c/w)**(2*i+1)
                     for i in range(16))
    assert Q(7, 880) * total > Q("0.09806")
    assert (Q("0.09806") - Q("0.6932")/8) / Q("1.6095") > Q("0.007")
    assert Q("0.007") - Q(1, 288) > Q(7, 2000)
    assert Q(1, 1000) + Q(72, 40000) < Q(7, 2000)
    assert Q(7, 2000) - Q(37, 40000) > Q(1, 400)
    print("All rational bounds in AP-007.29x passed.")


if __name__ == "__main__":
    main()
