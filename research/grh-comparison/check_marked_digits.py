"""The three actual mod-eight marked evaluations of F4 on E_{96/215}."""
from math import comb, prod

from check_gt_pencil_fiber import LAMBDA, ONE_MINUS, UNITS, hilbert_bit, obstruction
from check_marked_lifts import kernel
from check_quartic_lifting import second


def digits(x, y, diagonal, d1, d3):
    """Quadratic characters are encoded by integer squareclass representatives."""
    def cup(a, b):
        return hilbert_bit(a, b, 2)
    ell = cup(x, -1) ^ cup(diagonal, -5)
    zed = cup(y, 2)
    eta = cup(x, 10) ^ cup(d1, 10)
    swapped_eta = cup(diagonal, -10) ^ cup(d1*d3, -10)
    assert eta == swapped_eta
    return eta, ell, zed


def squareclass(word):
    return prod(u for i, u in enumerate(UNITS) if (word >> i) & 1)


def compute():
    # The A140 reference numerator is divided by the unit 5.
    coeff = [2**j * comb(5, j+1) * pow(5, -1, 8) % 8 for j in range(5)]
    assert coeff == [1, 4, 0, 0, 0]
    # The four signed norm squareclasses and the extreme correction masks of A175.
    positive = []
    for norm, index in [(-1190, 3), (-34, 1), (-714, 3), (-510, 1)]:
        z0 = 15 if index == 1 else 1
        positive.append(digits(z0, 1, z0*norm, norm if index == 1 else 1,
                               norm if index == 3 else 1))
    assert positive == [(0, 1, 0), (1, 0, 0), (0, 0, 0), (1, 1, 0)]
    for i in range(5):
        q = [int(j == i) for j in range(5)]
        x = LAMBDA**(q[1] ^ q[2])
        y = ONE_MINUS**(q[2] ^ q[3])
        diagonal = (-LAMBDA*ONE_MINUS)**(q[1] ^ q[3])
        d1 = ONE_MINUS**q[0] * (-1)**q[1] * LAMBDA**q[2]
        d3 = ONE_MINUS**q[2] * (-1)**q[3] * LAMBDA**q[4]
        assert digits(x, y, diagonal, d1, d3) == (0, 0, 0)
    cols = [second(j, u) for j in (1, 3) for u in UNITS]
    cols += [obstruction(j, u) for j in range(5) for u in UNITS]
    rows = [sum(((c >> k) & 1) << i for i,c in enumerate(cols)) for k in range(35)]
    image = set()
    for v in kernel(rows):
        x, y = squareclass(v >> 14), squareclass(v >> 42)
        image.add(digits(x, y, x*y, 1, 1))
    assert image == {(0, 0, 0), (0, 1, 1)}
    all_digits = {(0, 0, 0)}
    for vector in positive + list(image):
        all_digits |= {tuple(a ^ b for a,b in zip(w,vector)) for w in all_digits}
    assert len(all_digits) == 8
    print("A175 lift digits:", positive)
    print("Torsion digits vanish. Both Tate frames agree. All eight triples occur.")


if __name__ == "__main__":
    compute()
