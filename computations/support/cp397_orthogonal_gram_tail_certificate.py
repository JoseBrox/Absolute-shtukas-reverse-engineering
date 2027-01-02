"""Exact certificates for the named CP397 21-node real least section.

Run with Python 3.8+. No external dependencies.
The fixed-prime limits and the moving-mass conclusion are proved in the
companion mailbox note. This checks only their finite modular certificates.
"""

from math import prod

NODES = range(1, 22)
BAD = (2, 5, 13, 17, 29, 37, 41, 61, 101, 113, 181, 197, 257, 401)


def prime_divisors(x):
    out = set()
    d = 2
    while d * d <= x:
        while x % d == 0:
            out.add(d)
            x //= d
        d += 1
    if x > 1:
        out.add(x)
    return out


def root_minus_one(p):
    return next(i for i in range(1, p) if (i * i + 1) % p == 0)


def limit_gram(p, modulus, i):
    """Evaluate the algebraic formula for the limit at p in a test ring.

    Unit decisions refer to the prime p, NOT the test modulus. At split p
    the smaller square root of -1 tags the first embedding; swapping the
    two embeddings swaps the two terms in each real matrix entry.
    """
    assert (i * i + 1) % modulus == 0
    z = {s: [(-r + s * i) % modulus for r in NODES] for s in (1, -1)}
    if p == 2:
        unit_z = {s: [r % 2 == 0 for r in NODES] for s in (1, -1)}
    else:
        ip = root_minus_one(p)
        unit_z = {s: [(-r + s * ip) % p != 0 for r in NODES] for s in (1, -1)}

    inv2 = pow(2, -1, modulus)
    u = {
        s: [
            (pow(z[s][r - 1], 30, modulus)
             * (pow(inv2, 15, modulus) if r % 2 else 1)) % modulus
            if p == 2 or unit_z[s][r - 1] else 0
            for r in NODES
        ]
        for s in (1, -1)
    }

    def term(r, t, s):
        b = z[-s][r] * z[s][t] % modulus
        if unit_z[-s][r] and unit_z[s][t]:
            total = sum(pow(b, j, modulus) for j in range(30)) % modulus
        else:
            total = pow((1 - b) % modulus, -1, modulus)
        return u[s][r] * u[-s][t] * total

    answer = [
        [(term(r, t, 1) + term(r, t, -1)) * inv2 % modulus for t in range(21)]
        for r in range(21)
    ]
    assert all(answer[r][t] == answer[t][r] for r in range(21) for t in range(21))
    return answer


def bareiss(matrix):
    """Exact integer determinant, with row pivoting and exact divisions."""
    a = [row[:] for row in matrix]
    last, sign = 1, 1
    for k in range(len(a) - 1):
        chosen = next((r for r in range(k, len(a)) if a[r][k]), None)
        if chosen is None:
            return 0
        if chosen != k:
            a[k], a[chosen] = a[chosen], a[k]
            sign = -sign
        pivot = a[k][k]
        for r in range(k + 1, len(a)):
            for t in range(k + 1, len(a)):
                num = a[r][t] * pivot - a[r][k] * a[k][t]
                a[r][t], remainder = divmod(num, last)
                assert remainder == 0
            a[r][k] = 0
        last = pivot
    return sign * a[-1][-1]


def main():
    assert tuple(sorted(prime_divisors(prod(r * r + 1 for r in NODES)))) == BAD
    ell = 1013
    iell = root_minus_one(ell)
    assert iell == 45
    expected = (442, 264, 412, 603, 443, 459, 582, 752, 317, 93, 539, 444, 712, 222)
    residues = tuple(bareiss(limit_gram(p, ell, iell)) % ell for p in BAD)
    assert residues == expected and all(residues)
    print("Nonzero algebraic-limit determinants modulo 1013:", dict(zip(BAD, residues)))

    expected_odd = ((69, 3), (16, 5), (9, 7), (4, 6), (0, 5), (1, 25),
                    (0, 7), (0, 48), (0, 48), (0, 78), (0, 7), (0, 248), (0, 332))
    odd = []
    for p in BAD[1:]:
        mod = p ** 80
        i = root_minus_one(p)
        for _ in range(8):
            i = (i - (i * i + 1) * pow(2 * i, -1, mod)) % mod
        assert (i * i + 1) % mod == 0
        d = bareiss(limit_gram(p, mod, i)) % mod
        assert d != 0
        valuation = 0
        while d % p == 0:
            d //= p
            valuation += 1
        odd.append((valuation, d % p))
    assert tuple(odd) == expected_odd
    print("Odd bad primes: (limit valuation, first unit digit):", dict(zip(BAD[1:], odd)))


if __name__ == "__main__":
    main()
