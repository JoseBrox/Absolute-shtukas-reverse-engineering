"""Exact checks for CJ1 and CJ3–4. Python 3, no dependencies."""
from fractions import Fraction
from math import comb, gcd, prod
from functools import lru_cache


@lru_cache(None)
def factors(n):
    out = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        out[n] = 1
    return out


def mul(a, b, k):
    out = [0] * min(k + 1, len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b[:max(0, k + 1 - i)]):
            out[i + j] += x * y
    return out


def add(a, b, m=1, n=1):
    return [m * (a[j] if j < len(a) else 0)
            + n * (b[j] if j < len(b) else 0)
            for j in range(max(len(a), len(b)))]


def coef(a, k):
    return a[k] if k < len(a) else 0


def log_floor(p, n):
    r = 0
    while n >= p:
        n //= p
        r += 1
    return r


def prime_power_poly(m, k):
    # Product of the p-power layers is [m]_(1+T) for m=p^e.
    return [comb(m, j + 1) for j in range(min(k + 1, m))]


def check_denominators():
    cases = critical = 0
    for n in range(1, 161):
        fs = factors(n)
        kmax = max(64, max((p**e - 1 for p, e in fs.items()), default=0))
        base = [1]
        for p, e in fs.items():
            base = mul(base, prime_power_poly(p**e, kmax), kmax)
        for h in ([1], [1, -3, 5, 2], [1, 8, 0, -7, 4]):
            f = mul(base, h, kmax)
            for k in range(kmax + 1):
                x = Fraction(coef(f, k), n)
                allowed = prod(p**min(e, log_floor(p, k+1)) for p,e in fs.items())
                assert allowed % x.denominator == 0
                cases += 1
            for p, e in fs.items():
                for r in range(1, e + 1):
                    y = Fraction(p**r * coef(f, p**r-1), n)
                    assert y.denominator % p != 0
                    assert (y.numerator - y.denominator) % p == 0
                    critical += 1
    return cases, critical


@lru_cache(None)
def axis(n, p):
    m = p**factors(n).get(p, 0)
    return tuple((n//m)*v for v in prime_power_poly(m, p-1))


def check_triple(a, b):
    c = a + b
    S = sorted(set(factors(a)) | set(factors(b)) | set(factors(c)))
    R = prod(S)
    U = pow(b, -1, c)
    V = (1 - b*U)//c
    W = (1 + a*U)//c
    assert b*U+c*V == -a*U+c*W == a*V+b*W == 1
    ks = {}
    for p in S:
        k = p-1
        A,B,C = (axis(n,p) for n in (a,b,c))
        fa = mul(A, add(B,C,U,V), k)
        fb = mul(B, add(A,C,-U,W), k)
        fc = mul(C, add(A,B,V,W), k)
        assert fa[0] == a and fb[0] == b and fc[0] == c
        assert all(coef(fa,j)+coef(fb,j)==coef(fc,j) for j in range(k+1))
        ell = (Fraction(coef(fb,k),b)-Fraction(coef(fa,k),a))/c
        actual = p*ell
        assert actual.denominator == 1
        residue = (-pow(c,-1,p) if a%p==0 else
                   pow(c,-1,p) if b%p==0 else -pow(a,-1,p)) % p
        assert actual.numerator % p == residue != 0
        target = 1 if p==2 else residue if 2*residue<p else residue-p
        shift = (actual.numerator-target)//p
        # At the critical order the syzygy changes the two lifts by +/-mab.
        xa = Fraction(coef(fa,k)+shift*a*b,a)
        xb = Fraction(coef(fb,k)-shift*a*b,b)
        assert (xb-xa)/c == Fraction(target,p)
        ks[p] = target
    weights = {p:pow(ks[p]*(R//p),-1,p) for p in S}
    B = sum(weights[p]*ks[p]*(R//p) for p in S)
    assert (B-1)%R == 0
    weights[2] -= 2*((B-1)//R)
    assert sum(Fraction(weights[p]*ks[p],p) for p in S) == Fraction(1,R)
    return len(S)


if __name__ == '__main__':
    cases, critical = check_denominators()
    triples = axes = 0
    for c in range(2, 101):
        for a in range(1,c):
            b = c-a
            if gcd(a,b)==1:
                axes += check_triple(a,b)
                triples += 1
    print(f'CJ1: {cases} coefficients and {critical} critical-order congruences.')
    print(f'CJ3–4: {triples} primitive triples and {axes} prime axes; exact cancellation in every case.')
