"""Exact finite check of the counting in IR9.1 on synthetic precursor pools."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt


def primes_between(low, high):
    return [p for p in range(low, high + 1)
            if all(p % divisor for divisor in range(2, isqrt(p) + 1))]


def multiplicative_order(value, prime):
    power = value
    for order in range(1, prime):
        if power == 1:
            return order
        power = power * value % prime
    raise AssertionError((value, prime))


def valuation(value, prime):
    assert value
    result = 0
    while value % prime == 0:
        value //= prime
        result += 1
    return result


def main():
    ratios = [(a, c) for c in range(2, 39) for a in range(1, c) if gcd(a, c) == 1]
    exponents = (3, 5, 7, 11)
    shift = 2
    active = {w: {i for i, (a, c) in enumerate(ratios) if (a + c + w) % 4}
              for w in exponents}
    assert all(2 * len(indices) >= len(ratios) for indices in active.values())
    orders = {2**j * w: w for w in exponents for j in range(shift + 1)}
    totients = {m: sum(gcd(k, m) == 1 for k in range(1, m + 1)) for m in orders}
    primes = primes_between(47, 199)
    bucket_count = off_diagonal_count = max_depth = 0
    for p in primes:
        buckets = defaultdict(lambda: defaultdict(list))
        diagonal_budget = 0
        for i, (a, c) in enumerate(ratios):
            order = multiplicative_order(a * pow(c, -1, p) % p, p)
            w = orders.get(order)
            if w is None or i not in active[w]:
                continue
            u = 2**shift * w
            depth = valuation(c**u - a**u, p)
            diagonal_budget += depth
            max_depth = max(max_depth, depth)
            for r in range(1, depth + 1):
                modulus = p**r
                residue = a * pow(c, -1, modulus) % modulus
                buckets[w, r, order][residue].append(i)

        pair_layers = set()
        cross_charges = Counter()
        energy = Fraction()
        collisions = 0
        for (_, depth, order), root_classes in buckets.items():
            assert len(root_classes) <= totients[order]
            size = sum(map(len, root_classes.values()))
            energy += Fraction(size**2, totients[order])
            collisions += sum(len(indices)**2 for indices in root_classes.values())
            for indices in root_classes.values():
                for i, j in combinations(indices, 2):
                    # Indices are in original ordered-pool order in every class.
                    assert (depth, i, j) not in pair_layers
                    pair_layers.add((depth, i, j))
                    cross_charges[i, j] += 1
        for (i, j), count in cross_charges.items():
            a, c = ratios[i]
            b, d = ratios[j]
            determinant = a*d - b*c
            assert count <= valuation(determinant, p)
        assert energy <= collisions == diagonal_budget + 2 * len(pair_layers)
        bucket_count += len(buckets)
        off_diagonal_count += len(pair_layers)

    assert max_depth > 1 and off_diagonal_count > 0
    print(f'Ratios: {len(ratios)}, active sizes: {[len(active[w]) for w in exponents]}')
    print(f'Tested {len(primes)} primes in [47, 199], {bucket_count} nonempty exponent/order/layer buckets')
    print(f'Checked {off_diagonal_count} distinct unordered pair layers, maximum contact depth {max_depth}')


if __name__ == '__main__':
    main()
