"""Finite torsion incidence and marked-fiber tests for the translated-point construction."""
from collections import Counter
from math import comb, gcd


NODES = list(range(-2, 4))
COEFS = {m: (-1) ** (3 - m) * comb(5, m + 2) for m in NODES}


def mul(n, value, modulus):
    return tuple(n * x % modulus for x in value)


def add(a, b, modulus):
    return tuple((x + y) % modulus for x, y in zip(a, b))


def check():
    count = 0
    for power in range(5):
        assert sum(COEFS[m] * m**power for m in NODES) == 0
        count += 1
    assert sum(COEFS[m] * ((-1) ** (m % 2)) for m in NODES) == -32
    assert sum(COEFS[m] * m**4 for m in NODES if m % 2) == 96
    count += 2
    for hecke in (1, 5, 7, 11):
        n = 6 * hecke
        labels = [(n // 2, 0), (0, n // 2), (n // 2, n // 2)]
        for x in range(n):
            for y in range(n):
                point = (x, y)
                if gcd(gcd(x, y), n) != 1:
                    continue
                selected = mul(3 * hecke, point, n)
                for label in labels:
                    scaled = [m for m in NODES if add(label, mul(m * hecke, point, n), n) == (0, 0)]
                    assert scaled == ([3] if label == selected else [])
                    count += 1
                    if hecke > 1:
                        unscaled = [m for m in NODES if add(label, mul(m, point, n), n) == (0, 0)]
                        assert unscaled == []
                        count += 1
    for p in (3, 5, 7, 11, 13):
        displacements = Counter()
        for gen in [(1, n) for n in range(p)] + [(0, 1)]:
            for j in range(p):
                displacements[mul(j, gen, p)] += 1
        assert len(displacements) == p**2
        assert displacements.pop((0, 0)) == p + 1 and set(displacements.values()) == {1}
        count += 2
    return count


if __name__ == '__main__':
    print(f'{check()} exact finite marked torsion incidence, difference and residue checks passed.')
