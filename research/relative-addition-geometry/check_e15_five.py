"""Exact Pythagorean branch, valuation-matrix, and first-fiber checks."""
from fractions import Fraction
from math import gcd, isqrt, prod
from sympy import Matrix


def vp(x, p):
    count = 0
    while x % p == 0:
        count += 1
        x //= p
    return count


def is_prime(x):
    return x > 1 and not any(x % d == 0 for d in range(2, isqrt(x)+1))


for j in range(64):
    m, n = 22+5610*j, 5
    u, v, w = 2*m*n, m*m-n*n, m*m+n*n
    a, b, c = u*u, v*v, w*w
    assert a+b == c and 2*a <= c and gcd(a, b) == 1
    for numerator, p, sign in ((v,5,1),(v,11,-1),(u,17,1),(u,3,-1)):
        assert numerator % p == sign*w % p and w % p
    if j == 0:
        assert w == 509 and is_prime(w)
        depths = [vp(x,p) for x,p in zip([a,a,b,b,c],[5,11,17,3,w])]
        assert depths == [2,2,2,6,2]
        cross = -Fraction(63,4)
        matrix = Matrix([[1,0,0,0,cross],[1,0,0,1008,cross],
                         [0,1,0,cross,0],[0,1,0,cross,1008],[0,0,1,53,-7]])
        assert abs(matrix.det())*prod(depths) == 97542144
        print((a,b,c), depths, "absolute five-row determinant", 97542144)
print("Branch signs and primitivity checked on 64 family members.")
