"""Dyadic scalar projection and marked-pairing checks for IR17.

Run python3 -B computations/CP-IR17/check_dyadic.py from the repository root.
All polynomial products are exact over Q in zeta^4 = -1, xi^8 = 96/215.
The approximate roots are verified certificates. See the accompanying proof
for Hensel lifting, transport of the root signs, and the moment comparison.
"""

from fractions import Fraction as Q
from functools import cache
from math import prod
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'CP-IR03'))
from check_artin import ell, hilbert_two, marked_generators  # noqa: E402

LAMBDA = Q(96, 215)
MU = 1 - LAMBDA


@cache
def monomial(a, b):
    """Return the reduced index and scalar for zeta^a xi^b."""
    u, i = divmod(a, 4)
    v, j = divmod(b, 8)
    return (i, j), (-1)**u * LAMBDA**v


class Field(dict):
    """Sparse rational coefficients in the 32-element power basis."""

    def __add__(self, other):
        data = Field(self)
        for k, v in field(other).items():
            data[k] = data.get(k, 0) + v
        return data

    __radd__ = __add__

    def __neg__(self):
        return Field((k, -v) for k, v in self.items())

    def __sub__(self, other):
        return self + (-field(other))

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        data = Field()
        for (a, b), v in self.items():
            for (s, t), w in field(other).items():
                k, unit = monomial(a + s, b + t)
                data[k] = data.get(k, 0) + v * w * unit
        return data

    __rmul__ = __mul__

    def __pow__(self, n):
        assert n >= 0
        if n == 0:
            return field(1)
        half = self**(n // 2)
        square = half * half
        return square * self if n % 2 else square

    def act(self, c, l):
        result = Field()
        for (a, b), v in self.items():
            k, unit = monomial(c * a + l * b, b)
            result[k] = result.get(k, 0) + unit * v
        return result


def field(x):
    return x if isinstance(x, Field) else Field({(0, 0): Q(x)})


def vanishes(x):
    return all(v.numerator % (2**16 * (v.denominator & -v.denominator)) == 0
               for v in field(x).values())


def sign_bit(left, right):
    choices = [e for e in (0, 1) if vanishes(left - (-1)**e * right)]
    assert len(choices) == 1
    return choices[0]


ZETA = Field({(1, 0): Q(1)})
XI = Field({(0, 1): Q(1)})
# Approximate roots, coefficients given after multiplication by 16.
M = Q(9473411920, 16)
R = Field({(2, 0): Q(45225832464, 16), (2, 4): Q(44950804276, 16)})
U_COEFFICIENTS = (
    (46455742800, 1116620736, 12677581232, 60501406208),
    (10487267184, 49714720144, 6640259808, 12986292640),
    (6285138952, 40199424184, 5122072888, 60615806856),
    (15689536960, 30571404760, 5345776800, 56622264008),
    (6338162384, 13408696562, 67754036536, 24696761926),
    (18913422344, 40348334746, 59636888602, 32566033576),
    (61104506639, 32195036509, 5589804469, 44847932265),
    (57008051963, 67829321796, 24459962709, 58456106720),
)
U = Field(((a, b), Q(v, 16)) for b, row in enumerate(U_COEFFICIENTS)
          for a, v in enumerate(row))


def check_roots():
    x, r, i = XI**2, XI**4, ZETA**2
    d = prod(1 + ZETA**j * XI for j in range(4))
    assert vanishes(M**8 - MU) and M % 128 == 53
    assert vanishes(R**4 - (1 - r)) and ((R**2)[0, 0] - 5).numerator % 128 == 0
    assert vanishes(U**4 * R**2 - d**2 * M**4 * (1 + x) * (1 + i*x))


@cache
def local_bits(c, alpha):
    l = -alpha % 8
    moved_r = R.act(c, l)
    j = sign_bit(R * moved_r, M**2) if l % 2 else sign_bit(moved_r, R)
    left, right = U.act(c, l) * M**(c*l), U**c
    for k in range(8):
        exponent = c * (k - l) // 8
        factor = 1 - ZETA**k * XI
        left *= factor**max(0, exponent)
        right *= factor**max(0, -exponent)
    return sign_bit(left, right), j


def word(value):
    return (hilbert_two(value, -1), hilbert_two(value, 2), 0, hilbert_two(value, 5))


def read(bits, value):
    return ell.dot(bits, word(value)) % 2


def check_marked():
    phases = ell.quadratic_phases()
    assert word(-5) == (1, 1, 0, 0) and word(10) == (0, 1, 0, 1)
    for scale, expected in ((1, (2, 1, 2, 5)), (3, (2, 3, 6, 7))):
        matrices = marked_generators(2, scale)
        rows = [phases[tuple(x % 16 for x in g)] for g in matrices]
        assert rows == [(a, 0, 0) for a in expected]
        s, j = zip(*(local_bits(ell.determinant(g) % 8, alpha)
                     for g, (alpha, _, _) in zip(matrices, rows)))
        f = (0, 0, 0, 1)  # chi_M = chi_5
        assert s == (1, 0, 0, 1) and j == (1, 0, 0, 0)
        for flip_m in (0, 1):
            for flip_h in (0, 1):
                total, j_shifted = [], []
                for t in range(4):
                    minus_one, a = int(t == 0), expected[t] % 2
                    j_bit = j[t] ^ (flip_h * (minus_one ^ a))
                    j_shifted.append(j_bit)
                    total.append(f[t] ^ (flip_m * minus_one) ^ s[t] ^ (flip_m * a) ^ j_bit)
                assert read(total, -5) == read(j_shifted, 10) == 0
                assert read(j_shifted, -5) == 1
        print(f'scale {scale}, alpha {expected}, S8/4 {s}, J/2 {j}, F/4 {f}')


def check_norms():
    assert (1002 - 10) % 32 == 0
    assert 2**2 + 10 == 14 and (-7) % 8 == 1
    # In Q_2(u), u^2=-10, (1-u)(1-u^3) and (1+u)^2-(2+u)
    # differ by 112+8u, divisible by u^5.
    assert (101 - (-11)) % 8 == 0 and (9 - 1) % 4 == 0
    assert all(hilbert_two(x, -5) == 0 for x in (-714, 30, -10, -2))
    c, t = 113, 33
    assert (5*c*c - 357) % 512 == (t*t - 2625) % 512 == 0
    assert (6**2 + 714) * 14 == 4*2625
    d = 2*(12 - 10*c + 2*t) % 1024
    assert d == 968 and hilbert_two(d, -5) == 1
    assert hilbert_two(-2, 10) == 1
    print('h30+n on -5 = 1, eta correction = 1, J/2 on 10 = 0')



def check_moments():
    # V0,V4 are multiples of 8. V1,V2 are even, V3 is unrestricted.
    # Test the contraction coefficient identity on generators of this module.
    from itertools import product
    from math import comb
    basis = tuple(tuple(power * int(j == r) for j in range(5))
                  for r, power in enumerate((8, 2, 2, 1, 8)))

    def pure(a, b):
        return tuple(comb(4, j) * a**(4-j) * b**j % 16 for j in range(5))

    count = 0
    for a, b in product(range(16), repeat=2):
        v = pure(a, b)
        for w in basis:
            actual = ell.dot(w, v) % 16
            if not (a*b % 2):
                assert actual == ((a%2)*w[0] + (b%2)*w[4] + 4*a*b**3*w[3]) % 16
            else:
                expected = ell.dot(w, pure(1, 1)) + 8*((a*b-1)//2)*w[3]
                assert actual == expected % 16
            count += 1
    # Translate the eta reference monomials by the actual Tate action.
    # s is the odd marked scale on the bottom line. chi is odd.
    for t, u, s, chi in product(range(16), range(8), range(1, 4, 2), range(1, 16, 2)):
        vector = (t, 4*t*t, 8*t**3, 8*t**4, 0)
        image = tuple(sum(vector[j] * comb(4-j, k-j) * (2*u)**(k-j) * chi**(j+1)
                          for j in range(k+1)) * pow(s, -k, 16) % 16
                      for k in range(5))
        for w in basis:
            assert (ell.dot(w, image) - t*(w[0] + 4*w[1] + 8*w[3])) % 16 == 0
            count += 1
    print(f'Moment coefficient checks {count}')


if __name__ == '__main__':
    check_roots()
    check_marked()
    check_norms()
    check_moments()
