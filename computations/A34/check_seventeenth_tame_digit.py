"""Verify the single remaining non-toric correction at seventeen."""
from itertools import product

from check_full_mod_eight_synchronization import quotient
from check_integral_tame_characters import PLACES, b_inverse, global_to_tate, integral_relation


def main():
    z = [1,2,1,3,1]
    expected = {3:(0,0,0,0,0), 5:(0,0,0,0,0), 7:(0,0,0,0,0),
                17:(0,0,0,4,0), 43:(0,0,0,0,0)}
    for p,(cusp,B) in PLACES.items():
        R = integral_relation(p)
        d,U = quotient(p)
        signs = (1,-1) if p in (5,17) else (1,)
        for s in signs:
            w = global_to_tate(z,p,s*cusp/16,b_inverse(B))
            v = [(w>>i)&1 for i in range(10)]
            boundary = [sum(a*b for a,b in zip(row,v))//2 for row in R]
            coords = []
            for modulus,row in zip(d,U):
                x = sum(a*b for a,b in zip(row,boundary))
                coords.append(x.numerator*pow(x.denominator,-1,modulus)%modulus)
            assert tuple(coords) == expected[p]
            if p==17:
                assert v == [0,0,0,1,0]+[0]*5
                assert boundary == [0]*4+[4*17**5]
                assert all(x%8==0 for x in R[-1])
                assert R[0] == [0]*5+[1-17**5]+[0]*4
                assert (1-17**5)%32==16
    D = (2,2,4,8,16)
    four = {tuple(4*a%d for a,d in zip(k,D)) for k in product(*(range(d) for d in D))}
    eight = {tuple(8*a%d for a,d in zip(k,D)) for k in product(*(range(d) for d in D))}
    assert len(four)==8 and len(eight)==2
    assert len({c for c in four if c[-1]==0})==2
    print('The correction has zero tame defect off 17 and a single length-three-factor bit at 17.')
    print('On the order-sixteen factor the toric row is 1-17^5, of exact valuation four.')


if __name__ == '__main__':
    main()
