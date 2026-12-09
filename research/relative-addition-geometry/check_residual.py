"""Finite models for the marked-scalar and prime-power counting propositions."""
from fractions import Fraction
from itertools import product
from math import gcd


def check_scalar():
    checked = 0
    # C = J + Z/p^e, loc(x,y) = (p^a x+y/p^e, p^s x).
    # D is the first summand. P=0 and W is the first local line.
    for p, a, s, e in product((2, 3, 5), range(4), range(4), range(3)):
        mod = p ** max(s, e)
        yscale = mod // p**e
        xscale = mod // p**s
        first_coords = set()
        boundaries_p = set()
        for x, y in product(range(p**s), range(p**e)):
            coord = (p**a * x*xscale + y*yscale) % mod
            first_coords.add(coord)
            if not coord:
                boundaries_p.add(y)
        angle = max(0, s-a)
        loss = max(0, e-angle)
        assert len(first_coords) == p**(angle+loss)
        assert len(boundaries_p) * p**loss == p**e
        checked += 2
    return checked


def check_precision():
    checked = 0
    # If boundary y is primitive, no precision <e+s sees its lift.
    for p, e, s in product((2, 3, 5), range(1, 4), range(4)):
        mod = p**(e+s)
        # p^s x+y/p^e=0 with x measured in units of 1/mod.
        for y in range(p**e):
            if y % p == 0:
                continue
            lifts = range((-y) % p**e, mod, p**e)
            assert all((p**s*(x+y)) % mod == 0 and gcd(x, mod) == 1 for x in lifts)
            checked += 1
    return checked


def first_prime_over(value, cutoff, depth):
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23):
        if p > cutoff and value % p**depth == 0:
            return True
    return False


def check_tail():
    checked = 0
    for limit, Q, eta in product((90, 150, 300), (4, 8, 24), (Fraction(1, 2), Fraction(1))):
        max_m = int(eta * limit / Q)
        triples = [(c-Q*m, Q*m, c) for m in range(1, max_m+1)
                   for c in range(Q*m+1, limit+1)
                   if gcd(c, Q*m) == 1 and Q*m <= eta*c]
        for cutoff, depth in product((3, 5, 7), (2, 3, 4)):
            actual = sum(first_prime_over(a*b*c, cutoff, depth) for a,b,c in triples)
            # Unused primes have p^depth > limit; 23 exceeds sqrt(300).
            upper = sum(3*limit*max_m//p**depth for p in (5,7,11,13,17,19,23)
                        if p > cutoff and p**depth <= limit)
            assert actual <= upper
            checked += 1
    return checked


if __name__ == "__main__":
    print("Scalar identity assertions:", check_scalar())
    print("Sharp finite precision assertions:", check_precision())
    print("Constrained triple-counting inequalities:", check_tail())
