"""Recompute the canonical tame selection and marked digits on the CB79 fiber."""
from itertools import product
from math import prod


PRIMES = (-1, 2, 3, 5, 7, 17, 43)
LAMBDA, MU = 1290, 25585


def mask(n):
    bits = int(n < 0)
    n = abs(n)
    for i, p in enumerate(PRIMES[1:], 1):
        while n % p == 0:
            n //= p
            bits ^= 1 << i
    assert n == 1
    return bits


def rep(bits):
    return prod(p for i, p in enumerate(PRIMES) if bits >> i & 1)


def bit(n, p):
    return (n >> PRIMES.index(p)) & 1


def hilbert2(a, b):
    """Additive Hilbert bit, on masks for rational squareclasses."""
    alpha, beta = bit(a, 2), bit(b, 2)
    u, v = rep(a) // (2**alpha), rep(b) // (2**beta)
    return (((u-1)//2)*((v-1)//2) + alpha*((v*v-1)//8) + beta*((u*u-1)//8)) % 2


def local2(a):
    # Three Hilbert bits against a basis at two determine the class.
    return tuple(hilbert2(a, mask(g)) for g in (-1, 2, 5))


def add(x, y):
    return tuple(a ^ b for a, b in zip(x, y))


def digits(row):
    d1, d3, a, b, c = row
    eta = hilbert2(a, mask(10)) ^ hilbert2(d1, mask(10))
    other_eta = hilbert2(c, mask(-10)) ^ hilbert2(d1 ^ d3, mask(-10))
    assert eta == other_eta
    return eta, hilbert2(a, mask(-1)) ^ hilbert2(c, mask(-5)), hilbert2(b, mask(2))


def projected_digits(row):
    d1, d3 = row[:2]
    u = bit(d1, 7) ^ bit(d1, 17)
    v = bit(d1 ^ d3, 2) ^ bit(d1 ^ d3, 3)
    return u, u, v


def main():
    # The five integral connecting classes (D(g)-1)e_j/2 from CB79.
    torsion = []
    for j in range(5):
        e = [int(i == j) for i in range(5)]
        d1 = MU**e[0] * (-1)**e[1] * LAMBDA**e[2]
        d3 = MU**e[2] * (-1)**e[3] * LAMBDA**e[4]
        a = LAMBDA**(e[1] ^ e[2])
        b = MU**(e[2] ^ e[3])
        c = (-LAMBDA * MU)**(e[1] ^ e[3])
        torsion.append(tuple(map(mask, (d1, d3, a, b, c))))
    norm_rows = [(1,-1190,1,1,-1190), (-34,1,15,1,-510),
                 (1,-714,1,1,-714), (-510,1,15,1,-34)]
    rows = torsion + [tuple(map(mask, r)) for r in norm_rows]
    ambiguity = tuple(map(mask, (1, 1, 1, 10, 10)))

    def canonical(row):
        pair = (row, add(row, ambiguity))
        good = [r for r in pair if not bit(r[4], 5)]
        assert len(good) == 1
        assert add(digits(pair[0]), digits(pair[1])) == (0, 1, 1)
        return good[0]

    assert [digits(canonical(r)) for r in rows] == [(0,0,0)]*5 + [
        (0,0,1), (1,1,1), (0,0,0), (1,1,0)]
    assert [tuple(rep(x) for x in canonical(r)[2:]) for r in rows[5:]] == [
        (1,10,-119),(15,10,-51),(1,1,-714),(15,1,-34)]
    space = {(0,)*5}
    for r in rows:
        space |= {add(x, r) for x in space}
    assert len({r[:2] for r in space}) == len(space) == 512
    triples, torsion_triples, dig = set(), set(), set()
    for r in space:
        c = canonical(r)
        assert projected_digits(r) == digits(c)
        triples.add(c[2:])
        dig.add(digits(c))
    for coefficients in product(range(2), repeat=5):
        r = (0,)*5
        for flag, t in zip(coefficients, torsion):
            if flag:
                r = add(r, t)
        torsion_triples.add(canonical(r)[2:])
    assert dig == {(u, u, v) for u, v in product(range(2), repeat=2)}
    assert len(triples) == 32 and len(torsion_triples) == 4
    local_triples = {tuple(map(local2, t)) for t in triples}
    local_torsion = {tuple(map(local2, t)) for t in torsion_triples}
    assert len(local_triples) == 16 and len(local_torsion) == 4
    invisible = {t for t in triples if all(local2(x) == (0, 0, 0) for x in t)}
    assert invisible == {(0,0,0), (0,mask(MU),0)}
    def good_prime_signature(t):
        return tuple(int(pow(rep(x) % p, (p-1)//2, p) == p-1)
                     for p in (11, 29) for x in t)

    signatures = {good_prime_signature(t) for t in triples}
    torsion_signatures = {good_prime_signature(t) for t in torsion_triples}
    assert len(signatures) == 32 and all(s[0] == 0 for s in signatures)
    def quotient_test(s):
        return s[2], s[4], s[1] ^ s[3] ^ s[5]
    assert {s for s in signatures if not any(quotient_test(s))} == torsion_signatures
    assert len({quotient_test(s) for s in signatures}) == 8
    assert (5**5 - 1) % 8 == 4
    assert {x % 8 for x in range(32) if (5**5 - 1)*x % 32 == 0} == {0}
    print('512 residuals, two frames, four marked digits; canonical norm digits 001 111 000 110.')
    print('Frobenii 11, 29 separate the entire canonical image and its torsion quotient.')
    print('Canonical global/dyadic character ranks 5/4; torsion ranks 2/2.')


if __name__ == '__main__':
    main()
