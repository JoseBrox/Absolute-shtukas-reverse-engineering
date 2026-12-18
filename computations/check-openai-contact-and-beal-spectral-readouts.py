"""Exact arithmetic controls for the two independent source-comparison notes."""
from fractions import Fraction as F
from itertools import product
from math import factorial

import sympy as S


def companion(polynomial, x):
    pp = S.Poly(polynomial, x)
    assert pp.LC() == 1
    n = pp.degree()
    ret = S.zeros(n)
    for j in range(n - 1):
        ret[j + 1, j] = 1
    for j in range(n):
        ret[j, n - 1] = -pp.nth(j)
    return ret


def check_contact():
    t, y, lam = S.symbols("t y lambda")
    p_rows = S.Matrix([[y, 0], [0, -1]])
    determinant = p_rows.det()
    vector = p_rows.adjugate() * S.Matrix([1, 1])
    assert vector == S.Matrix([-1, y])
    assert S.simplify(p_rows * vector - determinant * S.Matrix([1, 1])) == S.zeros(2, 1)
    numerator = (S.Matrix([[0, y]]) * vector)[0] + 2 * determinant
    assert S.factor(numerator) == y * (y - 2)
    point = {t: 1, y: 2}
    assert numerator.subs(point) == 0
    assert (S.diff(numerator, t) * vector[0] + S.diff(numerator, y) * vector[1]).subs(point) == 4
    assert S.series(2 * S.exp(-lam) - 2 + 2 * lam, lam, 0, 4).removeO() == lam**2 - lam**3 / 3
    # One plateau of point values is not stabilization of the polynomial ideal.
    x = S.symbols("x")
    for k in range(1, 20):
        poly = x**k
        assert all(S.diff(poly, x, j).subs(x, 0) == 0 for j in range(k))
        assert S.diff(poly, x, k).subs(x, 0) == factorial(k)
        for j in range(k):
            ideal_generators = [S.diff(poly, x, m) for m in range(j + 1)]
            assert S.groebner(ideal_generators, x).reduce(S.diff(poly, x, j + 1))[1] != 0
    # The actual repeated-squaring log chart has first term -x^(2^(m-1))/3.
    for m in range(1, 10):
        q = S.symbols("q")
        chain = x
        for _ in range(m - 1):
            chain = chain**2
        deg = S.degree(chain, x)
        first_two = -chain / q + chain**2 / (2 * q**2)
        assert S.degree(chain, x) == 2 ** (m - 1)
        assert S.Poly(first_two, x).nth(deg) == -1 / q
        assert all(j >= deg for (j,), _ in S.Poly(first_two, x).terms())
    for prime in (2, 3, 5, 7, 11, 13, 17, 19):
        ordinary = [S.diff(x**prime, x, j).subs(x, 0) for j in range(prime + 2)]
        assert all(int(k) % prime == 0 for k in ordinary)
        assert S.Poly(x**prime, x, modulus=prime).nth(prime) == 1
    assert S.Poly(x*x+x+1, x, modulus=2).is_irreducible
    assert (x*x+x+1).subs(x, 1) % 2 == 1


def log_interval(r, terms=24):
    assert r > 0
    if r < 1:
        low, high = log_interval(1 / r, terms)
        return -high, -low

    def core(v):
        y = (v - 1) / (v + 1)
        lo = 2 * sum(y ** (2*j+1) / (2*j+1) for j in range(terms))
        return lo, lo + 2*y**(2*terms+1) / ((2*terms+1)*(1-y*y))

    k = 0
    while r > 2:
        r /= 2
        k += 1
    lo, hi = core(r)
    twol, twoh = core(F(2))
    return lo + k*twol, hi + k*twoh


def check_spectral():
    u, t, yp, ym, q, P, Tr = S.symbols("u T Y_plus Y_minus Q P Tr")
    f = lambda x, coeff, const: x**3 - 3*coeff*x - const
    G = (t**3-q)**2 - 3*Tr*t*(t**3-q) + 9*P*t*t
    assert S.expand(G.subs({Tr: yp+ym, P: yp*ym}) - f(t, yp, q)*f(t, ym, q)) == 0
    D = S.expand(S.resultant(f(u, yp, q), t**3-3*ym*t*u*u-q*u**3, u))
    assert S.expand(D - D.xreplace({yp: ym, ym: yp})) == 0
    sd, remainder, labels = S.symmetrize(D, [yp, ym], formal=True)
    assert remainder == 0
    assert S.expand(sd.subs(dict(labels)) - D) == 0
    assert S.Poly(D, t).degree() == 9 and S.Poly(D, t).LC() == 1
    count = 0
    for a, b, qvalue in product(range(4), range(4), range(1, 4)):
        one, two = companion(f(t, a, qvalue), t), companion(f(t, b, qvalue), t)
        assert S.expand(S.kronecker_product(one, two).charpoly(t).as_expr()
                        - D.subs({yp: a, ym: b, q: qvalue})) == 0
        six = companion(G.subs({P: a*b, Tr: a+b, q: qvalue}), t)
        assert S.expand(six.charpoly(t).as_expr() - f(t, a, qvalue)*f(t, b, qvalue)) == 0
        count += 1
    # Genuine nonlargest primitive triangle and original mixed-anchor triple.
    for A, B, C in [(15, 16, -1), (-23, 34992, -35015), (25, 9, 16)]:
        assert A == B + C
        M = max(map(abs, (A, B, C)))
        a, b, c = (F(abs(x), M) for x in (A, B, C))
        assert (b-c)**2 <= a*a <= (b+c)**2
        assert (b+c)**2-a*a <= 4*b*c  # exactly x_+ <= Q^2/4
    a, b, c = F(1,1000), F(1), F(1,10000)
    Q = F(101,50)
    assert (b+c)**2-a*a > 1 and a < b-c
    assert 2 > F(5,4)**3 and a*a/2 < F(1,100)**3
    assert F(-3,2)**3 - 3*F(5,4)*F(-3,2)-Q > 0
    assert F(3,2)**3 - 3*F(1,100)*F(3,2)-Q > 0
    return count


def check_sharp_envelope():
    u = S.symbols("u")
    den = 1-3*u*u+2*u**3
    delta = -6*u*den-2*(1-3*u*u)*S.diff(den, u)
    assert S.expand(delta-6*u*(u-1)*(4*u*u+u-1)) == 0
    # (107 + 51 sqrt(17))/4 = 79/2 + 102u*.
    assert S.rem(128*(1-3*u*u)-(79+204*u)*den**2, 4*u*u+u-1, u) == 0
    sqrt_upper = F("4.123106")
    assert sqrt_upper**2 > 17
    _, hi = log_interval((107+51*sqrt_upper)/4)
    assert hi/12 < F("0.364458")


if __name__ == "__main__":
    check_contact()
    print("contact: exact moving logarithmic pivot, 19 ideal chains, 9 squaring depths, 8 prime Hasse failures")
    print(f"spectral: {check_spectral()} exact companion/cross-pair packets, 3 genuine triangle tests")
    check_sharp_envelope()
    print("exact sharp envelope and certified archimedean upper decimal: 0.364458")
