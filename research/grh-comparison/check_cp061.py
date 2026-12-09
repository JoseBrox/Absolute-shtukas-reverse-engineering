"""Finite tests for CB70–71 and GT33. Python 3 standard library."""
from fractions import Fraction
from itertools import product
from math import comb, factorial, gcd


def valuation(n, p):
    if n == 0:
        return float('inf')
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def bernoulli_values(top):
    values = [Fraction(1)]
    for n in range(1, top + 1):
        values.append(-sum(comb(n + 1, i) * v for i, v in enumerate(values)) / (n + 1))
    return values


def cyclotomic():
    levels = [(5, 6), (7, 4), (11, 3), (37, 3), (59, 2), (67, 2)]
    B = bernoulli_values(max(n * (p - 1) for p, n in levels))
    count = 0
    for p, n in levels:
        modulus = p**n
        for k in sorted({4, 8, 14, p + 1, 2 * p + 6, 1048}):
            if k % (p - 1) == 0 or pow(2, k, p) == 1:
                continue
            m = -k % (p - 1)
            t = (-k - m) // (p - 1)
            moments = []
            for i in range(n):
                index = m + i * (p - 1)
                value = (2**index - 1) * (1 - p**(index - 1)) * B[index] / index
                moments.append(value.numerator * pow(value.denominator, -1, modulus) % modulus)
            value = 0
            for j in range(n):
                assert moments[0] % p**j == 0
                value += (-1)**j * comb(-t + j - 1, j) * moments[0]
                moments = [b - a for a, b in zip(moments, moments[1:])]
            # The derivative of the Coleman measure gives the alternating
            # Mazur distribution; for order use its unit smoothing at 2.
            residue = sum((-1)**x * pow(x, -k - 1, modulus)
                          for x in range(1, modulus) if x % p) * pow(2, -1, modulus)
            order = min(n, valuation(value % modulus, p))
            assert order == min(n, valuation(residue % modulus, p))
            if p == 37 and k in (4, 1048):
                assert order == {4: 1, 1048: 2}[k]
                print(f'p={p}, weight={k}, N={n}, moment={value % modulus}, alternate={residue % modulus}, order={order}')
            count += 1
    return count


def pencil():
    count = 0
    for p in (2, 3, 5):
        for a, b, d in product(range(3), range(3), range(1, 5)):
            # Columns (p^a,0),(d,p^b). Projecting the sheared lattice
            # gives the proved exponent; independently solve the congruence
            # p^a | (d-u p^b)t by enumerating every possible t mod p^a.
            for u in range(-4, 5):
                e = min(a, valuation(d - u * p**b, p))
                ts = [t for t in range(1, p**a + 1) if t*(d-u*p**b) % p**a == 0]
                assert p**b * gcd(*ts) == p**(a+b-e)
                count += 1
    for rank, left, right in product(range(4), [(), (2,), (1, 3)], [(), (2, 4), (3,)]):
        old = 0
        for n in range(1, 7):
            value = n * rank + sum(min(n, v) for v in left + right)
            step = value - old
            assert step == rank + sum(v >= n for v in left + right)
            if step == rank:
                assert max(left + right, default=0) < n
            old = value
            count += 1
    return count


def dwork():
    count = 0
    for p, w in product((2, 3, 5, 7, 11), range(1, 18)):
        # Legendre valuation via factorial for small full-ring examples.
        for i, n in product(range(1, 7), range(3)):
            assert valuation(factorial(i * p**n) // factorial(i), p) == i * (p**n - 1) // (p-1)
            count += 1
        costs = [(n+1)*w-p**n for n in range(12)]
        top = max(costs)
        loc = [n for n, val in enumerate(costs) if val == top]
        assert len(loc) <= 2 and max(loc)-min(loc) == len(loc)-1
        if len(loc) == 2:
            assert (p-1)*p**loc[0] == w
        count += 1
    return count


if __name__ == '__main__':
    print(f'Cyclotomic comparisons={cyclotomic()}, pencil and growth cases={pencil()}, Dwork cases={dwork()}')
