"""Verify tame projection formulas on the original symmetric-power matrices."""
from math import comb
from sympy import Matrix, eye
from sympy.matrices.normalforms import hermite_normal_form


def valuation(x, ell):
    if x == 0:
        return float("inf")
    out = 0
    while x % ell == 0:
        x //= ell
        out += 1
    return out


def symmetric_action(k, shift, scale):
    return Matrix(k + 1, k + 1, lambda j, m:
                  comb(m, j) * shift**(m-j) * scale**(k-m) if j <= m else 0)


def top_exponent(k, ell, p, n, u):
    inertia = symmetric_action(k, n, 1) - eye(k + 1)
    frobenius = symmetric_action(k, u, p) - eye(k + 1)
    lower = inertia[:k,1:].row_join(frobenius[:k,:k])
    index = hermite_normal_form(lower).det()
    enlarged_index = hermite_normal_form(lower.row_join(frobenius[:k,k:])).det()
    return valuation(index // enlarged_index, ell)


def proposed(k, ell, p, n, u):
    a, b, c = (valuation(x, ell) for x in (n, p-1, u))
    if c >= min(a, b):
        return 0
    return min(a-c, k * (b-c))


if __name__ == "__main__":
    cases = 0
    for ell, ps in [(3,(2,7,19)), (5,(2,11,101)), (7,(2,29,197)), (11,(2,23,727))]:
        for k in range(2, min(ell,9), 2):
            for p in ps:
                for a in range(7):
                    for u in (0, 1, ell, ell**2):
                        n = 2 * ell**a
                        actual = top_exponent(k, ell, p, n, u)
                        expected = proposed(k, ell, p, n, u)
                        assert actual == expected, (k, ell, p, n, u, actual, expected)
                        cases += 1
    print(f"{cases} exact comparisons of original integral matrices")
    log_checks = 0
    for ell, ps in [(2, (5, 17)), (3, (19, 109)), (5, (101,))]:
        for k in range(2, 15, 2):
            for p in ps:
                b = valuation(p - 1, ell)
                for c in range(1, b):
                    for a in range(c + 1, c + 6):
                        d = 0
                        for m in range(k):
                            change = b - c + valuation(k - m, ell) - valuation(m + 1, ell)
                            d = min(a - c, max(0, d + change))
                        assert d == top_exponent(k, ell, p, ell**a, ell**c)
                        log_checks += 1
    print(f"{log_checks} exact logarithmic-chamber comparisons")
    deep_checks = 0
    for ell, p in ((2, 3), (2, 5), (3, 7), (5, 11)):
        for k in (2, 4, 6, 8):
            b = valuation(p - 1, ell)
            height = sum(valuation(p**j - 1, ell) for j in range(1, k + 1))
            for u in (0, 1, ell, ell**2):
                predicted = k * max(0, b - valuation(u, ell))
                assert top_exponent(k, ell, p, ell**height, u) == predicted
                deep_checks += 1
    print(f"{deep_checks} exact deep-chamber comparisons")
    transfer_checks = 0
    outcomes = set()
    for ell, p in ((2, 3), (2, 5), (3, 7), (3, 19), (5, 11)):
        raised = p**ell
        t = valuation((raised - 1) // (p - 1), ell)
        b = valuation(raised - 1, ell)
        for k in (2, 4, 6, 8, 10):
            for a in range(1, 7):
                lower = 0
                if t < a:
                    for m in range(k):
                        change = b - t + valuation(k - m, ell) - valuation(m + 1, ell)
                        lower = min(a - t, max(0, lower + change))
                actual = top_exponent(k, ell, p, ell**a, 1)
                assert actual - lower in (0, 1)
                outcomes.add(actual - lower)
                transfer_checks += 1
    assert outcomes == {0, 1}
    print(f"{transfer_checks} exact transfer brackets, both endpoints observed")
    d = 5**5
    k, ell, p = 4, 5, 11
    residue = pow(256 * pow(5,2,p), -1, p) % p
    assert residue == 5 and pow(residue,5,p) == 1 and residue != 1
    print(f"Legendre example q/11^(2*{d}) == {residue} modulo 11")
    assert top_exponent(k, ell, p, 2*d, 1) == 4
    print("Legendre example I_(11,5) = 5^4 Z_5")

    A = 115
    assert (A + pow(407, d, 9)) % 9 == 3
    assert (A + pow(407, d, 29)) % 29 == 0
    assert pow(37, d, 11) == 1
    residue = (pow(37, d, 11) * pow(16 * A, -1, 11))**2 % 11
    assert residue == 5
    i11 = top_exponent(k, ell, 11, 2 * d, 1)
    i37 = top_exponent(k, ell, 37, 2 * d, 0)
    assert min(valuation(d, ell) - i11, valuation(d, ell) - i37) == 1
    assert (A + 2 * pow(407, d, ell)) % ell != 0
    assert (2 * A + pow(407, d, ell)) % ell != 0
    assert (pow(407, d, ell) - A) % ell != 0
    print("Three-channel example gives exact minima (0, 1, 0) at 5")
