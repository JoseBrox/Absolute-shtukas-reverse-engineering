"""Exact margins for AP-006.12b. Runs with the Python standard library."""
from fractions import Fraction as Q
from math import factorial
from itertools import product


def main():
    signs = [t for t in product((1, -1), repeat=3) if t[0]*t[1]*t[2] == 1]
    columns = list(zip(*[(1, *t) for t in signs]))
    assert all(sum(x*y for x,y in zip(a,b)) == 4*(a == b) for a in columns
               for b in columns)
    assert Q(3, 4)+Q(3, 12) == 1  # weighted Cauchy
    # In order X^2, Y^2, U^2, XX, YY, XY, UY
    coeff = (2*3+4, 1+4, 1, 2*3, 2*4-2, -2*4, -2)
    assert coeff == (10, 5, 1, 6, 6, -8, -2)
    terms = (3, 6, 4, 3, 3, 6, 12)
    total = sum(abs(a)*n for a,n in zip(coeff,terms))
    assert total == 172

    # pi > 3.141, and a positive Taylor lower bound on exp(9/2).
    phi0 = Q(399, 1000)
    assert phi0**2*2*Q(3141, 1000) > 1
    exp_lower = sum(Q(9, 2)**j/factorial(j) for j in range(25))
    h, eps = Q(1, 8), Q(209, 100000)
    assert h*h/12*(1+2*h*phi0) + 4*phi0/(27*exp_lower) < eps
    assert eps < Q(46, 1000)**2 and (1-Q(46, 1000))**2 > Q(91, 100)

    # s = 2 - 3/4 log_2(3), r^2 = s / (6(1-s/2)).
    s0 = Q(81127,100000)
    z = (2-s0)*Q(4,3)
    assert 3**z.denominator < 2**z.numerator
    r0, a0 = Q(47695,100000), Q(57735,100000)
    assert r0*r0 < s0/(6*(1-s0/2)) and 3*a0*a0 < 1

    y, u = Q(7,8), Q(5,4)
    b = 1+2*y*y-Q(2,3)*(1-eps)*y*y-4*y*(1-eps)*a0
    assert b < Q(54,10000)
    value = 4*u*u+8*y*y+12*b-24*u*y*r0*(1-eps)
    assert value < -Q(53,1000)
    assert value*Q(91,100) < -Q(45,1000)
    cost = total*8*(3*u)**2*Q(1,10**6)
    assert -Q(45,1000)+cost < -Q(25,1000)

    scores = [Q(-3)] + [(Q(i)+Q(1,2))*h for i in range(-24,24)] + [Q(3)]
    jumps = [b-a for a,b in zip(scores,scores[1:])]
    assert len(jumps) == 49 and min(jumps) > 0 and sum(jumps) == 6
    weight = sum(jumps)**2*(8*6*y+2*12*u*y)
    assert weight == 2457 and Q(25,1000)/weight > Q(1,100000)
    print("Verified 49-cut margins, 24 flag pairs, and lift coefficient 1/100000.")


if __name__ == "__main__":
    main()
