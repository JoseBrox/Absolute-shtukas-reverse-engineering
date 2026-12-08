"""CB9-12/GT7-10: exact synthetic lattice/operator tests; numerical Fourier tests.
No computation of actual Galois representations or integral period rings.
"""
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, gcd, prod
from random import Random
import sys
import sympy as sp
import mpmath as mp
from check_reduced_residue_carrying import channel


def test_characters():
    n = 0
    for a, b in product(range(-20, 21), repeat=2):
        x, y = (-1 if a % 2 else 1), (-1 if b % 2 else 1)
        assert x+y+x*y == 4*int(a % 2 == b % 2 == 0)-1
        assert x-x*y == x*(1-y)
        n += 1
    # elementary bound used in the proof of strict theta log-convexity
    assert sum(Q(3**j, factorial(j)) for j in range(9)) > 20
    t = Q(1, 20)
    assert 2*t*(1+t)/(1-t)**3 < Q(1, 2)
    return n


def test_crt():
    count = 0
    for a, b in product(range(1, 81), repeat=2):
        c = a+b
        if c <= 32 or gcd(a, b) != 1:
            continue
        data = [channel(z) for z in (min(a,b), max(a,b), c)]
        assert data[1] and data[2]
        if data[0] is None:
            continue
        A, B, C = [z[0] for z in data]
        assert gcd(A, B*C) == gcd(B, C) == 1
        # alpha=A and beta=-A mod B, +A mod C
        t = (-2*A*pow(C, -1, B)) % B
        v = (A+C*t) % (B*C)
        if 2*v > B*C:
            v -= B*C
        assert (A+v) % B == (A-v) % C == 0
        assert 2*abs(v) <= B*C
        assert sp.Matrix([[A, 0], [v, B*C]]).det() == A*B*C
        count += 1
    return count


def test_tame():
    rng = Random(20261208)
    count = 0
    for k, d, D in product(range(2, 15, 2), (1, 2, 3, 5, 16, 63), (1, 6, 70)):
        mat = sp.zeros(k+1, k)
        for j in range(k):
            for i in range(j+1, k+1):
                mat[i, j] = comb(k-j, i-j)*(2*d)**(i-j)
        pure = mat[1:, :]
        assert pure.det() == (2*d)**k*factorial(k)
        w = sp.Matrix([D*d] + [rng.randrange(-100,101) for _ in range(k)])
        raw = w.row_join(mat)
        assert raw.det() == D*d*(2*d)**k*factorial(k)
        normalized = raw/d
        C = D*2**k*factorial(k)
        assert normalized.det() == C
        assert all(x.q == 1 for x in d*normalized)
        assert all(x.q == 1 for x in (d*C)*normalized.inv())
        count += 1
    return count


def test_cross_weight():
    count = 0
    for p, k, s in product((2, 3, 5), range(2, 15, 2), range(1, 5)):
        l = k+2*s
        F = sp.diag(*[sp.Rational(p)**(-j-1) for j in range(k+1)])
        G = sp.diag(*[sp.Rational(p)**(s-j-1) for j in range(l+1)])
        N = sp.zeros(k+1)
        M = sp.zeros(l+1)
        for j in range(k): N[j+1,j] = k-j
        for j in range(l): M[j+1,j] = l-j
        maps = []
        for j in range(k+1):
            X = sp.zeros(l+1,k+1)
            X[j+s,j] = 1
            assert G*X == X*F
            maps.append(sp.Matrix((l+1)*(k+1),1,list(M*X-X*N)))
        assert sp.Matrix.hstack(*maps).rank() == k+1
        count += 1
    return count


def test_central_homotopy():
    count = 0
    x = sp.Symbol('x')
    for n in (3, 5, 7, 9, 11, 25, 27, 49):
        f = x**n-1
        A = sum(x**j for j in range(n))
        J = sum(j*x**j for j in range(n))
        B = J-(n-1)//2*A
        for a in range(n):
            D = (x-1)*x**a
            H = x**((-a)%n)*B
            assert sp.rem(D*H-(n-A),f,x) == 0
            assert sp.rem(A*H,f,x) == 0
            count += 1
    return count


def test_pd_range():
    count = 0
    for p in list(sp.primerange(5, 50)):
        for k in range(2, p-2, 2):
            for n in range(1, 2*p*p+1):
                v = 0
                t = n
                while t % p == 0:
                    v += 1
                    t //= p
                assert Q((p-2)*n, p-1)-(k+1)*v > 0
                count += 1
    return count


def numerical_fourier():
    # Positive half-frequency Fourier transform and the adjacent-moment ratio.
    # High precision numerical consistency only; analytic proof is separate.
    mp.mp.dps = 60
    count = 0
    for r, B, nu in product(range(2, 9), (1, mp.mpf('1.5'), 3, 10), (mp.mpf('.5'), mp.mpf('1.5'))):
        def I(j):
            return 2*(mp.pi*nu/B)**(mp.mpf(j)-mp.mpf('.5'))*mp.besselk(mp.mpf(j)-mp.mpf('.5'), 2*mp.pi*nu*B)
        z = B**2*I(r+1)/I(r)
        rhs = r-mp.mpf('.5')+(mp.pi*nu)**2*I(r-1)/I(r)
        assert abs(z-rhs) < mp.mpf('1e-50')*max(1,abs(z))
        assert 1-2*z/r < -1+mp.mpf(1)/r
        count += 1
    return count


if __name__ == '__main__':
    print('Python', sys.version.split()[0], 'SymPy', sp.__version__, 'mpmath', mp.__version__)
    results = {name: fn() for name, fn in [('characters', test_characters), ('CRT', test_crt), ('tame', test_tame), ('cross_weight', test_cross_weight), ('central_homotopy', test_central_homotopy), ('PD_range', test_pd_range)]}
    print(results, 'exact cases', sum(results.values()))
    print('numerical Fourier cases', numerical_fourier())
