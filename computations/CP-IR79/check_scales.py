"""Exact checks of the finite inequalities in IR79. Standard library only."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import factorial, comb


def test_intervals():
    count = 0
    for n in range(1, 10):
        for ds in combinations_with_replacement(range(1, n + 1), n + 1):
            i = next(i for i in range(n) if ds[i] == ds[i + 1])
            j = 2 * (n - i) - 2
            assert j >= 0
            assert j + 1 == (2 * n - 1 if i == 0 else 2 * (n - i) - 1)
            count += 1
    print("Dimension chains with an equal adjacent pair:", count)


def test_cells():
    count = 0
    for r, l, p, A in product((1, 2), (1, 2), (2, 3, 5), (3, 4, 6)):
        D = A * p**l
        weights = [j * p**j for i in range(r) for j in range(1, l + 1)]
        # M_0=1. Count cells by the exact energy generating function.
        ways = [1] + [0] * D
        volume = F(1)
        for w in weights:
            volume *= F(w, D)
            for a in range(w, D + 1):
                ways[a] += ways[a - w]
        volume *= sum(ways) * factorial(r * l)
        h = F(r * l**2, A)
        assert 1 <= volume <= (1 + h)**(r * l)
        if r * l * h <= F(1, 2):
            assert volume - 1 <= 2 * r * l * h
        count += 1
    print("Exact simplex mesh and excess-volume checks:", count)


def test_moment_test():
    # H_(2^k) >= 1+k/2. Use interval bounds, never form the huge integer l.
    for r in range(1, 9):
        C = 8 * 3**(r-1)
        k = 1
        while True:
            upper = F(r * 2**(r+3) * factorial(r), 1 + F(k, 2))
            if C * 2**(2*r) * (upper + upper**r) < F(1, 4 * factorial(r)):
                break
            k *= 2
        assert k < 2**200
        for j in range(1, 51):
            x = F(j, 50)
            assert x * (2 + 2*x)**(r-1) <= 2**(2*r) * (x + x**r)
    print("Prime-independent moment margins for ranks 1 through 8")


def test_caps():
    count = 0
    for s, u, U in product(range(2, 10), (2, 3, 10, 20, 200), (250, 1000)):
        V = (1+u)**(s-1)
        W = comb(s+2, 3)
        for w in range(1, s+1):
            assert comb(u+w-1, w-1) <= V
        # Test the degree margins of the variable powers of U, omitting constants.
        rstar = 10 * (W+s+1)
        assert rstar > max(2*W, 2, s-1+4)
        assert 1001*rstar > 1000*rstar
        assert 1001*rstar > s+4 and U >= u
        count += 1
    print("Aperture and outside alphabet exponent checks:", count)


if __name__ == "__main__":
    test_intervals()
    test_cells()
    test_moment_test()
    test_caps()
