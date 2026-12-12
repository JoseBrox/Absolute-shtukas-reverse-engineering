"""Exact Frey model, lift and period enclosures for IR30 and IR31."""
from fractions import Fraction as F
from math import gcd


def model(d, r, gap):
    assert d % 4 == 1 and d > gap > 0 and gap % 2 == 1
    a, b = (d-gap)//2, (d+gap)//2
    assert a % 8 == 0 and b % 4 == 1 and gcd(a, b) == 1
    left, right = b**r, a**r
    height = left + right
    c, rem = divmod(height, d)
    assert rem == 0 and d % r == 0 and c % r == 0 and c % (r*r) != 0
    assert gcd(c, a*b) == 1
    # Compute minimal invariants from the b_i, independently of the roots.
    b2 = left-right
    b4 = -left*right//8
    b6 = 0
    b8 = -((left*right)//16)**2
    c4 = b2*b2-24*b4
    disc = -b2*b2*b8-8*b4**3-27*b6**2+9*b2*b4*b6
    assert c4 == left*left + left*right + right*right
    assert disc * 256 == (left*right*height)**2
    assert disc % 2 == 0 and gcd(c4, disc) == 1
    raw = left - b*c
    assert raw % (a*b) == 0 and raw % 8 == 0 and (raw-left) % c == 0
    assert F(left-raw, height) == F(b, d)
    if r == 3:
        assert raw == a*b*gap and c*4 == d*d + 3*gap*gap
    return a, b, c, F(left, height), F(b, d)


def elliptic(t, k=96):
    """Bounds for P=2K/pi and g=1-E/K by positive geometric tails."""
    term = F(1)
    p = q = term
    for i in range(1, k+1):
        term *= t * F((2*i-1)**2, (2*i)**2)
        p += term
        q -= term / (2*i-1)
    tail = term * t / (1-t)
    assert q > tail
    return p, p+tail, 1-q/p, 1-(q-tail)/(p+tail)


def size_interval(t, z):
    p, pu, g, gu = elliptic(t)
    h, hu, j, ju = elliptic(1-t)
    lower = (g + 1 - ju) / 2 - z
    upper = (gu + 1 - j) / 2 - z
    assert upper >= lower > 0
    # Only Archimedes' bounds 3 < pi < 22/7 are needed here.
    return 3*p*h*lower, F(22, 7)*pu*hu*upper


def orders():
    lengths = []
    for j in range(1, 21):
        u, v = 8*5**j, 7**j
        n = u//2 + u*((pow(2, -1, v)-u//2)*pow(u, -1, v) % v)
        assert n % 8 == 4 and n % 5**j == 0 and (2*n-1) % v == 0
        lengths.append(n.bit_length())
    return len(lengths)


def run():
    count = 0
    for r in (3, 5, 7, 11, 13, 17, 19, 23):
        for n in range(4, 101, 4):
            model(r**n, r, 1)
            count += 1
    print("model checks", count, "CRT systems", orders())
    for n in range(4, 37, 8):
        d = 3**n
        a, b, _, t, z = model(d, 3, 1)
        assert a % 16 == 8 and b % 16 == 9
        lo, hi = size_interval(t, z)
        assert F(8, 5) < lo*d < hi*d < F(9, 5)
        print("n", n, "1000 D S_lift between", lo*d*1000//1, "and", hi*d*1000//1+1)


if __name__ == "__main__":
    run()
