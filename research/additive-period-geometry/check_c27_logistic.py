"""Finite exact checks for exponential concentration, full layers, and added modulus."""

from fractions import Fraction
from itertools import product
from math import gcd, prod


def check_difference_body():
    # Integer slice of a symmetric slab, with an exponential sublevel condition.
    points = [v for v in product(range(-2, 3), repeat=5)
              if abs(sum(v)) <= 1 and sum(4**abs(x) for x in v) <= 35]
    result = set()
    count = 0
    for u in points:
        for v in points:
            x = tuple(abs(a-b) for a,b in zip(u,v))
            bound = sum(4**abs(a) + 4**abs(b) for a,b in zip(u,v))
            assert 2*sum(2**a for a in x) <= bound
            result.add(tuple(sorted(x)))
            count += 1
    return count, result


def check_fractional_scores(profiles):
    count = 0
    for profile in profiles:
        r = len(profile)
        z = sum(2**v for v in profile)
        for weights in product(range(3), repeat=r):
            total = sum(weights)
            if not total:
                continue
            power = sum(v*w for v,w in zip(profile, weights))
            # Jensen with scores w_i/2, in exact exponentiated form.
            assert 2**power * total**total <= (2*z)**total
            count += 1
    return count


def check_layers():
    count = 0
    for p,d,j,kappa,D in product([3,5,7,11,17,37], range(16),
                                 [*range(19),None],
                                 [Fraction(1,13),Fraction(1,4),Fraction(2,3),Fraction(1)],
                                 [1,4,8]):
        cap = d if j is None else min(d,j)
        limit = kappa*p
        high = d >= D and d >= limit and (j is None or j >= limit)
        assert (cap if d >= D else 0) <= limit + d*high
        count += 1
    return count


def check_auxiliary_modulus():
    primes = (3,5,7,11,13)
    Q, extra, modulus = 16, 9*17, 15
    count = 0
    for coordinates in product(range(-7,8), repeat=len(primes)-1):
        m = (0, *coordinates)
        if m[0] % modulus or not any(m):
            continue
        # First testing the truncated and ordinary group homomorphisms.
        regular = prod(pow(p,e,Q) for p,e in zip(primes,m)) % Q
        truncated = prod(pow(p,e,extra) for p,e in zip(primes[1:],m[1:])) % extra
        if regular != 1 or truncated != 1:
            continue
        a = prod(p**e for p,e in zip(primes,m) if e>0)
        c = prod(p**(-e) for p,e in zip(primes,m) if e<0)
        assert gcd(a,c)==1 and gcd(a*c,extra)==1 and (c-a)%(Q*extra)==0
        count += 1
    assert count > 0
    return count


if __name__ == '__main__':
    n, profiles = check_difference_body()
    print('ordered centered-slab pairs', n)
    print('fractional Jensen tests', check_fractional_scores(profiles))
    print('full-layer majorants', check_layers())
    print('auxiliary congruence witnesses', check_auxiliary_modulus())
