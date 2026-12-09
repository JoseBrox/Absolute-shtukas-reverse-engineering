"""Finite certificates for the CB75 torsion and regular-prime claims."""
from fractions import Fraction
from math import comb


def point_counts(p):
    parameter = 96 * pow(215, -1, p) % p
    values = [(x * (x - 1) * (x - parameter)) % p for x in range(p)]
    direct = 1 + sum(y*y % p == v for v in values for y in range(p))
    squares = {y*y % p for y in range(1, p)}
    character_sum = sum(0 if v == 0 else 1 if v in squares else -1 for v in values)
    assert direct == p + 1 + character_sum
    return direct, p + 1 - character_sum


def bernoulli_table(stop):
    values = [Fraction(1)]
    for n in range(1, stop + 1):
        values.append(-sum(comb(n+1, j)*values[j] for j in range(n)) / (n+1))
    return values


if __name__ == "__main__":
    assert point_counts(11) == (8, 16)
    assert point_counts(31) == (32, 32)
    # Row actions of E12 and E21 on each possible primitive covector mod 2.
    for a, b in ((1, 0), (0, 1), (1, 1)):
        line = {(0, 0), (a, b)}
        assert (0, a) not in line or (b, 0) not in line
    bernoulli = bernoulli_table(40)
    assert bernoulli[2] == Fraction(1, 6) and bernoulli[12] == Fraction(-691, 2730)
    indices = [(p, m) for p in (3, 5, 7, 17, 43) for m in range(2, p-1, 2)]
    assert len(indices) == 30
    assert all(bernoulli[m].numerator % p for p, m in indices)
    print("Point counts and quadratic-twist counts at 11 and 31: (8,16), (32,32)")
    print("No common dual line for the two nilpotents; 30 Bernoulli indices are units.")
