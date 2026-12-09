"""Finite exact arithmetic checks for the local cusp formulas; no Hodge computation."""
from fractions import Fraction as Q
from math import comb, prod

import example_point as ex


def vp(x, p):
    return ex.val(Q(x), p)


def residue(x, modulus):
    return ex.mod(Q(x), modulus)


NODES = list(range(-2, 4))
C = [(-1)**(3-m)*comb(5, m+2) for m in NODES]
WEIGHTS = [15*4**4, -6*8**4, 12**4]


def check_coefficients():
    for m in (1, 2, 3):
        assert WEIGHTS[m-1] == sum(c*(4*k)**4 for k,c in zip(NODES,C) if abs(k)==m)
    assert sum(WEIGHTS)==0
    assert sum(c*m**8 for c,m in zip(C,NODES))==5040
    assert sum(c*m**10 for c,m in zip(C,NODES))==52920
    # Lower-moment boundary coefficients on the regular X column.
    assert sum(c*(-1 if m%2 else 1) for c,m in zip(C,NODES))==-32
    return 7


def check_valuations():
    B_explicit = Q(2127096823966848556207895865601,2127096823462554944807040595200)
    a,b,c = ex.A_NUM, ex.B_NUM, ex.C_NUM
    M = 8*a*b*c**2
    roots_raw = [0,c*c,a*c]
    primes = [2,3,5,7,17,43]
    count=0
    example_rows={}
    # The first mark is the published CRT witness. Both others have
    # the same original depths; the final mark is at a different scale.
    for scale,B in ((1,B_explicit),(1,1+Q(1,M)),(2,1+Q(1,M*M))):
        x_leg=B**2
        x_raw=c*c*x_leg
        y2_raw=prod(x_raw-e for e in roots_raw)
        z4=x_raw**4/y2_raw**2
        for e_leg,e_raw in zip(ex.ROOTS,roots_raw):
            delta=prod(e_raw-f for f in roots_raw if e_raw!=f)
            ratios=[ex.psi5(e_leg)/ex.psi5(ex.add_torsion_x(ex.mul_x(x_leg,m),e_leg))
                    for m in (1,2,3)]
            predicted=4**4*420*25*24*delta*z4
            for p in primes:
                for ratio in ratios:
                    assert vp(ratio,p)==0
                    count+=1
                n=vp(predicted,p)
                modulus=p**(n+1)
                u=prod(pow(residue(r,modulus),exponent,modulus)
                       for r,exponent in zip(ratios,WEIGHTS))%modulus
                assert (u-1-residue(predicted,modulus))%modulus==0
                assert (u-1)%modulus!=0
                count+=2
                if B==B_explicit:
                    example_rows.setdefault(p,[]).append(n)
    print("Explicit CRT mark, valuation rows in order 0,1,lambda:", example_rows)
    return count


if __name__=="__main__":
    print("Difference-coefficient checks:",check_coefficients())
    print("Division-polynomial valuation and leading-congruence checks:",check_valuations())
