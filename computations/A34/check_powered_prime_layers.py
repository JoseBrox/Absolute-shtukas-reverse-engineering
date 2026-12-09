"""Check the exact multiplicative-order decomposition on small powered triples."""
from math import gcd, prod


def factor(n):
    factors = {}
    trial = 2
    while trial * trial <= n:
        while n % trial == 0:
            n //= trial
            factors[trial] = factors.get(trial, 0) + 1
        trial = 3 if trial == 2 else trial + 2
    if n > 1:
        factors[n] = 1
    return factors


def order(a, c, p):
    unit = c * pow(a, -1, p) % p
    period = p - 1
    for q in factor(period):
        while period % q == 0 and pow(unit, period // q, p) == 1:
            period //= q
    return period


def valuation(n, p):
    v = 0
    while not n % p:
        v += 1
        n //= p
    return v


def verify():
    cases = 0
    for a,c in ((1,3),(3,5),(5,7),(7,9),(9,11)):
        assert gcd(a,c) == 1
        for u in range(2, 15):
            rows = []
            for p,v in factor(c**u - a**u).items():
                if p == 2:
                    continue
                m = order(a,c,p)
                assert u % m == 0 and (p-1) % m == 0
                assert v == valuation(c**m-a**m,p) + valuation(u,p)
                rows.append((p,v,m))
                cases += 1
            for y in range(1,u+1):
                observed = prod(p**v for p,v,m in rows if m <= y)
                budget = u*prod(c**m-a**m for m in range(1,y+1) if u%m == 0)
                assert budget % observed == 0
    print(cases, "odd prime valuations and all truncated order bounds verified")


if __name__ == "__main__":
    verify()
