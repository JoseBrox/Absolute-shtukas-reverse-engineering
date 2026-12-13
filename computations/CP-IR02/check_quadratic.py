"""Exact finite checks for the quadratic restriction of the A244 pairing.

Use the marked E[8] reduction at 2857 from A218/CP-A41 and the case-3 W
array from CP-A41/scalar.py at ad742051d4e3005e7faf8f459f7cb9d446658b93.
The E[16] points below are explicit halves of those marked points. The
calculations use only the Python standard library. The arithmetic comparison,
tame and dyadic Artin evaluation, and actual value of d/2 are separate inputs
or steps outside this checker.

Run with python3 computations/CP-IR02/check_quadratic.py.
"""

from dataclasses import dataclass
from functools import cache
from itertools import product


PRIME = 2857
NONSQUARE = 5
IDENTITY = (1, 0, 0, 1)
GENERATORS = ((1, 0, 2, 1), (31, 0, 0, 1), (5, 0, 0, 1), (1, 0, 0, 5), (1, 2, 0, 1))
ORDERS = (16, 2, 8, 8, 16)
ZERO5 = (0,) * 5
ZERO6 = (0,) * 6

# A210/A43 W[3], ordered as radical basis (2, lambda^-1, mu, 3, 5, 7),
# then the marked matrix basis (-1, 5a, 5d, U, L). Listed values are beta.
RADICAL_BETA = ((8, 0, 0, 0, 24), (0, 16, 8, 16, 4), (4, 0, 8, 0, 0),
                (4, 0, 8, 0, 0), (8, 0, 0, 0, 8), (4, 0, 8, 0, 0))
MATRIX_BETA = ((4, 0, 0, 0, 1), ZERO5, (4, 8, 8, 0, 0), (4, 0, 8, 8, 0), (5, 0, 0, 0, 0))
OVERGROUP_STEPS = (2, 4, 4, 1, 1, 1)
KERNEL_STEPS = (2, 8, 8, 1, 1, 1)
LATTICE_STEPS = (2, 16, 16, 16, 4)


