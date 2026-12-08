"""Exact checks for CB5–CB8. No computation of actual Galois/Hodge classes."""
from fractions import Fraction
from itertools import product
from math import gcd, prod
from random import Random
import sys
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form


def factor(n):
    out = {}
    p = 2
    while p*p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        out[n] = 1
    return out


def channel(n):
    d = {p: v - (4 if p == 2 else 0) for p, v in factor(n).items()}
    active = {p: v for p, v in d.items() if v > 0}
    if not active:
        return None
    return prod(active), gcd(*active.values())


def test_local():
    count = 0
    for p, u, v in product((2, 3, 5, 7), range(4), range(4)):
        for a in range(-u, v+1):
            b0, b1 = max(0, -a), max(0, 1-a)
            n = p**max(1, b1)
            n0 = sum(x % p**b0 == 0 for x in range(n))
            n1 = sum(x % p**b1 == 0 for x in range(n))
            ns = sum(x % p == 0 for x in range(n))
            assert n == n0*p**b0
            assert n0 == n1*p**int(a <= 0)
            assert n == ns*p
            assert 1-u <= a+1 <= v+1
            assert int(a >= 1) <= v
            count += 1
    return count


def test_projected_images():
    # The HNF columns are a basis of the actual integer image, not its
    # ambient saturation. Reduction must be in these coordinates.
    rng = Random(422026)
    count = 0
    rank_drop = 0
    for p, nr, nc in product((2, 3, 5), range(1, 4), range(1, 5)):
        for trial in range(8):
            A = sp.Matrix(nr, nc, lambda i, j: rng.randint(-5, 5))
            if trial % 2 == 0:
                A = p*A
            if nr > 1 and trial % 3 == 0:
                A[nr-1, :] = A[0, :]
            H = hermite_normal_form(A)
            r = A.rank()
            assert H.shape == (nr, r)
            cols = []
            for j in range(nc):
                c = H.gauss_jordan_solve(A[:, j])[0] if r else sp.zeros(0, 1)
                assert H*c == A[:, j]
                assert all(x.q == 1 for x in c)
                cols.append(tuple(int(x) for x in c))
            image = set()
            ambient_image = set()
            for z in product(range(p), repeat=nc):
                image.add(tuple(sum(z[j]*cols[j][i] for j in range(nc)) % p
                                for i in range(r)))
                ambient_image.add(tuple(sum(z[j]*int(A[i,j]) for j in range(nc)) % p
                                        for i in range(nr)))
            assert len(image) == p**r
            assert len(ambient_image) <= len(image)
            rank_drop += len(ambient_image) < len(image)
            count += 1
    return count, rank_drop


def test_triples():
    count = models = 0
    for a, b in product(range(1, 41), repeat=2):
        if gcd(a, b) != 1:
            continue
        c = a+b
        data = [z for n in (a, b, c) if (z := channel(n)) is not None]
        rad = prod(factor(a*b*c))
        R = prod(P for P, g in data)
        assert rad in (R, 2*R)
        for P, g in data:
            assert 2**g <= c
        count += 1
        if not data:
            continue
        # Synthetic diagonal lattices satisfying the CB2 inclusions, with
        # three weight blocks and independent denominator multipliers.
        for trial in range(3):
            pairs = [(P, g, D) for D in (2, 6, 30) for P, g in data]
            scales = [((Fraction(1, 2*g), Fraction(1), Fraction(D))[(j+trial)%3])
                      for j, (P, g, D) in enumerate(pairs)]
            old = prod(scales)
            new = prod(P*t for (P, g, D), t in zip(pairs, scales))
            assert new/old == R**3
            Psort = sorted(P for P, g, D in pairs)
            lengths = sorted(P*t for (P, g, D), t in zip(pairs, scales))
            G = max(2*g for P, g in data)
            for P, length in zip(Psort, lengths):
                assert Fraction(P, G) <= length <= 30*P
            models += 1
    primes = 0
    for p in range(37, 1000):
        if factor(p) != {p: 1}:
            continue
        assert channel(p) == (p, 1)
        assert channel(p-1) is not None
        assert channel(1) is None
        primes += 1
    return count, models, primes


if __name__ == '__main__':
    print('Python', sys.version.split()[0], 'SymPy', sp.__version__)
    print('local image exponents:', test_local())
    print('projected images, ambient rank drops:', test_projected_images())
    print('primitive triples, synthetic diagonal models, prime examples:', test_triples())
