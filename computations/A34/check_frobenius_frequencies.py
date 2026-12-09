"""Distribution of the primitive mixed Frobenius bit at p == -1 modulo 2^N."""
from collections import Counter
from itertools import product
from math import prod

UNITS = (-1, 2, 3, 5, 7, 17, 43)
LAM, MU = 1290, 25585
PAIRS = ((1, -1190), (-34, 1), (1, -714), (-510, 1))


def squareclass_mask(n):
    v = int(n < 0)
    n = abs(n)
    for i, p in enumerate(UNITS[1:], 1):
        while n % p == 0:
            n //= p
            v ^= 1 << i
    assert n == 1
    return v


def count_patterns():
    counts = {}
    for coeff in product(range(2), repeat=4):
        a,b = (prod(pair[j] for take,pair in zip(coeff,PAIRS) if take)
               for j in (0,1))
        D = a*b
        detected = 0
        for odd_bits in range(32):
            # -1 is a nonsquare and 2 is a square at all selected primes.
            frobenius = 1 | (odd_bits << 2)
            chi = lambda n: (squareclass_mask(n) & frobenius).bit_count() & 1
            mixed = chi(D) ^ ((1^chi(MU))*chi(a)) ^ ((1^chi(LAM))*chi(b))
            detected += mixed
        counts[coeff] = detected
    return counts


if __name__ == '__main__':
    counts = count_patterns()
    assert Counter(counts.values()) == {0:1, 8:10, 12:4, 16:1}
    assert counts[(1,1,1,1)] == 8
    print('Among the fifteen nonzero residual masks, ten detect 8/32, '
          'four detect 12/32, and one detects 16/32.')
