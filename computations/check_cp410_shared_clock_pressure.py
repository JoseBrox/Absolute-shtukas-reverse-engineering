"""Replay the numerical CP410 determinant-pressure test (Python standard library)."""
from fractions import Fraction as Q
from itertools import product, permutations

M = ((2,1,0,0), (0,2,1,0), (0,0,2,1), (1,0,0,1))

def det(A):
    return sum(
        (-1)**sum(p[i] > p[j] for i in range(4) for j in range(i+1,4))
        * A[0][p[0]] * A[1][p[1]] * A[2][p[2]] * A[3][p[3]]
        for p in permutations(range(4))
    )

assert det(M) == 7
assert abs(det(((1,0,0,0), *M[:3]))) == 1
rows = [tuple(sum(a*b for a,b in zip(row,x)) % 7 for row in M)
        for x in product(range(7),repeat=4)]
ranks = []
for m in range(16):
    n = len({tuple(t[j] for j in range(4) if (m>>j)&1) for t in rows})
    ranks.append(next(i for i in range(5) if 7**i == n))
assert ranks == [0,1,1,2,1,2,2,3,1,2,2,3,2,3,3,3]
assert (Q(ranks[0]+ranks[15],2),Q(sum(ranks),16)) == (Q(3,2),Q(31,16))
for h,expected in [(1,3),(2,7),(3,11)]:
    q = 7**h
    kernel = sum(1 for x in range(q) if (7*x)%q == 0)
    assert q**4//kernel == 7**expected
print("CP410 at 7: expected shared 3/2, independent 31/16; integral 7 log(2) - 1/2.")
