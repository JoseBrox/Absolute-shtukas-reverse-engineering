"""Verify the explicit dyadic witnesses modulo 8, including both signs."""
from math import comb


def log5_mod8(x):
    return next(i for i in range(8) if pow(5, i, 32) == x % 32)


def check(k, sign):
    t = (-1) ** sign * 20
    plus = log5_mod8(1 - t)
    minus = log5_mod8(1 + t)
    h = [(plus * (j == 0) - minus * comb(k, j)) % 8 for j in range(k + 1)]
    assert h[0] % 4 == 2 and h[k] % 2 == 1
    if k & (k - 1):
        assert any(h[j] % 2 for j in range(2, k, 2))
        return 0
    remaining_mid = (-2 * h[k // 2]) % 8
    remaining_last = (-2 * h[k]) % 8
    assert remaining_mid % 4 == 0 and remaining_last % 2 == 0
    x = [sign * h_j for h_j in h]
    x[k // 2 - 1] += 2 * (remaining_mid // 4)
    x[k - 1] += remaining_last // 2
    generators = [(-1, 0, 0), (5, 1, 0), (1, 2, 0), (1, 0, 1)]
    for chi, c2, c in generators:
        c5 = c - 2 * c2 - sign * ((chi - 1) // 2)
        for i in range(k + 1):
            # Lower terms with i-j>=3 carry a factor 8.
            coboundary = (pow(chi, i + 1, 8) - 1) * x[i]
            for j in range(max(0, i - 2), i):
                coboundary += x[j] * comb(k - j, i - j) * (2*c)**(i-j) * pow(chi,j+1,8)
            target = 4 * (i == k) * c2 - 4 * (i == 0) * c - 2 * c5 * h[i]
            assert (coboundary - target) % 8 == 0
    return 1


powers = 0
other = 0
for k in range(4, 513, 4):
    for sign in range(2):
        witnessed = check(k, sign)
        powers += witnessed
        other += 1 - witnessed
print(f"{powers} explicit generator witnesses and {other} parity obstructions")
