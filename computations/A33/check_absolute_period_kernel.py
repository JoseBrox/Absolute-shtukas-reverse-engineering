"""Check the all-prime bound on exact rational truncated bivariate polynomials."""
from fractions import Fraction
from math import comb, factorial
from functools import lru_cache


@lru_cache(maxsize=None)
def vp(x, p):
    if not x:
        raise ValueError("valuation requires a nonzero integer")
    v = 0
    while x % p == 0:
        v += 1
        x //= p
    return v


def directional(r, p, b, j):
    def loss(h):
        if j == r:
            return 0
        return min(r // p**h, j // (p**h - 1))
    if b is None:
        return j + 1
    cube = r + 1 + loss(b + 1)
    return min(cube, j + 1 + loss(b)) if b else cube


def powers_of_log(r, p, b):
    log = {}
    for i in range(1, r+1):
        if b is not None:
            log[i, 0] = Fraction((-1)**(i-1)*p**b, i*p**i)
        log[0, i] = Fraction((-1)**(i-1), i)
    powers = [{(0, 0): Fraction(1)}]
    for _ in range(r):
        product = {}
        for (x, y), u in powers[-1].items():
            for (s, t), v in log.items():
                if x+y+s+t <= r:
                    key = (x+s, y+t)
                    product[key] = product.get(key, 0) + u*v
        powers.append(product)
    return powers


def main():
    count = 0
    max_r = 18
    for p in (2, 3, 5, 7):
        for b in (None, 0, 1, 2, 3, 4):
            powers = powers_of_log(max_r, p, b)
            for r in range(1, max_r + 1):
                for j in range(r+1):
                    exponent = directional(r, p, b, j)
                    for i in range(j, r+1):
                        scalar_v = exponent + vp(comb(r-j, i-j), p)
                        for (x, y), coeff in powers[i-j].items():
                            if x+y > i:
                                continue
                            total_v = scalar_v + vp(coeff.numerator, p)-vp(coeff.denominator, p)
                            assert total_v + vp(factorial(x)*factorial(y), p) >= 0
                            assert total_v + x+y >= i+1
                            count += 1
    print(f"{count:,} exact polynomial coefficients satisfy both integral "
          "divided-power and Frobenius requirements.")


if __name__ == "__main__":
    main()
