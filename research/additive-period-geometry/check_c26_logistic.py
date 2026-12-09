"""Exact finite checks for the excess identity and integer row constraints."""

from fractions import Fraction
from itertools import combinations, product
from math import gcd, prod


def factors(n):
    out = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        out[n] = 1
    return out


def rad(fs):
    return prod(fs)


def check_excess():
    pool = (3, 5, 7, 11, 13)
    A = prod(pool)
    eligible = {x: factors(x) for x in range(3, 1200, 2)}
    eligible = {x: f for x, f in eligible.items() if set(f) <= set(pool)}
    cases = levels = 0
    for (a, fa), (c, fc) in combinations(eligible.items(), 2):
        if gcd(a, c) != 1:
            continue
        b = c - a
        fb = factors(b)
        outside = {p: d for p, d in fb.items() if p != 2}
        repeated = prod(p ** (d - 1) for p, d in outside.items())
        R = rad(fa) * rad(fb) * rad(fc)
        V = c // b  # exact conservative rational lower bound on c/b
        for u in range(1, fb[2] + 1):
            Q = 2**u
            certified = Fraction(V * Q, A * 2)
            actual = Fraction(c, R)
            excess = Fraction(c, V * b) * (A // (rad(fa) * rad(fc)))
            excess *= 2 ** (fb[2] - u) * repeated
            assert actual / certified == excess
            assert repeated <= min(actual / certified, Fraction(b, Q))
            cases += 1
        for q in (1, 2, 3):
            # The maximum possible tail is reached when each intrinsic
            # order is infinite, independently of any cyclotomic formula.
            max_tail = prod(p ** max(d - q, 0) for p, d in outside.items())
            assert max_tail <= repeated
            levels += 1
    return cases, levels


def check_integer_rows():
    # Three rows of an order-four Hadamard matrix. Every null vector is
    # a multiple of the fourth orthogonal sign vector.
    D = ((1, 1, 1, 1), (1, -1, 1, -1), (1, 1, -1, -1))
    weights = (1, 2, 3, 2)
    modulus, cases, nonzero = 25, 0, 0
    for m in product(range(-6, 7), repeat=4):
        x = tuple(u * v for u, v in zip(weights, m))
        norm = sum(map(abs, x))
        if norm >= modulus:
            continue
        y = tuple(sum(a * b for a, b in zip(row, x)) for row in D)
        assert all(t % modulus == 0 for t in y) == all(t == 0 for t in y)
        cases += 1
        if all(t == 0 for t in y) and norm:
            assert 4 * sum(t * t for t in x) == norm**2
            nonzero += 1
    return cases, nonzero


if __name__ == "__main__":
    cases, levels = check_excess()
    rows, nonzero = check_integer_rows()
    print(f"{cases} exact deficit identities; {levels} worst-tail caps; "
          f"{rows} congruence/row checks ({nonzero} nonzero kernel vectors).")