@dataclass(frozen=True, slots=True)
class Residue:
    """Element a+b*sqrt(5) of the good residue field F_(2857^2)."""

    a: int
    b: int = 0

    def __post_init__(self):
        object.__setattr__(self, 'a', self.a % PRIME)
        object.__setattr__(self, 'b', self.b % PRIME)

    def __neg__(self):
        return Residue(-self.a, -self.b)

    def __add__(self, other):
        other = as_residue(other)
        return Residue(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __sub__(self, other):
        return self + -as_residue(other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        other = as_residue(other)
        return Residue(self.a*other.a + NONSQUARE*self.b*other.b,
                       self.a*other.b + self.b*other.a)

    __rmul__ = __mul__

    def inverse(self):
        norm_inverse = pow((self.a*self.a - NONSQUARE*self.b*self.b) % PRIME, -1, PRIME)
        return Residue(self.a * norm_inverse, -self.b * norm_inverse)

    def __truediv__(self, other):
        return self * as_residue(other).inverse()

    def __rtruediv__(self, other):
        return self.inverse() * other

    def __pow__(self, power):
        if power < 0:
            return self.inverse()**(-power)
        result, base = Residue(1), self
        while power:
            if power & 1:
                result *= base
            base *= base
            power >>= 1
        return result


def as_residue(value):
    return value if isinstance(value, Residue) else Residue(value)


LAMBDA = Residue(96) / 215
MU = 1 - LAMBDA
ZETA = Residue(1133)
IOTA = Residue(896)
ROOT2 = ZETA + ZETA**(-1)
A8, B8 = (Residue(231), Residue(2726)), (Residue(262), Residue(2508))
A16 = (Residue(2721, 503), Residue(505, 762))
B16 = (Residue(2112, 735), Residue(533, 2118))


def elliptic_add(left, right):
    if left is None:
        return right
    if right is None:
        return left
    x, y = left
    u, v = right
    if x == u and y + v == Residue(0):
        return None
    if x == u:
        slope = (3*x*x - 2*(1 + LAMBDA)*x + LAMBDA) / (2*y)
    else:
        slope = (v - y) / (u - x)
    next_x = slope*slope + 1 + LAMBDA - x - u
    return next_x, slope*(x - next_x) - y


def doubled(point):
    return elliptic_add(point, point)


def point_basis():
    assert pow(NONSQUARE, (PRIME - 1) // 2, PRIME) == PRIME - 1
    assert ZETA**2 == IOTA and ZETA**4 == Residue(-1) and ROOT2**2 == Residue(2)
    for point in (A8, B8, A16, B16):
        x, y = point
        assert y*y == x*(x - 1)*(x - LAMBDA)
    assert (doubled(A16), doubled(B16)) == (A8, B8)
    assert doubled(doubled(A8)) == (Residue(0), Residue(0))
    assert doubled(doubled(B8)) == (Residue(1), Residue(0))

    multiples = []
    for point in (A16, B16):
        row = [None]
        for _ in range(15):
            row.append(elliptic_add(row[-1], point))
        assert elliptic_add(row[-1], point) is None
        multiples.append(row)
    points = {(a, b): elliptic_add(multiples[0][a], multiples[1][b])
              for a, b in product(range(16), repeat=2)}
    assert len(set(points.values())) == 256
    return points


def f0(point):
    x, y = point
    return (x*x - LAMBDA) / (2*y)


def f1(point):
    x, y = point
    return ((x - 1)**2 - MU) / (2*y)


def isogeny_value(x8, x16, u, a1, b1):
    root = (1 + u)**4
    assert x8*x8 == b1 and 2*x8 + a1 == root
    value = (x16 + a1 + b1/x16 - root) / (2*(1 + u)**2)
    assert value*value == 2*u*(1 + u*u)
    return value


def lambda_inverse_root(point16, root_unity):
    point8 = doubled(point16)
    r = doubled(point8)[0]
    assert r*r == LAMBDA
    u = -root_unity**2 * f0(point8)
    assert u*u == -r

    def first_isogeny(point):
        x = -point[0]
        return (x + r)**2 / x

    value = isogeny_value(first_isogeny(point8), first_isogeny(point16), u,
                          1 + r*r - 6*r, -4*r*(1 - r)**2)
    sqrt_two = root_unity + root_unity**(-1)
    root = root_unity**3 * sqrt_two * root_unity**2 * f1(point8) / value
    assert root**8 == 1 / LAMBDA
    return root


def mu_root(point16, root_unity):
    point8 = doubled(point16)
    s = doubled(point8)[0] - 1
    assert s*s == MU

    def first_isogeny(point):
        x = point[0] - 1
        return (x - s)**2 / x

    image = first_isogeny(point8)
    u = image / (2*(1 + s))
    assert u == f1(point8) and u*u == s
    value = isogeny_value(image, first_isogeny(point16), u, 1 + s*s + 6*s, 4*s*(1 + s)**2)
    root = value / ((root_unity + root_unity**(-1))*f0(point8))
    assert root**2 == u and root**8 == MU
    return root


def determinant(g):
    a, b, c, d = g
    return a*d - b*c


def matrix_product(g, h, modulus):
    a, b, c, d = g
    e, f, u, v = h
    return tuple(x % modulus for x in (a*e+b*u, a*f+b*v, c*e+d*u, c*f+d*v))


def group(modulus):
    return product(range(1, modulus, 2), range(0, modulus, 2),
                   range(0, modulus, 2), range(1, modulus, 4))


def chi_two(g):
    return int(determinant(g) % 8 in (3, 5))


def phase_bits(g):
    a, b, c, d = g
    return (chi_two(g), (c//2 + (a - 1)*(1 - (c//2) % 2)) % 4, b//2 % 4, 0, 0, 0)


def quadratic_phases():
    points = point_basis()
    r, s = doubled(A8)[0], doubled(B8)[0] - 1
    h_minus = IOTA * f1(A8)
    assert h_minus**2 == 1 - r and (s/h_minus)**2 == 1 + r
    reference_lambda = lambda_inverse_root(A16, ZETA)
    assert reference_lambda**4 == 1 / r  # fixes the chosen square root of lambda^-1
    reference_mu = mu_root(B16, ZETA)
    logs = {ZETA**i: i for i in range(8)}
    signs = {Residue(1): 0, Residue(-1): 1}
    phases = {}
    for g in group(16):
        a, b, c, d = g
        root_unity = ZETA**(determinant(g) % 8)
        first, second = points[a, c], points[b, d]
        first8, second8 = doubled(first), doubled(second)
        lambda_phase = logs[lambda_inverse_root(first, root_unity) / reference_lambda]
        mu_phase = logs[mu_root(second, root_unity) / reference_mu]
        assert (lambda_phase % 4, mu_phase % 4) == phase_bits(g)[1:3], g

        g_r, g_s = doubled(first8)[0], doubled(second8)[0] - 1
        chi_lambda, chi_mu = c//2 % 2, b//2 % 2
        assert (g_r, g_s) == ((-1)**chi_lambda*r, (-1)**chi_mu*s)
        g_h_minus = root_unity**2 * f1(first8)
        assert g_h_minus**2 == 1 - g_r
        selected = g_s/g_h_minus if chi_lambda else g_h_minus
        transfer_sign = signs[selected/h_minus]
        if not chi_lambda:
            assert transfer_sign == (chi_two(g) + (d - 1)//4) % 2
            sqrt_u_ratio = root_unity**2 * f0(first8) / (IOTA*f0(A8))
            assert signs[sqrt_u_ratio] == c//4 % 2
        phases[g] = (lambda_phase, mu_phase, transfer_sign)

    for g, phases_g in phases.items():
        for generator in GENERATORS:
            h = tuple(x % 16 for x in generator)
            phases_h = phases[h]
            phases_gh = phases[matrix_product(g, h, 16)]
            assert all((first + determinant(g)*second - target) % 8 == 0
                       for first, second, target in zip(phases_g[:2], phases_h[:2], phases_gh[:2]))
    assert len(phases) == 2048
    on_generators = tuple(phases[tuple(x % 16 for x in g)] for g in GENERATORS)
    assert tuple(mu for _, mu, _ in on_generators) == (0, 0, 4, 0, 1)
    assert tuple(sign for _, _, sign in on_generators) == (0, 0, 1, 0, 0)
    print(f"E[16]: {len(phases)} matrices, (lambda^-1, mu, transfer sign) on generators {on_generators}")
    return phases


def symmetric_columns(g):
    a, b, c, d = g
    for degree in range(5):
        coeff = [1]
        for top, bottom in [(a, c)]*(4 - degree) + [(b, d)]*degree:
            coeff = [top*x + bottom*y for x, y in zip(coeff + [0], [0] + coeff)]
        yield coeff


@cache
def primal_rows(g):
    chi = determinant(g)
    return tuple(tuple(chi*x for x in row) for row in zip(*symmetric_columns(g)))


def dual_rows(g, modulus):
    a, b, c, d = g
    inverse_det = pow(determinant(g), -1, modulus)
    inverse = tuple(x * inverse_det % modulus for x in (d, -b, -c, a))
    return tuple(symmetric_columns(inverse))


def dot(left, right):
    return sum(a*b for a, b in zip(left, right))


def transfer_reference(phases):
    transferred, r8 = {}, {}
    for g, (_, mu, sign) in phases.items():
        defect = tuple((x - int(i == 3)) % 8 for i, x in enumerate(primal_rows(g)[3]))
        assert defect == (0, 4*(g[2]//2 % 2), 4*(g[2]//2 % 2), 0, 0), g
        transferred[g] = (0, 4*sign, 4*sign, mu, 0)
        # Rearrange the asserted formula for y8*: chi30 + chi15 = chi2.
        char2 = chi_two(g)
        r8[g] = (0, 4*(sign ^ char2), 4*sign, (mu + 4*char2) % 8, 4*(g[1]//2 % 2))
    for cochain in (transferred, r8):
        for g, value in cochain.items():
            action = dual_rows(g, 8)
            for h in GENERATORS:
                gh = matrix_product(g, h, 16)
                value_h = cochain[tuple(a % 16 for a in h)]
                assert cochain[gh] == tuple((x + dot(row, value_h)) % 8
                                            for x, row in zip(value, action)), (g, h)
    expected = ((0, 0, 0, 0, 0), (0, 0, 0, 0, 0), (0, 0, 4, 0, 0),
                (0, 4, 0, 4, 0), (0, 0, 0, 1, 4))
    assert tuple(r8[tuple(x % 16 for x in g)] for g in GENERATORS) == expected
    print(f"A244 transfer and reconstructed R8: {len(r8) * len(GENERATORS)} generator edges each")


def multiply_witness(left, right):
    g, k, beta = left
    h, phases, values = right
    chi = determinant(g)
    return (matrix_product(g, h, 32), tuple((x + chi*y) % 32 for x, y in zip(k, phases)),
            tuple((x + dot(row, values)) % 32 for x, row in zip(beta, primal_rows(g))))


def witness_normal_forms():
    normal = {IDENTITY: (IDENTITY, ZERO6, ZERO5)}
    for g, beta, order in zip(GENERATORS, MATRIX_BETA, ORDERS):
        power = (IDENTITY, ZERO6, ZERO5)
        translated = {}
        for _ in range(order):
            for left in normal.values():
                value = multiply_witness(left, power)
                assert value[0] not in translated
                translated[value[0]] = value
            power = multiply_witness(power, (g, phase_bits(g), beta))
        normal = translated
    assert set(normal) == set(group(32))
    return normal


def beta_value(g, phases, normal):
    _, base_phases, base_beta = normal[g]
    differences = [(x - y) % 32 for x, y in zip(phases, base_phases)]
    assert all(value % step == 0 for value, step in zip(differences, OVERGROUP_STEPS)), (g, phases)
    multipliers = [value // step for value, step in zip(differences, OVERGROUP_STEPS)]
    return tuple((x + dot(multipliers, col)) % 32 for x, col in zip(base_beta, zip(*RADICAL_BETA)))


def check_witness(phases):
    normal = witness_normal_forms()
    lower = GENERATORS[0]
    inverse_lower = (1, 0, 30, 1)
    subgroup_generators = [matrix_product(lower, lower, 32), *GENERATORS[1:]]
    subgroup_generators += [matrix_product(matrix_product(lower, g, 32), inverse_lower, 32)
                            for g in GENERATORS[1:]]
    reached = {IDENTITY}
    pending = [IDENTITY]
    for g in pending:
        for h in subgroup_generators:
            gh = matrix_product(g, h, 32)
            if gh not in reached:
                reached.add(gh)
                pending.append(gh)
    assert reached == {g for g in normal if g[2] % 4 == 0}

    witnesses = [(g, list(normal[g][1])) for g in subgroup_generators]
    for g, values in witnesses:
        values[1:3] = phases[tuple(x % 16 for x in g)][:2]
    for i, step in enumerate(KERNEL_STEPS):
        values = list(ZERO6)
        values[i] = step
        witnesses.append((IDENTITY, values))
    for g, k in witnesses:
        x = tuple(2*v % 32 for v in beta_value(g, k, normal))
        assert all(value % step == 0 for value, step in zip(x, LATTICE_STEPS)), (g, k, x)
        k2, k_lambda, _, k3, k5, k7 = k
        assert k_lambda % 2 == 0
        nu = (k_lambda//2 + 6*k2 + 4*k5 + (determinant(g) - 1)//2) % 8
        assert (x[4]//4, x[2]//16, x[3]//16) == (nu, (k2 + k3 + k7) % 2, (g[3] - 1)//4 % 2), (g, k, x)

    for g in reached:
        # The three coordinate maps on the stable lattice are two binary
        # characters and a Kummer coordinate with cyclotomic action.
        action = primal_rows(g)
        for j, scale in enumerate(LATTICE_STEPS):
            values = tuple(row[j]*scale % 32 for row in action)
            assert all(value % step == 0 for value, step in zip(values, LATTICE_STEPS)), g
            assert (values[2]//16, values[3]//16, values[4]//4) == (
                int(j == 2), int(j == 3), determinant(g) % 8 if j == 4 else 0), g
    print(f"Strict witness: {len(witnesses)} subgroup/translation generators, {len(reached)} lattice actions")


def cup_coefficients(phases):
    count = 0
    mismatches = 0
    for g, (_, mu, _) in phases.items():
        a, b, c, d = g
        if c % 4:
            continue
        numerator = [x - int(i == 3) for i, x in enumerate(primal_rows(g)[3])]
        assert all(x % 8 == 0 for x in numerator)
        t_prime = [x // 8 for x in numerator]
        chi_z = (chi_two(g) + (d - 1)//4) % 2
        chi_u = c//4 % 2
        b_prime = (determinant(g) * b * d**3 // 2) % 8
        assert (b_prime * determinant(g) - mu - 4*chi_z) % 8 == 0, g
        actual = []
        for entry, scale in zip(t_prime, LATTICE_STEPS):
            assert (entry * scale) % 4 == 0
            actual.append((entry * scale // 4) % 8)
        assert tuple(actual) == (0, 0, 4*chi_u, 4*chi_z, b_prime), g
        mismatches += actual[3] != 4*chi_two(g)
        count += 1

    assert count == 1024 and mismatches == 512
    g = (1, 0, 0, 5)
    assert (primal_rows(g)[3][3] - 1) // 8 == 78 and chi_two(g) == 1
    print(f"Cup coefficients: {count} matrices, corrected chi_z row; "
          f"unadjusted chi_2 row disagrees on {mismatches}")


if __name__ == '__main__':
    actual_phases = quadratic_phases()
    transfer_reference(actual_phases)
    check_witness(actual_phases)
    cup_coefficients(actual_phases)
