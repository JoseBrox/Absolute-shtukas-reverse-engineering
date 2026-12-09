"""Exact finite checks of prime-depth packing, realization, and the anchor-one lemma."""
from fractions import Fraction
from math import gcd, prod
from random import Random


def prime_factors(number):
    factors = {}
    divisor = 2
    while divisor * divisor <= number:
        while number % divisor == 0:
            factors[divisor] = factors.get(divisor, 0) + 1
            number //= divisor
        divisor += 1
    if number > 1:
        factors[number] = 1
    return factors


def max_depth(prime, bound):
    power, depth = 1, 0
    while power * prime <= bound:
        power *= prime
        depth += 1
    return depth


def check_packing():
    # Exponentiate all logarithms. The integer objective is exp(n times the mean).
    rng = Random(53)
    count = 0
    for bound in (20, 75, 182, 291):
        factors = [None] + [prime_factors(m) for m in range(1, bound + 1)]
        primes = [p for p in range(3, bound + 1, 2) if len(factors[p]) == 1 and p in factors[p]]
        for band_size in (3, 5, 6):
            for threshold, moderate in ((2, 1), (3, 1), (3, 2)):
                for _ in range(3):
                    # A weight of order > the maximal feasible depth also models infinity.
                    orders = {p: [rng.randrange(10) for _ in range(band_size)] for p in primes}

                    def benefit(prime, depth):
                        if prime == 2 or depth < threshold:
                            return 0
                        return sum(max(0, min(order, depth) - moderate) for order in orders[prime])

                    obj = [0] + [prod(p ** benefit(p, d) for p, d in factors[m].items())
                                 for m in range(1, bound + 1)]
                    integer_max = max(obj)
                    triple_max = max(obj[a] * obj[c-a] * obj[c]
                                     for c in range(2, bound + 1)
                                     for a in range(1, c//2 + 1) if gcd(a, c) == 1)
                    assert integer_max <= triple_max <= integer_max**3
                    for delta in (Fraction(1, 4), Fraction(2, 3), Fraction(4, 5)):
                        u, v = delta.numerator, delta.denominator
                        # capacity is exp(C_delta)
                        capacity = 1
                        for p in primes:
                            depths = range(threshold, max_depth(p, bound) + 1)
                            best = max((d for d in depths if benefit(p, d)*v >= u*d*band_size), default=0)
                            capacity *= p**best
                        assert triple_max**(2*v) >= min(capacity**2, bound)**(u*band_size)
                        assert triple_max**v <= bound**(3*u*band_size) * capacity**(v*band_size)
                        count += 1
    return count


def check_anchor():
    # Complete precision-5 layer counts and adjacent-lift tests for many analytic models.
    checked = 0
    for p in (3, 5, 7):
        precision = 5
        modulus = p**(precision-1)
        for u in range(1, p):
            for slope in range(p):
                for quad in (0, 1, p-1):
                    # F(pz)/p = u + slope*z + p*quad*z^2 + p^2*z^3.
                    values = [(u + slope*z + p*quad*z*z + p*p*z**3) % modulus
                              for z in range(modulus)]
                    for e in range(1, precision):
                        good = [i for i, value in enumerate(values) if value % p**e == 0]
                        assert len(good) == (p**(precision-1-e) if slope else 0)
                        if good:
                            assert all((i-good[0]) % p**e == 0 for i in good)
                        checked += 1
                    # Orientation at positive arithmetic weights on one tame branch.
                    residues = {((pow(1+p,-(2+(p-1)*i)-1,p*modulus)-1)//p) % modulus
                                for i in range(modulus)}
                    assert len(residues) == modulus
    return checked


def check_fibers():
    count = 0
    for c in range(2, 800):
        c_profile = prime_factors(c)
        for a in range((c+2)//3, (2*c)//3+1):
            if gcd(a, c) != 1:
                continue
            b = c-a
            expected = {**prime_factors(a), **prime_factors(b), **c_profile}
            assert prime_factors(a*b*c) == expected
            for p, d in expected.items():
                if p != 2:
                    assert (a*a+a*b+b*b) % p and max_depth(p, p**d) == d
            count += 1
    return count


def check_simultaneous_compression():
    comparisons = 0
    factors = {v: prime_factors(v) for v in range(1, 1501)}
    for c in range(3, 1501):
        for a in {1, (c-1)//2, max(1, c//3), max(1, c//4)}:
            if gcd(a, c) != 1:
                continue
            profile = {**factors[a], **factors[c-a], **factors[c]}
            profile.pop(2, None)
            compressed = {p: d//3 for p, d in profile.items()}
            denominator = prod(p**e for p, e in compressed.items())
            assert denominator <= c
            while 2*denominator <= c:
                denominator *= 2
            assert c < 2*denominator
            for lower, upper in ((3, 6), (4, 8), (6, 12)):
                moderate = 1 if lower == 3 else 2
                low, high = (lower//2+1)//3, (upper-1)//3
                old_mid = prod(p**d for p, d in profile.items() if lower < 2*d and d < upper)
                new_mid = prod(p**e for p, e in compressed.items() if low <= e <= high)
                assert old_mid**lower <= new_mid**(3*lower)*c**12
                for weight in range(3):
                    def factor(p, d):
                        # One fixed order per (prime,weight), shared between both fibers.
                        return max(0, min((p+weight)%7, d)-moderate)
                    old_tail = prod(p**factor(p, d) for p, d in profile.items() if d >= upper)
                    new_tail = prod(p**factor(p, e) for p, e in compressed.items() if e >= upper//3)
                    assert old_tail**upper <= new_tail**(3*upper)*c**(3*(2*moderate+2))
                    comparisons += 1
    return comparisons


if __name__ == '__main__':
    print('Exact packing comparisons:', check_packing())
    print('Anchor-one Hensel layer counts:', check_anchor())
    print('Balanced primitive fibers:', check_fibers())
    print('Simultaneous weight/window comparisons:', check_simultaneous_compression())
