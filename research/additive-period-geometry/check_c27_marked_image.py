"""Reproduce the finite image calculation from the CB76, A184 and A193 rows."""
from itertools import product


def dot_mod_two(first, second):
    return sum(a * b for a, b in zip(first, second)) % 2


def determinant(columns):
    a, b, c = columns
    return (a[0] * (b[1]*c[2] - b[2]*c[1])
            - a[1] * (b[0]*c[2] - b[2]*c[0])
            + a[2] * (b[0]*c[1] - b[1]*c[0]))


def main():
    good_rows = ((1,1,1,1), (0,1,1,0), (1,0,1,0), (1,0,0,0))
    eta_row = (0,1,0,1)
    z_row = (1,1,0,0)
    # Direct Legendre symbols of A184's four canonical norm pairs at 13.
    norm_pairs = ((1,-119),(15,-51),(1,-714),(15,-34))
    at_13 = lambda d: int(pow(d % 13,6,13) == 12)
    assert tuple(at_13(a) for a,c in norm_pairs) == eta_row
    assert tuple(at_13(a) ^ at_13(c) for a,c in norm_pairs) == z_row
    assert all(at_13(d) == 0 for d in (1,1290,25585,-714))
    # Twice the level-sixteen image, which has three independent first digits.
    kernel = tuple(product(range(0,32,8), repeat=3))
    joint = set()
    for residual in product(range(2),repeat=4):
        bits = tuple(dot_mod_two(row,residual) for row in good_rows)
        u, v = dot_mod_two(eta_row,residual), dot_mod_two(z_row,residual)
        assert u == bits[0] ^ bits[2]
        assert v == bits[1] ^ bits[2]
        for x,y,z in kernel:
            joint.add((bits,(4*u+x,4*u+y,4*v+z)))
    actual = {value for _, value in joint}
    possible = {(4*a,4*b,4*c) for a,b,c in product(range(8),repeat=3) if (a-b)%2==0}
    assert len(joint)==1024 and len(actual)==256 and actual==possible
    assert ((0,0,0,1),(0,0,0)) in joint
    columns = ((4,4,0),(0,0,4),(0,8,0))
    assert set(columns)<=actual and abs(determinant(columns))==128
    # Three zero-residual generators give the 8*coordinate terms. The two
    # positive norm inputs below give (u,v)=(1,0) and (0,1).
    repairs = 0
    for a,b,c in product(range(32),repeat=3):
        if any(8*h % 32 for h in (a,b,c)):
            continue
        for s,t in product(range(8),repeat=2):
            vanishes = (4*(a+b)+16*(s+t))%32 == 0 and (4*c+16*t)%32 == 0
            parities = s%2 == (a//4+b//4+c//4)%2 and t%2 == (c//4)%2
            assert vanishes == parities
            repairs += vanishes
    assert repairs == 8192
    print('256 marked triples, 1,024 joint outputs and 8,192 one-prime local tuples; determinant index 128.')


if __name__ == '__main__':
    main()
