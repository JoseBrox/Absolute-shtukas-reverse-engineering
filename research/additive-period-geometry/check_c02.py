#!/usr/bin/env python3
"""Finite exact checks for AP6 and AP8; proofs are in the accompanying notes."""
from fractions import Fraction
from math import gcd, isqrt


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def v(n, p):
    assert n != 0
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def vp(x, p):
    return v(x.numerator, p) - v(x.denominator, p)


def approx(s, p, k, t, modulus):
    """Periodic rational approximation, reduced modulo a divisor of p**k."""
    N = p**k
    total, power = 0, 1
    for n in range(1, N):
        power = power * t % modulus
        if n % p:
            total += power * pow(n, -s, modulus)
    return total * pow(1 - pow(t, N, modulus), -1, modulus) % modulus


def factor(n):
    out = {}
    for p in range(2, isqrt(n) + 1):
        if p*p > n:
            break
        if n % p == 0:
            out[p] = v(n, p)
            n //= p**out[p]
    if n > 1:
        out[n] = 1
    return out


def oddpart(n):
    out = 1
    for p, e in factor(n).items():
        if p != 2 and e % 2:
            out *= p
    return out


def discr(n):
    d = 1
    for p, e in factor(n).items():
        if e % 2:
            d *= p
    return d if d % 4 == 1 else 4*d


# Periodicity and inversion of p-depleted log and dilog on their actual tubes.
refinement = inversion = 0
for p in (2, 3, 5, 7, 11):
    for k in (1, 2):
        modulus = p**k
        for t in range(2*p + 2):
            if t % p == 1:
                continue
            for s in (1, 2):
                value = approx(s, p, k, t, modulus)
                assert value == approx(s, p, k+1, t, modulus)
                refinement += 1
                if t % p:
                    assert approx(s, p, k, pow(t, -1, modulus), modulus) == ((-1)**(s+1)*value) % modulus
                    inversion += 1

# Exact Taylor coefficients for dD1=(f-phi*f/p), dD2=D1 dt/t.
# Independently check all three Frobenius matrices dF=phi*A F-F A.
# Entries of A are scalar combinations of f=dt/(1-t), g=dt/t.
coeff_checks = 0
for p in (2, 3, 5, 7, 11):
    for a, b, c, d in ((1, 0, 0, 1), (0, -1, -1, 0), (1, 1, 0, -1)):
        # A21=a*f+b*g; A32=c*f+d*g. D=diag(1,p,p^2).
        def D1(n):
            return Fraction(1, n) if n > 0 and n % p else Fraction(0)
        def D2(n):
            return Fraction(1, n*n) if n > 0 and n % p else Fraction(0)
        def f(n):
            return int(n >= 0)
        def g(n):
            return int(n == -1)
        def fp(n):
            return p*int(n >= 0 and (n+1) % p == 0)
        def gp(n):
            return p*g(n)
        for n in range(-1, 40):
            assert -p*a*(n+1)*D1(n+1) == a*fp(n)+b*gp(n)-p*(a*f(n)+b*g(n))
            assert -p*p*c*(n+1)*D1(n+1) == p*(c*fp(n)+d*gp(n))-p*p*(c*f(n)+d*g(n))
            # In these charts ac=0, so no regular-regular cross term.
            assert a*c == 0
            lhs = p*p*(b*c-a*d)*(n+1)*D2(n+1)
            rhs = sum((c*fp(j)+d*gp(j))*(-p*a*D1(n-j))-(-p*p*c*D1(n-j))*(a*f(j)+b*g(j)) for j in range(-1,n))
            assert lhs == rhs
            coeff_checks += 1

# Fixed cover y_P^2=2(2-x), over Q(sqrt(2c(2c-a))).
triples = 0
for a in range(1, 51):
    for b in range(1, 51):
        if gcd(a, b) != 1:
            continue
        c = a+b
        D = discr(2*c*(2*c-a))
        outside = 1
        for p in factor(D):
            if (2*a*b*c) % p:
                outside *= p
        assert outside == oddpart(2*c-a)
        assert outside <= 2*c-a
        triples += 1

# Specializations with a=1 and with arbitrarily high 2-power denominator.
# Check the valuation of F and of the exact rational x-coordinate of 2P.
# y(2P) is a rational multiple of sqrt(F), hence checked without approximations.
def check_point(a, c, p):
    assert gcd(a, c) == 1 and 0 < a < c
    assert (2*a*(c-a)*c) % p and 2*c-a == p
    x = Fraction(a, c)
    F = 2*(2-x)
    assert vp(F, p) == 1
    # slope=(8-3*x)/(2*sqrt(F)); X2=slope^2+1+x-4.
    X2 = (8-3*x)**2/(4*F) + x-3
    Y2_over_s = -1 + (8-3*x)*(2-X2)/(2*F)
    assert vp(X2, p) == -1
    assert 2*vp(Y2_over_s, p)+1 == -3


prime_family = power_family = 0
for p in range(5, 250):
    if prime(p):
        check_point(1, (p+1)//2, p)
        prime_family += 1
for k in range(2, 13):
    c = 2**k
    p = next(p for p in range(c+1, 2*c) if prime(p))
    check_point(2*c-p, c, p)
    power_family += 1

# General quadratic specialization mechanism: simple interior roots of
# four sample irreducible polynomials. Compute mod p^2 in the rational chart.
root_checks = 0
for p in range(3, 200):
    if not prime(p):
        continue
    for F, dF in ((lambda x:x-2,lambda x:1),
                  (lambda x:x*x+1,lambda x:2*x),
                  (lambda x:x*x-x-1,lambda x:2*x-1),
                  (lambda x:x*x*x-2,lambda x:3*x*x)):
        for r in range(2,p):
            if F(r)%p or not dF(r)%p:
                continue
            candidates = [Fraction(r,p+1),Fraction(r,2*p+1)]
            assert all(F(x).numerator % p == 0 for x in candidates)
            x = next(x for x in candidates if F(x).numerator % (p*p))
            assert vp(F(x),p) == 1 and x.denominator <= 2*p+1
            assert (x.numerator*(x.denominator-x.numerator)*x.denominator)%p
            root_checks += 1
print(f'refinement={refinement}; inversion={inversion}; Frobenius coefficients={coeff_checks}')
print(f'triples={triples}; a=1 family={prime_family}; high 2-power family={power_family}; quadratic simple roots={root_checks}')
