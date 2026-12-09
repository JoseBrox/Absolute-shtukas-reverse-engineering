"""Finite good-prime tests on the nine global residual generators of CB81."""
from collections import Counter
from itertools import product

from check_canonical_marked_digits import generators, parity_at
from check_fourth_power_characters import squareclass
from check_gt_pencil_fiber import UNITS, rank


def character_rows():
    for d1, d3, a, b, c in generators():
        twist = 10 if parity_at(c, (5,)) else 1
        yield tuple(map(squareclass, (d1, d3, a, b*twist, c*twist)))


def observations(rows, signature):
    return [sum(((entry & signature).bit_count() % 2) << j
                for j, entry in enumerate(row)) for row in rows]


def signature(prime):
    assert all(unit % prime for unit in UNITS)
    return sum(int(pow(unit % prime, (prime-1)//2, prime) != 1) << j
               for j, unit in enumerate(UNITS))


def main():
    rows = list(character_rows())
    ranks = Counter()
    for sign in range(1 << len(UNITS)):
        masks = observations(rows, sign)
        ranks[rank(masks) - rank(masks[:5])] += 1
    assert ranks == {0:30, 1:64, 2:20, 3:14}
    assert observations(rows, signature(13)) == [0]*5 + [18, 5, 0, 20]
    masks29 = observations(rows, signature(29))
    masks79 = observations(rows, signature(79))
    assert list(zip(masks29, masks79)) == [
        (0,1), (20,1), (5,10), (16,10), (2,0), (24,18), (12,20), (18,0), (5,5)]
    joint = [a + (b << 5) for a, b in zip(masks29, masks79)]
    assert (rank(joint), rank(joint[:5])) == (9,5)
    readouts = (320,328,212,456)
    for i, mask in enumerate(readouts):
        assert [(mask & value).bit_count() % 2 for value in joint] == [
            int(j == 5+i) for j in range(9)]
    lam = 96*pow(215, -1, 13) % 13
    assert lam == 10
    assert 1 + sum((y*y-x*(x-1)*(x-lam)) % 13 == 0
                   for x,y in product(range(13),repeat=2)) == 16
    assert all(pow(d % 13,6,13) == 1 for d in (-1,1290,25585))
    print("All 128 signatures checked. Single-prime quotient rank at most three.")
    print("At 13, rank three and torsion vanishes. At 29 and 79, all nine rows separate.")
    print("Four explicit parity tests kill torsion and recover the independent residuals.")


if __name__ == "__main__":
    main()
