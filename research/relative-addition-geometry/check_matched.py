"""Exact coefficient tests for the two marked chord rows and their arithmetic cost."""
from fractions import Fraction
from math import comb
from itertools import product


def valuation(x, p):
    if not x:
        raise ValueError('valuation of zero')
    def multiplicity(n):
        n, v = abs(n), 0
        while n % p == 0:
            n //= p
            v += 1
        return v
    q = Fraction(x)
    return multiplicity(q.numerator) - multiplicity(q.denominator)


def check_rows():
    rows = [(72, 12, -7, -3, 6), (72, 3, -14, -3, 12)]
    for i, row in enumerate(rows, 1):
        for m in range(-2, 4):
            c = (-1)**(3-m)*comb(5, m+2)
            value = c*sum(v*comb(4,j)*m**j for j,v in enumerate(row))
            assert value == 720*(int(m == i)-int(m == 0))
    return 12


def check_determinants():
    # Deliberately include coefficients with all allowed p-denominators.
    ax = {n: Fraction((-1)**n, n) for n in range(1, 24, 2)}
    az = {n: Fraction(1, n) for n in range(2, 25, 2)}
    ax[1], az[2] = Fraction(-16), Fraction(384)
    def chord(a, t, u, i):
        return sum(c*t**n*(u**(i*n)-1) for n,c in a.items())
    checks = 0
    for p,d,alpha,unit in product((7, 11, 13, 17), (1, 2, 3), (1, 2), (1, 3)):
        t,u = p**d, 1+unit*p**alpha
        det = chord(ax,t,u,1)*chord(az,t,u,2)-chord(ax,t,u,2)*chord(az,t,u,1)
        factored = sum(a*b*t**(n+m)*(u**n-1)*(u**m-1)*(u**m-u**n)
                       for n,a in ax.items() for m,b in az.items())
        assert det == factored
        raw = valuation(det,p)
        assert raw == 3*d+3*alpha
        assert raw-2*d-3*alpha-2+(1-d) == -1
        assert raw-2*d-3*alpha-1+(1-d) == 0
        checks += 4
    return checks


if __name__ == '__main__':
    print('Exact marked row evaluations:', check_rows())
    print('Exact determinant, lattice and cost assertions:', check_determinants())
