"""Finite exact checks for AP2 and AP4; standard library only."""
from fractions import Fraction
from math import gcd, isqrt


def valuation(n, p):
    assert n != 0
    n = abs(n)
    k = 0
    while n % p == 0:
        k += 1
        n //= p
    return k


def v(x, p):
    x = Fraction(x)
    return valuation(x.numerator, p) - valuation(x.denominator, p)


def v_log(u, p):
    """Exact v_p(log_p(u)); None means log_p(u)=0."""
    u = Fraction(u)
    assert u != 0
    u /= Fraction(p) ** v(u, p)
    assert v(u, p) == 0
    power = 2 if p == 2 else p - 1
    delta = u ** power - 1
    if delta == 0:
        return None
    # u^power lies in 1+p Z_p (in 1+8 Z_2 for p=2).
    return v(delta, p) - v(power, p)


def norm_exponent(t, p):
    w = v_log(1 - t, p)
    if w is None:
        return None
    return 1 + max(0, v(t, p)) - w


def primes_up_to(n):
    return [p for p in range(2, n + 1)
            if all(p % q for q in range(2, isqrt(p) + 1))]


def check(limit=50):
    triples = local_cases = depth_one_two = deep_two = 0
    primes = primes_up_to(2 * limit)
    for a in range(1, limit + 1):
        for b in range(1, limit + 1):
            if gcd(a, b) != 1:
                continue
            c = a + b
            x = Fraction(a, c)
            charts = (x, 1 - x, 1 / x)
            triples += 1
            for p in primes:
                e = valuation(a * b * c, p)
                exponents = [norm_exponent(t, p) for t in charts]
                for t, n in zip(charts, exponents):
                    if v(t, p) >= (2 if p == 2 else 1):
                        assert n == 1, (a, b, p, t, n)
                    else:
                        assert n is None or n <= 0, (a, b, p, t, n)
                positive = max([0] + [n for n in exponents if n is not None])
                assert positive == int(e >= (2 if p == 2 else 1))
                if p == 2:
                    depth_one_two += int(e == 1)
                    deep_two += int(e >= 2)
                local_cases += 1
            # Exact Legendre j-height benchmark: denominator cancellation is bounded.
            q = a*a + a*b + b*b
            assert gcd(q, a*b*c) == 1
            j = Fraction(256*q**3, a*a*b*b*c*c)
            H = max(abs(j.numerator), j.denominator)
            assert 64 * H >= 27 * c**6
            assert H <= 256 * c**6
    assert depth_one_two and deep_two
    print(f"triples={triples}; prime/triple cases={local_cases}; "
          f"2-adic depth-one={depth_one_two}; depth>=2={deep_two}")


if __name__ == "__main__":
    check()
