"""Exact sample calculations and the cutoff exponents for IR31."""
from fractions import Fraction as F
from math import isqrt, gcd
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "CP-IR30"))
from check_cubic import model, size_interval


def radical(n):
    r = 1
    d = 2
    while d*d <= n:
        if n % d == 0:
            r *= d
            while n % d == 0:
                n //= d
        d += 1 if d == 2 else 2
    return r*n


def exponents():
    # q=Z^a, X=Z^(3/13). Evaluate the powers of Z at the transition.
    a = F(4, 13)
    assert (1 + 2*a)/7 == F(3, 13)
    assert -F(1, 7) + F(17, 14)*a == F(3, 13)
    assert (1-a)/3 == F(3, 13)
    assert -F(1, 3) + F(4, 3)*F(2, 5) == F(1, 5)
    assert -F(1, 6) + F(1, 3)*F(3, 13) + a < F(3, 13)
    assert F(2, 3)*(1-F(3, 13)) == F(20, 39)
    assert F(2, 3)*(1-F(6, 13)) == F(14, 39)


def test(n):
    d = 3**n
    x = isqrt(d)
    checked = squarefree = minima = 0
    for gap in range(x, 2*x+1):
        if (d-gap) % 32 != 16 or gap % 3 == 0:
            continue
        a, b, c, t, z = model(d, 3, gap)
        assert gcd(gap, d) == 1
        checked += 1
        ra, rb, rc = map(radical, (a, b, c))
        conductor = ra*rb*rc
        if a == 4*ra and b == rb and c == rc:
            squarefree += 1
            assert conductor*4 == a*b*c
        # The distance to the chosen lift has upper bound S_lift*w
        # with w <= 1/pi < 1/3. Other lifts differ by 4N/H.
        _, high = size_interval(t, z)
        step = F(4*conductor, d*c)
        if 2*high/3 < step:
            minima += 1
        elif a == 4*ra and b == rb and c == rc:
            raise AssertionError((n, gap))
    print(dict(n=n, admissible=checked, fully_squarefree=squarefree, unique=minima))


if __name__ == "__main__":
    exponents()
    for n in (6, 8, 10, 12):
        test(n)
