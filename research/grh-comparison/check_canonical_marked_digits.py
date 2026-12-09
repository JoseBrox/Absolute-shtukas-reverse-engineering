"""Global mod-32 marked digits and the tame obstruction to direct Kummer transfers."""
from itertools import product

from check_fourth_power_characters import (encode, squareclass, subspace,
                                         torsion_characters)
from check_gt_pencil_fiber import LAMBDA, ONE_MINUS, unit_part
from check_marked_digits import digits, squareclass as representative
from check_strict_sixty_four import solvable
from check_tame8 import local_relation, sym4


def parity_at(d, primes):
    return sum(unit_part(d, p)[0] for p in primes) % 2


def generators():
    for j, chars in enumerate(torsion_characters()):
        q = [int(i == j) for i in range(5)]
        d1 = ONE_MINUS**q[0] * (-1)**q[1] * LAMBDA**q[2]
        d3 = ONE_MINUS**q[2] * (-1)**q[3] * LAMBDA**q[4]
        yield (d1, d3, *(representative(c) for c in chars))
    for norm, index in ((-1190, 3), (-34, 1), (-714, 3), (-510, 1)):
        z = 15 if index == 1 else 1
        yield (norm if index == 1 else 1, norm if index == 3 else 1,
               z, 1, z*norm)


def check_digits():
    assert local_relation(5, 32)[0] == [0]*5 + [12, 0, 0, 0, 0]
    vectors = []
    chars = []
    residuals = []
    for d1, d3, a, b, c in generators():
        twist = 10 if parity_at(c, (5,)) else 1
        b, c = b*twist, c*twist
        assert not parity_at(c, (5,))
        eta = parity_at(d1, (7, 17))
        zed = parity_at(d1*d3, (2, 3))
        assert digits(a, b, c, d1, d3) == (eta, eta, zed)
        vectors.append(eta | eta << 1 | zed << 2)
        chars.append(encode(tuple(map(squareclass, (a, b, c))), 7))
        residuals.append(squareclass(d1) | squareclass(d3) << 7)
    assert len(subspace(residuals)) == 512
    assert vectors == [0]*5 + [4, 7, 0, 3]
    assert subspace(vectors) == {0, 3, 4, 7} and len(subspace(chars)) == 32
    # Finite duality on the three primitive local markings of order at most 8.
    allowed = [r for r in product(range(8),repeat=3)
               if all((r[0]*i+r[1]*j+r[2]*z) % 2 == 0
                      for i,j,z in ((1,1,0),(0,0,1)))]
    assert len(allowed) == 128
    assert all((x-y)%2 == 0 and z%2 == 0 for x,y,z in allowed)
    print("Nine residual generators; exact digit image {000,001,110,111} at 32.")
    print("Global fourth-power character rank five; supported subgroup of order 128.")


def fixed_lift(p, shear, residual):
    modulus = 32
    ip = pow(p, -1, modulus)
    sym = sym4((ip,-ip*2*shear,0,1),modulus)
    operator = [[int(i == j)-ip*sym[j][i] for j in range(5)] for i in range(5)]
    # A primitive fixed point is residual + 2*x.
    rhs = [-sum(a*b for a,b in zip(row,residual)) for row in operator]
    return solvable([[2*v for v in row] for row in operator],rhs,modulus)


def check_transfers():
    frames = {3:(0,1,1,0), 5:(1,1,1,0)}
    for p,(a,b,c,d) in frames.items():
        for frame in ((a,b,c,d), (a,a^b,c,c^d)):
            basis = sym4(frame, 2)
            counts = []
            for indices in ((1,), (3,), (1,3)):
                residual = [sum(basis[j][i] for j in indices) % 2 for i in range(5)]
                counts.append(sum(fixed_lift(p,u,residual) for u in range(16)))
            assert counts == ([0,0,0] if p == 3 else [0,0,8])
    candidates = {1:(-1190,), 3:(-1190,-714,15,25585)}
    for norms in candidates.values():
        assert all(any(parity_at(d,(p,)) for p in (3,5)) for d in norms)
    print("All 192 tame fixed-point tests passed. No nontrivial A179 norm survives at 32.")


if __name__ == "__main__":
    check_digits()
    check_transfers()
