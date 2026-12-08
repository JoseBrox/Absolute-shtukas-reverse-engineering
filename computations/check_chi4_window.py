"""Exact certificate for the chi_4 Weil form on intervals of length 4/5."""
from fractions import Fraction as F
from math import factorial


def atan_lo(x):
    return x - x**3 / 3


def atan_hi(x):
    return atan_lo(x) + x**5 / 5


def log_lo(x, n=12):
    z = (x-1)/(x+1)
    return 2*sum(z**(2*k+1)/(2*k+1) for k in range(n))


def lower_symbol(y):
    t = y/2
    return -F(17,20) + sum(
        t*t / ((F(n)+F(3,4))*((F(n)+F(3,4))**2+t*t))
        for n in range(10)
    )


def main():
    # Machin's formula and alternating arctan series certify pi bounds.
    pi_lo = 16*atan_lo(F(1,5))-4*atan_hi(F(1,239))
    pi_hi = 16*atan_hi(F(1,5))-4*atan_lo(F(1,239))
    assert pi_lo > F(157,50) and pi_hi < F(22,7)
    # Euler constant < H_200-log(200); 200=2^7*(25/16).
    H200 = sum(F(1,k) for k in range(1,201))
    assert H200-7*log_lo(F(2))-log_lo(F(25,16)) < F(29,50)
    # ln(2*pi)<46/25 by the positive exponential Taylor series.
    assert sum(F(46,25)**k/factorial(k) for k in range(11)) > F(44,7)
    # The first prime with nonzero chi_4 Euler trace is 3; log(3)>4/5.
    assert log_lo(F(3)) > F(4,5)
    # The symbol lower bound is increasing on y>=0, so beyond 5 the
    # clipped weight (1-S)_+ vanishes. Left Riemann sum bounds its mass.
    assert lower_symbol(F(5)) > 1
    step = F(1,20)
    mass_upper = step/F(157,50)*sum(
        max(F(0), 1-lower_symbol(k*step)) for k in range(100))
    assert mass_upper < F(23,20)
    assert 1-F(4,5)*mass_upper > F(2,25)
    print('Exact certificate: mass < 23/20; chi_4 form > (2/25)||f||^2 for nonzero tests of support length <= 4/5.')


if __name__ == '__main__':
    main()
