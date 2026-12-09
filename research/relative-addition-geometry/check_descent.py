"""Exact checks of the local fibers' finite presentations and Legendre sections."""
from fractions import Fraction
from itertools import product

from sympy import Matrix, Poly, Rational, symbols
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def truncations():
    count = 0
    for a, b, d, n in product((-6, -1, 2, 5), (0, 1, 3), (1, 2), range(1, 7)):
        f = (a, b, d)
        matrix = Matrix(n, n, lambda i, j: f[i-j] if 0 <= i-j < len(f) else 0)
        smith = smith_normal_form(matrix, domain=ZZ)
        assert abs(smith.det()) == abs(a)**n
        count += 1
    return count


def double_over_parameter():
    # Polynomial degrees of X(2^j P) over the lambda-line, using exact Q-polynomials.
    count = 0
    t = symbols('t')
    lam = Poly(t, t, domain='QQ')
    for c in (-2, Rational(1, 2), 2, 3, Rational(25, 9)):
        num, den = Poly(c, t, domain='QQ'), Poly(1, t, domain='QQ')
        for j in range(1, 5):
            up = (num**2 - lam*den**2)**2
            down = 4*num*den*(num-den)*(num-lam*den)
            common = up.gcd(down)
            num, den = up.exquo(common), down.exquo(common)
            assert max(num.degree(), den.degree()) == 2*4**(j-1)
            count += 1
    return count


def add(left, right, lam):
    if left is None or right is None:
        return right if left is None else left
    x, y = left
    z, w = right
    if x == z and y == -w:
        return None
    if left == right:
        slope = (3*x*x - 2*(1+lam)*x + lam)/(2*y)
    else:
        slope = (w-y)/(z-x)
    x3 = slope*slope + 1+lam-x-z
    return x3, -y+slope*(x-x3)


def halves():
    count = 0
    for m in range(2, 10):
        r1 = Fraction(m*m+1, 2*m)
        r2 = Fraction(m*m-1, 2*m)
        c = r1*r1
        for j in range(1, 17):
            s = Fraction(j, 5)
            lam = c-s*s/(c*(c-1))
            if lam in (0, 1):
                continue
            def half(value):
                r3 = -value/(r1*r2)
                b = r1*r2+r1*r3+r2*r3
                return c+b, -value-(r1+r2+r3)*b
            g = half(s)
            x, y = g
            assert y*y == x*(x-1)*(x-lam)
            assert add(g, g, lam) == (c, s)
            assert add(g, half(-s), lam) == (lam, 0)
            count += 3
    return count


if __name__ == '__main__':
    print('Truncated arithmetic disc indices:', truncations())
    print('Exact rational-function doubling degrees:', double_over_parameter())
    print('Exact half and deck-trace assertions:', halves())
