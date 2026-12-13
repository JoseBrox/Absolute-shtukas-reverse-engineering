"""Exact checks for the Gaussian family in IR38. Python 3, standard library."""

from fractions import Fraction as F
from math import gcd, isqrt


def mul(z, w):
    a, b = z
    c, d = w
    return a*c-b*d, a*d+b*c


def power(z, m):
    w = (1, 0)
    while m:
        if m & 1:
            w = mul(w, z)
        z = mul(z, z)
        m //= 2
    return w


def valuation(x, p):
    assert x
    v = 0
    while not x % p:
        x //= p
        v += 1
    return v


def primes(h):
    return [p for p in range(2, h+1) if all(p % q for q in range(2, isqrt(p)+1))]


def radical(n):
    assert n
    ans = 1
    d = 2
    while d*d <= n:
        if n % d == 0:
            ans *= d
            while n % d == 0:
                n //= d
        d += 1
    return ans*n


def system(a, J, r, P):
    assert r % P == 0 and P > J >= 5
    conditions = [(17*a, 32), (a+3, 9), (a+5, 25), (1, P)]
    for q in primes(J)[3:]:
        def good(u):
            x = pow(u, r, q)
            y0, x0 = power((1, x), 2*r)
            return x*(1+x*x)*x0*y0 % q != 0
        c = next(u for u in range(1, q) if good(u))
        conditions.append((a*c, q))
    b, M = 0, 1
    for v, m in conditions:
        b += M*((v-b)*pow(M, -1, m) % m)
        M *= m
    assert all((b-v) % m == 0 for v, m in conditions)
    return b, M


def build(a, b, r):
    A, B = a**r, b**r
    D = (A*A+B*B)//2
    Y, X = power(((A*A-B*B)//2, A*B), r)
    return A, B, D, Y, X


def test(a, b, J, r, P, with_rad=False):
    k = 2*r
    A, B, D, Y, X = build(a, b, r)
    L, R, H = X*X, Y*Y, D**k
    assert L+R == H and gcd(L, R) == 1
    assert abs(X) % (A*B*P) == 0 and X*Y
    m0 = B*(X//A)*Y
    u = L-m0
    assert valuation(X, P) == valuation(A, P)+1
    assert valuation(m0, P) == 1 and valuation(u, P) == 1
    assert valuation(R, 2) == 8 and valuation(m0, 2) == 4
    assert (L-R-1) % 4 == 0 and (L*R) % 16 == 0
    assert gcd(L*L+L*R+R*R, L*R*H) == 1
    assert gcd(H, u) == gcd(H, H-u) == D
    assert gcd(A, X//(A*P)) == 1
    assert m0 % (X//A) == 0 and m0 % Y == 0
    assert H//D == D**(k-1)
    for p in primes(J)[1:]:
        if p in (3, 5):
            assert valuation(R, p) == 2 and L*H % p
        else:
            assert L*R*H % p
    if with_rad:
        # rad(b) controls the part remaining after a^r and b^r are removed.
        assert abs(X)//(A*B) % P == 0
        assert gcd(abs(X)//(A*B)*radical(b), abs(X)) % (P*radical(b)) == 0
    return L, H, u


def local():
    total = 0
    for J, P in ((5, 7), (7, 11), (11, 13), (13, 17), (17, 19), (19, 23), (23, 29)):
        for n in (4, 8, 12):
            a = P**n
            b0, M = system(a, J, P, P)
            for i in range(3):
                test(a, b0+i*M, J, P, P, with_rad=(J <= 11))
                total += 1
    # A squarefree product r with more than one prime.
    b, M = system(7, 5, 7*11, 7)
    test(7, b, 5, 7*11, 7)
    return total+1


# Enclose g(t)=1-E(t)/K(t). All bounds are integer multiples of 1/S.
# a_j=binom(2j,j)^2 t^j / 16^j, tail after M <= a_M*t/(1-t).
S = 2**256


def up(x, d):
    return -((-x)//d)


def g_bounds(num, den, M=1800):
    assert 0 < num < den
    lo = hi = S
    Klo = Khi = Elo = Ehi = S
    for j in range(1, M+1):
        m, d = (2*j-1)**2*num, (2*j)**2*den
        lo, hi = lo*m//d, up(hi*m, d)
        Klo += lo
        Khi += hi
        Elo -= up(hi, 2*j-1)
        Ehi -= lo//(2*j-1)
    tail = up(hi*num, den-num)
    Khi += tail
    Elo -= tail
    assert Elo > 0
    return 1-F(Ehi, Klo), 1-F(Elo, Khi)


def bound(L, H, u):
    gl, gu = g_bounds(L, H)
    hl, hu = g_bounds(H-L, H)
    # The Legendre identity gives w=(1-g(t)-g(1-t))/2.
    wl, wu = (1-gu-hu)/2, (1-gl-hl)/2
    fl, fu = (1+gl-hu)/2, (1+gu-hl)/2
    zl, zu = fl-F(u, H), fu-F(u, H)
    assert 0 < wl <= wu and zl*zu > 0
    return min(abs(zl), abs(zu))/wu, max(abs(zl), abs(zu))/wl


def examples():
    J, P, r = 5, 7, 7
    inputs = (
        (18, 1454194052992129),
        (22, 3491519921098338529),
        (26, 8383139330556953221729),
    )
    for n, b in inputs:
        a = P**n
        b0, M = system(a, J, r, P)
        assert (b-b0) % M == 0
        L, H, u = test(a, b, J, r, P)
        assert 0 < u < H and H//40 < L < H//3
        low, high = bound(L, H, u)
        assert 0 < low < high < F(1, 1000000)
        print("n", n, "b", b, "a*S between", int(low*a), "and", int(high*a)+1)


if __name__ == "__main__":
    print("model and residue tests", local())
    examples()
