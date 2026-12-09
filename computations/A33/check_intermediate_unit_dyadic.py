"""Simultaneous original matrix tests for the intervening dyadic unit exponents."""
from math import comb
from check_deep_dyadic_mixed import log5, raw_row, valuation, vector_mod


def vectors(k, d, e, oddv, delta, M):
    v = oddv << e
    step = 1 << (e+1)
    modulus = step*M
    bits = d-2 + modulus.bit_length()-1
    t = (-1)**delta * (1 << d) * pow(5, v, 1 << (bits+2))
    plus, minus = [log5(1+sign*t, bits) >> (d-2) for sign in (-1, 1)]
    h, base = {}, {}
    for j, b in raw_row(k, modulus).items():
        base[j] = b*pow(delta, j, modulus) % modulus
        vj = b*pow(delta+1, j, modulus) % modulus
        h[j] = (plus*base[j] - minus*vj)*pow(oddv, -1, modulus) % modulus
    return h, base


def test(k, d, e, h, base, J, triples):
    step = 1 << (e+1)
    dprime = d >> e
    modulus = step*J
    for A, C, m in triples:
        if (A-m*h[0]) % J:
            continue
        if any((C*(j == k) + dprime*m*b) % J for j, b in h.items() if not j % 2):
            continue
        target = {j: (A*base[j]-m*b) % J for j, b in h.items()}
        x = {j-1: b*pow(k-j+1, -1, modulus) % modulus for j, b in target.items() if b}
        for chi, c2, c in ((-1, 0, 0), (5, 1, 0), (1, 2, 0), (1, 0, 1)):
            image = {j: -b for j, b in x.items()}
            for j, b in x.items():
                diagonal = pow(chi, j+1, modulus)
                for i in range(1+min(k-j, modulus.bit_length()-1) if c else 1):
                    y = b*diagonal*comb(k-j, i)*pow(step*c, i, modulus)
                    image[j+i] = image.get(j+i, 0) + y
            z = c-dprime*c2
            rhs = {j: step*(A*c*base[j]-m*z*b) for j, b in h.items()}
            rhs[k] += step*C*c2
            assert vector_mod(image, modulus) == vector_mod(rhs, modulus)
        return True
    return False


def main(reduced=False, extended=False):
    checks = successes = 0
    for d in (4, 8, 12, 16, 24, 32):
        a = valuation(d)
        M = 1 << (a+1)
        for e in range(1, a):
            for oddk in (1, 3):
                n = d+1 if a == 2 else d+a-2-(e if reduced else 0)
                if extended and a >= 3:
                    n = max(2*a, d+a-2-e-((d-1).bit_length()-2))
                k = oddk << n
                for oddv, delta in ((1, 0), (1, 1), (3, 1)):
                    h, base = vectors(k, d, e, oddv, delta, M)
                    for u, rho in ((2, 16), (-6, -48)):
                        def verify(J, triples, predicted):
                            nonlocal checks, successes
                            ok = test(k, d, e, h, base, J, triples)
                            assert ok == predicted, (d, e, k, oddv, delta, J, predicted)
                            checks += 1
                            successes += ok
                        for J in (2, 4):
                            verify(J, [(0, -rho, -1)], J == 2)
                        verify(4, ((0, 2+m*rho, m) for m in range(4)), False)
                        for J in (4, 8):
                            verify(J, ((1 << (e+1), 2*u+m*rho, m) for m in range(J)),
                                   J == 4 or (a == 2 and oddk == 1))
                        if a == 2 and oddk == 1:
                            continue  # Unit valuation of eta/4 splits this row.
                        for t in range(1, a):
                            J = 1 << (t+2)
                            verify(J, ((-l*(1 << (e+1)), 4-2*l*u+m*rho, m)
                                       for l in range(1, J, 2) for m in range(J)),
                                   t <= a-2+(oddk == 1))
    print(f"{checks} cases: {successes} verified primal witnesses, "
          f"{checks-successes} exhaustive necessary-row obstructions.")


if __name__ == "__main__":
    from sys import argv
    main("--reduced" in argv, "--extended" in argv)
