"""Finite exact checks for the radical-surplus theorem; Python standard library only."""
from fractions import Fraction
from itertools import combinations
from math import gcd, prod


def factor(n):
    factors = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            factors[p] = factors.get(p, 0) + 1
            n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        factors[n] = 1
    return factors


def compare(a, c, u, z):
    """Compare independent factorizations with the exact small-prime identity."""
    assert 0 < a < c and gcd(a, c) == 1
    endpoint_primes = set(factor(a)) | set(factor(c))
    assert all(p <= z for p in endpoint_primes)
    A, C = a ** u, c ** u
    B = C - A
    fs = factor(B)
    assert prod(p ** d for p, d in fs.items()) == B
    assert endpoint_primes.isdisjoint(fs)
    rad = prod(endpoint_primes | set(fs))
    charge = prod(p ** (d - 1) for p, d in fs.items() if p > z)
    full_ratio = Fraction(C, rad * charge)
    small_savings = prod(p ** (d - 1) for p, d in fs.items() if p <= z)
    assert full_ratio == Fraction(C * small_savings, B * prod(endpoint_primes))
    assert Fraction(C, B) >= Fraction(c, u * (c - a))
    for q in (1, 2, 3):
        for T in (q + 1, q + 2):
            cap = prod(p ** (d - q) for p, d in fs.items() if p > z and d >= T)
            assert charge % cap == 0
    return full_ratio, charge


def main():
    pairs = 0
    raises = 0
    positive = 0
    for z in (5, 7, 11):
        smooth = [n for n in range(3, 1501, 2) if max(factor(n)) <= z]
        for a, c in combinations(smooth, 2):
            if gcd(a, c) != 1 or 5 * (c - a) > c:
                continue
            pairs += 1
            before, _ = compare(a, c, 1, z)
            for u in (2, 3):
                after, _ = compare(a, c, u, z)
                assert u * after >= before
                if u == 2:
                    assert after >= before
                positive += after > 1
                raises += 1

    # This non-vacuous positive-surplus example has a repeated prime above z.
    a, c, u, z = 243, 275, 8, 11
    B = c ** u - a ** u
    assert factor(B) == {2: 8, 7: 1, 17: 2, 37: 1, 73: 1, 233: 1, 63054281: 1}
    after, charge = compare(a, c, u, z)
    assert after == Fraction(594701263427734375, 481661813190667074) > 1
    assert charge == 17
    print(f"{pairs} primitive odd smooth pairs, {raises} height transfers, "
          f"{positive} positive discounted ratios among these transfers")
    print(f"Explicit 17-squared example gives exp(Delta-R) = {after}")


if __name__ == "__main__":
    main()
