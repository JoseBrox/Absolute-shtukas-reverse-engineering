#!/usr/bin/env python3
"""AP24–26 sanity checks; not verification of the realization theorems."""
from fractions import Fraction as Q
from math import factorial
import sympy as sp
import mpmath as mp

counts = dict(contraction=0, characters=0, residue_differences=0,
              pd_coefficients=0, recurrence=0, frobenius_weights=0)


def vp(a, p):
    a = Q(a)
    if not a:
        return float('inf')
    def v(n):
        n = abs(n); j = 0
        while n % p == 0:
            j += 1; n //= p
        return j
    return v(a.numerator)-v(a.denominator)


for k in range(2, 42, 2):
    for i in range(k+1):
        j = k-i
        assert Q(i+1, k+2) + Q(j+1, k+2) == 1
        counts['contraction'] += 1
    r = sp.Rational(2)**(-k-1)-1
    b = -sp.Integer(4)**k*sp.bernoulli(k+2)/(2*factorial(k)*(k+2))
    A = b*((1-r)*sp.eye(3)+r*sp.ones(3))
    for i in range(3):
        for j in range(i+1, 3):
            v = sp.eye(3)[:,i]-sp.eye(3)[:,j]
            assert A*v == b*(1-r)*v
            counts['residue_differences'] += 1
    source = {0, -(k+2)}
    target = {2, -k}
    assert source.isdisjoint(target)
    counts['frobenius_weights'] += 1

for m in range(-10, 11):
    for n in range(-10, 11):
        # Pairing with tau/2 vs (1+tau)/2 on the rectangular lattice.
        sign = lambda i: -1 if i % 2 else 1
        assert sign(m)-sign(m-n) == sign(m)*(1-sign(n))
        counts['characters'] += 1

U = sp.Symbol('U')
for p in (3, 5, 7, 11, 13):
    for e in (1, 2):
        for unit in (1, 2):
            F = U**e + p*unit
            if e == 2:
                F += p*U
            for m in range(0, 17):
                for a in range(3):
                    P = sp.Poly(U**a*F**m, U)
                    for (n,), c in P.terms():
                        assert vp(Q(int(c), factorial(m)), p) >= -Q(n,e*(p-1))
                        counts['pd_coefficients'] += 1

# Solve the nonconstant coefficient monodromy equation with synthetic
# extremal-denominator integral divided-power generators. Check each
# evaluated term in the precise large-prime range; no period evaluation.
for p in (11, 13, 17, 19, 23, 29, 31):
    for e in (1, 2):
        for k in range(1, 13):
            if p <= 2*(k+2)+1:
                continue
            for n in range(1, 2*p*p+1):
                vn = vp(n,p)
                base = n//(e*(p-1))
                g = Q(1,p**base)
                prev = Q(0)
                for j in range(k+1):
                    f = (e*2*(k-j+1)*prev-g)/n
                    assert vp(f,p) >= -Q(n,e*(p-1))-(j+1)*vn
                    assert vp(f,p)+Q(n,e) >= 0
                    prev = f
                    counts['recurrence'] += 1

print(counts)
print('exact total', sum(counts.values()))

# Numerical check only: independent formulas for the alternating central
# Fourier coefficient, using the derivative of pi/(B*sinh(pi*B)) and
# Poisson summation with the half-integer Bessel expansion.
mp.mp.dps = 65
B = sp.Symbol('B', positive=True)
F = sp.pi/(B*sp.sinh(sp.pi*B))
num_checks = 0
max_err = mp.mpf('0')
for s in range(2, 6):
    F = -sp.diff(F,B)/(2*(s-1)*B)
    direct = sp.lambdify(B,F,'mpmath')
    for Y in (1, 2, 4, 8, 16, 32):
        Y = mp.mpf(Y)
        for n in (1,3):
            b = n*Y
            series = mp.mpf('0')
            for i in range(32):
                nu = mp.mpf(i)+mp.mpf('0.5')
                z = 2*mp.pi*b*nu
                K = mp.sqrt(mp.pi/(2*z))*mp.exp(-z)*sum(
                    mp.mpf(factorial(s-1+l))/(factorial(l)*factorial(s-1-l)*(2*z)**l)
                    for l in range(s))
                series += 4*mp.sqrt(mp.pi)/factorial(s-1)*(mp.pi*nu/b)**(mp.mpf(s)-mp.mpf('0.5'))*K
            a = direct(b)
            assert a > 0 and series > 0
            err = abs(a-series)/a
            assert err < mp.mpf('1e-55')
            max_err = max(max_err,err)
            num_checks += 1
print('numerical Fourier checks',num_checks,'max relative discrepancy',mp.nstr(max_err,6))
