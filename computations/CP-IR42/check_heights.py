"""Exact finite checks of IR42 for nontrivial powers and arbitrary small legs."""
from fractions import Fraction as F
from math import gcd


def factors(n):
    n = abs(n)
    out = {}
    i = 2
    while i*i <= n:
        while n % i == 0:
            out[i] = out.get(i, 0) + 1
            n //= i
        i += 1
    if n > 1:
        out[n] = 1
    return out


def ord_p(x, p):
    def v(n):
        k = 0
        while n % p == 0:
            k += 1
            n //= p
        return k
    assert x
    return v(x.numerator) - v(x.denominator)


def check(a, b, q, theta, row, norm_sq):
    # alpha=1/q, beta=1/(dq), and norm_sq is an exact lower bound on P^2.
    d, c, z = len(row), a+b, F(a, b)
    assert gcd(a, b) == 1
    assert all(min((u-v) % 1, (v-u) % 1) >= F(d+1, d*d*q)
               for i, u in enumerate(theta) for v in theta[:i])
    primes = set()
    for x in [F(a), F(b), F(c)] + row:
        primes.update(factors(x.numerator))
        primes.update(factors(x.denominator))
    r = F(1)
    for p in primes:
        vals = [ord_p(x, p) for x in row]
        if (a*b) % p == 0:
            m = min(v-u*ord_p(z, p) for u, v in zip(theta, vals))
        else:
            cap = F(ord_p(c, p), q)
            minima = []
            for x, v in zip(row, vals):
                minima.append(min([v+cap] + [ord_p(y-x, p) for y in row if x != y]))
            assert len(set(minima)) == 1
            m = minima[0]
        assert (q*m).denominator == 1
        r *= F(p)**int(q*m)
    # From (3), P² d^d c^((3d-1)/(d²q)) >= product p^(2m_p).
    assert (norm_sq*d**d)**(d*d*q)*c**(3*d-1) >= r**(2*d*d)
    return r


count = negative = 0
for n in (3, 5, 7, 9):
    for a0 in range(1, 8):
        for b0 in range(1, 12):
            if gcd(a0, b0) != 1:
                continue
            a, b = a0**n, b0**n
            for d in range(2, n+1):
                theta = [F(i, n) for i in range(d)]
                for scalar in (F(1), F(-7*(a+b), 30)):
                    row = [scalar * F(-a0, b0)**i for i in range(d)]
                    # The absolute values after removing |z|^theta are constant.
                    q_min = ((d+1)*n+d*d-1)//(d*d)
                    for q in (2*n, q_min):
                        r = check(a, b, q, theta, row, d*scalar**2)
                        assert r == abs(scalar)**q * gcd(a+b, (a0+b0)**q)
                        count += 1
                        negative += int((d*scalar**2)**q < r*r)
print("power tests", count, "strictly negative heights", negative)


def cube_lower(x):
    lo, hi, scale = 0, 1000000, 10000
    assert F(hi, scale)**3 > x
    while hi-lo > 1:
        mid = (lo+hi)//2
        if F(mid, scale)**3 > x:
            hi = mid
        else:
            lo = mid
    return F(lo, scale)


count = 0
for a in range(1, 31):
    for b in range(1, 31):
        if gcd(a, b) > 1:
            continue
        for y in (F(1), F(a-2*b, a+b) or F(-1), F(11, 6)):
            lower = 1 + y*y*cube_lower(F(b, a)**2)
            check(a, b, 6, [F(0), F(1, 3)], [F(1), y], lower)
            count += 1
print("mixed tests", count)
