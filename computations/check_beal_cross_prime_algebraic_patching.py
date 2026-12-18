#!/usr/bin/env python3
"""Exact controls for CRT field approximation, the global kernel and the actual two-slot conductor."""
from fractions import Fraction
from itertools import product
from math import gcd


def centered_crt(conditions):
    x, n = 0, 1
    for a, m in conditions:
        assert gcd(n, m) == 1
        x += n * (((a - x) * pow(n, -1, m)) % m)
        n *= m
    return (x + n // 2) % n - n // 2


def vp(x, p):
    if not x:
        return float("inf")
    t = 0
    while x % p == 0:
        t += 1
        x //= p
    return t


# A connected degree-two number field with completion Q_2(sqrt(2)),
# a selected Q_3 completion (and a filler), and Eisenstein at 5.
b = centered_crt([(0, 16), (-1, 3), (0, 25)])
c = centered_crt([(-2, 16), (0, 3), (5, 25)])
assert b % 16 == 0 and c % 16 == 14 and 4 > vp(8, 2)
assert (b % 3, c % 3) == (2, 0)
assert {(r, (2 * r + b) % 3) for r in range(3) if (r*r+b*r+c) % 3 == 0} == {(0, 2), (1, 1)}
assert b % 5 == 0 and vp(c, 5) == 1

# X=[sqrt(2)] has theta_1 X=2 (slot a), theta_0 X=sqrt(2) (slot b).
# Denote local evaluation pair by (u, V+W sqrt(2)).
def evaluate(A, B, C):
    return A + 2 * B + 4 * C, A + 2 * C, B


def from_pair(u, V, W):
    assert (u - V) % 2 == 0
    C = (u - V - 2*W) // 2
    return V - 2*C, W, C


num = 0
for coeffs in product(range(-5, 6), repeat=3):
    u, V, W = evaluate(*coeffs)
    assert (u - V) % 2 == 0
    assert from_pair(u, V, W) == coeffs
    if V == W == 0:
        assert vp(u, 2) >= 1
    num += 1
pairs = 0
for u, V, W in product(range(-5, 6), repeat=3):
    if (u - V) % 2 == 0:
        assert evaluate(*from_pair(u, V, W)) == (u, V, W)
        pairs += 1
assert evaluate(1, 0, 0) == (1, 1, 0)       # x=1.
assert evaluate(2, 0, -1) == (-2, 0, 0)     # xi0; exact forced loss=1.
ua, V, W = evaluate(2, -1, 0)              # xi1; b value 2-sqrt(2).
assert ua == 0 and min(vp(V, 2), Fraction(1, 2) + vp(W, 2)) == Fraction(1, 2)
colorings = [t for t in product(range(2), repeat=3) if t[0] != t[1] and t[0] != t[2]]
assert len(colorings) == 2 and all(t[1] == t[2] for t in colorings)

# Shape of one honest lattice with separate pieces at a,b,c. Coordinates are
# (u,V,W,w) on Z x Z[sqrt(2)] x Z, u == V (mod 2).
# The exact kernel of the common algebraic row w=0 admits CRT in its three
# free coordinates (n,V,W), where u=V+2n; no mod approximation is used for w.
kernel_controls = 0
for local2, local3 in product(product(range(-1, 2), repeat=3), repeat=2):
    n, V, W = [centered_crt([(a, 8), (b, 27)]) for a, b in zip(local2, local3)]
    y = (V + 2*n, V, W, 0)
    assert (y[0] - y[1]) % 2 == 0 and y[3] == 0
    for c2, c3, coord in zip(local2, local3, (n,V,W)):
        assert (coord - c2) % 8 == 0 and (coord - c3) % 27 == 0
    kernel_controls += 1

# Arbitrary CRT precision is insufficient for the two exact parameter lines:
# E_2=2x+y and E_3=3x+y; det([[2,1],[3,1]])=-1.
assert 2*1 - 3*1 == -1
for h in range(1, 25):
    y = centered_crt([(-2, 2**h), (-3, 3**h)])
    assert (2 + y) % 2**h == 0 and (3 + y) % 3**h == 0
    assert (2 + y) or (3 + y)

# Connected normalized two-jet sample x=-6(1+epsilon), y=6,
# native epsilon=xi/p. Multiplication by r=1+xi/p kills both grades.
for p in (2, 3):
    r0, r1 = 1, Fraction(1, p)
    x0, x1, y0, y1 = -6, -6*r1, 6, 0
    assert x1.denominator == 1
    assert x0 + r0*y0 == x1 + r0*y1 + r1*y0 == 0
    assert vp(y0, p) == 1

print(f"F(X)=X^2{b:+}*X{c:+}; {num} polynomial / {pairs} pair controls; "
      f"{len(colorings)} forbidden two-colorings; {kernel_controls} exact kernel lifts; "
      "24 precision-vs-exact parameter tests; 2 normalized native-jet controls")
