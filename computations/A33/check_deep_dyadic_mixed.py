"""Finite witness and obstruction checks for deep-dyadic-mixed.md (Python 3)."""
from functools import lru_cache
from math import comb


def valuation(x):
    return (x & -x).bit_length() - 1


def log5(unit, bits):
    value = 0
    for b in range(bits):
        modulus = 1 << (b + 3)
        if pow(5, value, modulus) != unit % modulus:
            value += 1 << b
        assert pow(5, value, modulus) == unit % modulus
    return value


def binomial_row(k, modulus):
    # Independent sparse polynomial exponentiation; no assumed binomial support.
    def product(f, g):
        result = {}
        for i, x in f.items():
            for j, y in g.items():
                result[i+j] = (result.get(i+j, 0) + x*y) % modulus
        return {i: x for i, x in result.items() if x}

    value, base, exponent = {0: 1}, {0: 1, 1: 1}, k
    while exponent:
        if exponent & 1:
            value = product(value, base)
        exponent >>= 1
        if exponent:
            base = product(base, base)
    if k <= 1536:
        assert all(value.get(j, 0) == comb(k, j) % modulus for j in range(k+1))
    return value


@lru_cache(maxsize=None)
def raw_row(k, modulus):
    return binomial_row(k, modulus)


def norm_vector(d, k, v, delta, modulus):
    bits = d-2 + modulus.bit_length()-1
    t = (-1)**delta * (1 << d) * pow(5, v, 1 << (bits+2))
    factor = 1 << (d-2)
    plus, minus = [log5(1+sign*t, bits) for sign in (-1, 1)]
    assert plus % factor == minus % factor == 0
    inv = pow(v, -1, modulus)
    h = {j: -(minus//factor)*inv*x % modulus
         for j, x in raw_row(k, modulus).items()}
    h[0] = (h[0] + (plus//factor)*inv) % modulus
    return {j: x for j, x in h.items() if x}


def vector_mod(v, modulus):
    return {j: x % modulus for j, x in v.items() if x % modulus}


def check_witness(k, d, delta, h, J, A, C, m):
    # Store 2*x modulo 2J; then apply the original monomial action.
    modulus = 2*J
    x2 = {j: m*delta*z for j, z in h.items()}
    for j, z in h.items():
        if j and m*z % J:
            q = k-j+1
            r = -m*z % J
            x2[j-1] = x2.get(j-1, 0) + r*pow(q, -1, modulus)
    group = [(-1, 0, 0), (5, 1, 0), (1, 2, 0), (1, 0, 1)]
    for chi, c2, c in group:
        image = {j: -x for j, x in x2.items()}
        for j, x in x2.items():
            q = k-j
            diagonal = pow(chi, j+1, modulus)
            for i in range(1+min(q, modulus.bit_length()-1) if c else 1):
                y = x*diagonal*comb(q, i)*pow(2*c, i, modulus)
                image[j+i] = image.get(j+i, 0) + y
        z = c-d*c2-delta*((chi-1)//2)
        target = {j: -2*m*z*b for j, b in h.items()}
        target[0] = target.get(0, 0) + 2*A*c
        target[k] = target.get(k, 0) + 2*C*c2
        assert vector_mod(image, modulus) == vector_mod(target, modulus)


def find_witness(k, d, delta, h, J, u, rho, plane):
    # Exhaust residues; the discrepancy combines exact S and F equations
    # to eliminate an arbitrary rational x_j on every even row.
    for l in ([0] if plane else range(1, J, 2)):
        A = 2 if plane else -2*l
        for m in range(J):
            if (A-m*h[0]) % J:
                continue
            C = (2*u if plane else 4-2*l*u) + m*rho
            feasible = True
            for j, b in h.items():
                if j % 2:
                    continue
                force_f = (C if j == k else 0) + m*(d+2*delta)*b
                mult_f = pow(5, j+1, 2*J)-1
                if (mult_f*m*delta*b - 2*force_f) % (2*J):
                    feasible = False
                    break
            if feasible:
                check_witness(k, d, delta, h, J, A, C, m)
                return True
    return False


def main():
    positive = negative = cases = 0
    for d in (8, 16, 24, 32, 64):
        a = valuation(d)
        M = 1 << (a+1)
        n = d+a-2
        for odd in (1, 3, 5):
            k = odd << n
            for v, delta in ((1, 0), (1, 1), (3, 0), (5, 1)):
                h = norm_vector(d, k, v, delta, 2*M)
                assert valuation(h[0]) == 1 and h[k] % 2
                for u, rho in ((2, 16), (6, 48), (-2, -16)):
                    cases += 1
                    for e in (1, 2):
                        ok = find_witness(k, d, delta, h, 1 << (e+1), u, rho, True)
                        assert ok == (e == 1)
                        positive += ok
                        negative += not ok
                    for t in range(1, a):
                        ok = find_witness(k, d, delta, h, 1 << (t+2), u, rho, False)
                        assert ok == (t <= a-2+(odd == 1))
                        positive += ok
                        negative += not ok
    print(f"{cases} reduced inputs; {positive} verified simultaneous coboundaries; "
          f"{negative} exhaustive generator obstructions.")


if __name__ == '__main__':
    main()
