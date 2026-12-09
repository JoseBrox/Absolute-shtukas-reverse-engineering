"""Finite exact checks for CB69. Standard Python 3; no period-ring computation."""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from math import comb, inf


def valuation(x, p):
    if x == 0:
        return inf
    if isinstance(x, Fraction):
        return valuation(x.numerator, p) - valuation(x.denominator, p)
    n = 0
    while x % p == 0:
        x //= p
        n += 1
    return n


def truncated_powers(p, D, r):
    # Coefficients of (D log(1+X/p) + log(1+Y))^n for 0 <= n <= r.
    log = {}
    for m in range(1, r + 1):
        sign = (-1) ** (m + 1)
        log[m, 0] = Fraction(sign * D, m * p**m)
        log[0, m] = Fraction(sign, m)
    powers = [{(0, 0): Fraction(1)}]
    for _ in range(r):
        out = defaultdict(Fraction)
        for (i, j), c in powers[-1].items():
            for (a, b), e in log.items():
                if i + j + a + b <= r:
                    out[i + a, j + b] += c * e
        powers.append(out)
    return powers


def numerator_test(primes, maximum_degree, good_only):
    count = 0
    for p in primes:
        for r in range(1, maximum_degree + 1):
            if good_only != (p > r + 2):
                continue
            for D in (0, 1, p, p + 1, 2 * p):
                powers = truncated_powers(p, D, r)
                for i in range(r + 1):
                    for j in range(i + 1):
                        # Test each basis vector separately, allowing independent parameters.
                        exponent = (j + 1 if D % p == 0 else r + 1) + r // p
                        factor = comb(r - j, i - j) * p**exponent
                        for (a, b), coeff in powers[i - j].items():
                            if a + b > i or coeff == 0:
                                continue
                            v = valuation(factor * coeff, p)
                            assert v >= 0 and v + a + b >= i + 1
                            count += 1
    return count


def bottom_anchor(p, k):
    # Direct Mazur sum of A162 with c=2, all three sample branches have unit smoothing.
    modulus = p**2
    assert pow(2, k, p) != 1
    half = pow(2, -1, modulus)
    value = sum((half - (2 * x) // modulus) * pow(2 * x, -(k + 1), modulus)
                for x in range(1, modulus) if x % p != 0) % modulus
    return min(2, valuation(value, p))


def marked_test():
    counts = dict(cases=0, critical_cancel=0, zero_bottom=0)
    # Independent exterior minors of finite integer rows of the analytic valuation shape.
    for p, k in ((11, 4), (13, 4), (11, 6)):
        for exponent in (1, 2):
            # These depths model all the leading orders while keeping integer determinants small.
            d = p if exponent == 1 else p**2
            s, v = d - k - 1, 2 * d - k - 1
            X = [0] + [2 * (1 + p*j) * p**(s + k - j) for j in range(k + 1)]
            analytic = [0] + [-3 * 2**(k-j) * (1 + p*k) * p**(v+k-j)
                              for j in range(k + 1)]
            for nu in (0, v-1, v, v+1, inf):
                for residue in (range(1, p) if nu == v else (1,)):
                    Z = analytic.copy()
                    if nu != inf:
                        Z[-1] += residue * p**nu
                    H = [x - p**d * z for x, z in zip(X, Z)]
                    assert min(valuation(x, p) for x in H) == s
                    # Scaling first removes the large common factor from all minors.
                    h = [x // p**s for x in H]
                    baseline = min(v, nu) + 1
                    z_previous = Z[-2] // p**(v+1)
                    cancels = (nu == v and
                               (h[-2]//p * (Z[-1]//p**v) - h[-1]*z_previous) % p == 0)
                    b = baseline + int(cancels)
                    pair = {(i, j): h[i]*Z[j] - h[j]*Z[i]
                            for i, j in combinations(range(len(Z)), 2)}
                    assert min(valuation(x, p) for x in pair.values()) == b
                    for c in range(exponent):
                        # A primitive reference with unit top log, and arbitrary p^a errors.
                        eta = [d] + [p**c * (j+1) + Z[j+1] + p**exponent * (j+2)
                                     for j in range(k+1)]
                        two = min(valuation(eta[i]*h[j] - eta[j]*h[i], p)
                                  for i, j in pair)
                        three = min(valuation(eta[i]*pair[j,l] - eta[j]*pair[i,l]
                                              + eta[l]*pair[i,j], p)
                                    for i,j,l in combinations(range(len(Z)), 3))
                        assert two == min(c, b)
                        assert three == b+c
                        assert three - two == max(b, c)
                        counts["cases"] += 1
                        counts["critical_cancel"] += int(cancels)
                        counts["zero_bottom"] += int(nu == inf)
    return counts


if __name__ == "__main__":
    anchors = {p: bottom_anchor(p, 4) for p in (11, 13, 37)}
    assert anchors == {11: 0, 13: 0, 37: 1}
    print("good-prime numerator coefficients:", numerator_test((5, 7, 11, 13, 17), 10, True))
    print("small-prime numerator coefficients:", numerator_test((2, 3, 5, 7), 10, False))
    print("exterior models:", marked_test())
    print("direct finite moment orders:", anchors)
