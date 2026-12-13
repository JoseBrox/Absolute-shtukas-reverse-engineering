"""Finite Artin readout for IR3, using the IR1 and IR2 certificates."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from pathlib import Path
import sys

from tame import LAMBDA, MU, ONE, TameField, multiply, power, tame_log, valuation_unit, residue


COMPUTATIONS = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(COMPUTATIONS/'CP-IR01'), str(COMPUTATIONS/'CP-IR02')]
from check_a45 import diagonalize, hilbert_two  # noqa: E402
import check_primitive as cert  # noqa: E402
import check_quadratic as ell  # noqa: E402

MATRIX_MODULUS = 256
SWAP = (0, 1, 1, 0)
FRAMES = {2: SWAP, 3: SWAP, 5: (0, 1, 1, -1), 7: ell.IDENTITY,
          17: ell.IDENTITY, 43: (0, 1, 1, -1)}
RATIONAL_PARAMETERS = (2, LAMBDA, MU, 3, 5, 7)
PARAMETER_SIGNS = (1, -1, 1, 1, 1, 1)
DYADIC_GENERATORS = ((-1, 0, 0), (5, 1, 0), (1, 2, 0), (1, 0, 1))
E = cert.E


def inverse(g, modulus):
    a, b, c, d = g
    unit = pow(ell.determinant(g), -1, modulus)
    return tuple(unit*x % modulus for x in (d, -b, -c, a))


def matrix_product(g, h):
    return ell.matrix_product(g, h, MATRIX_MODULUS)


def conjugate(g, frame):
    return matrix_product(inverse(frame, MATRIX_MODULUS), matrix_product(g, frame))


@cache
def matrix_power(g, exponent):
    if exponent < 0:
        return matrix_power(inverse(g, MATRIX_MODULUS), -exponent)
    if exponent == 0:
        return ell.IDENTITY
    half = matrix_power(g, exponent//2)
    square = matrix_product(half, half)
    return matrix_product(square, g) if exponent % 2 else square


def marked_generators(p, scale):
    frame = matrix_product(FRAMES[p], (1, 0, 0, scale))
    if p == 2:
        # 85 is the exponent of the marked half-nome at this precision.
        raw = ((chi, 2*(c2 + 85*c5), 0, 1) for chi, c2, c5 in DYADIC_GENERATORS)
    else:
        raw = ((p, 0, 0, 1), ell.GENERATORS[-1])
    normalized = []
    for matrix in raw:
        g = conjugate(matrix, frame)
        if g[3] % 4 == 3:
            g = tuple(-x % MATRIX_MODULUS for x in g)
        assert g[3] % 4 == 1
        normalized.append(g)
    return tuple(normalized)


def dyadic_kummer(value, generator):
    chi, c2, c5 = generator
    valuation, unit = valuation_unit(value, 2)
    unit = residue(unit, 128)
    sign = int(unit % 4 == 3)
    log = next(j for j in range(32) if pow(5, j, 128) == (-1)**sign*unit % 128)
    return (sign*((chi - 1)//2) + valuation*c2 + log*c5) % 32


def base_phases(p):
    if p == 2:
        phases = (tuple(dyadic_kummer(value, g) for value in RATIONAL_PARAMETERS)
                  for g in DYADIC_GENERATORS)
    else:
        phases = zip(*(tame_log(value, p) for value in RATIONAL_PARAMETERS))
    # Invert the chosen root of lambda, keeping the signed tame logarithm.
    return tuple(tuple(sign*x for sign, x in zip(PARAMETER_SIGNS, row)) for row in phases)


def apply_offsets(gs, base, orientation, offsets, actual_phases):
    result = []
    for g, row in zip(gs, base):
        chi = ell.determinant(g)
        adjusted = tuple((orientation*x + (chi - 1)*offset) % 32 for x, offset in zip(row, offsets))
        if any((x - y) % step for x, y, step in zip(adjusted, ell.phase_bits(g), ell.OVERGROUP_STEPS)):
            return None
        marked = actual_phases[tuple(x % 16 for x in g)]
        if tuple(x % 8 for x in adjusted[1:3]) != marked[:2]:
            return None
        result.append(adjusted)
    return result


@cache
def difference_rows(g):
    return tuple(tuple(x - int(i == j) for j, x in enumerate(row))
                 for i, row in enumerate(ell.primal_rows(g)))


def divided_row(g, index, divisor):
    row = difference_rows(g)[index]
    assert all(x % divisor == 0 for x in row)
    return tuple(x//divisor % 32 for x in row)


@cache
def diagonal_data(matrix):
    return diagonalize([list(row) for row in matrix], 32)


def solve_mod32(matrix, target):
    left, divisors, right = diagonal_data(matrix)
    transformed = [ell.dot(row, target) % 32 for row in left]
    assert all(value % div == 0 for value, div in zip(transformed, divisors)), (matrix, target)
    solution = [0] * len(right)
    for i in range(min(len(right), len(transformed))):
        solution[i] = transformed[i]//divisors[i]
    witness = tuple(ell.dot(row, solution) % 32 for row in right)
    assert all((ell.dot(row, witness) - value) % 32 == 0 for row, value in zip(matrix, target))
    return witness


def local_witness(gs, phases, normal):
    beta = tuple(ell.beta_value(tuple(x % 32 for x in g), k, normal) for g, k in zip(gs, phases))
    matrix = tuple(tuple(x % 32 for x in row) for g in gs for row in difference_rows(g))
    primitive = solve_mod32(matrix, tuple(2*x % 32 for cochain in beta for x in cochain))
    return beta, matrix, primitive


def independence(matrix, weight):
    # A row-span certificate ensures all local primitive choices give the same total.
    solve_mod32(tuple(zip(*matrix)), tuple(x % 32 for x in weight))


def binary_term(gs, beta, primitive, coordinate, word):
    rows = tuple(divided_row(g, coordinate, 2) for g in gs)
    differences = [(value[coordinate] - ell.dot(row, primitive)) % 32
                   for value, row in zip(beta, rows)]
    assert all(x % 16 == 0 for x in differences)
    weight = tuple(-ell.dot(word, column) for column in zip(*rows))
    return ell.dot(word, differences) % 32, weight


def tame_word(value, p):
    log, valuation = tame_log(value, p)
    return valuation, valuation*((p - 1)//2) - log


def small_places(p, phases, normal):
    counts = Counter()
    if p == 2:
        mu_valuation, mu_unit = valuation_unit(MU, 2)
        assert mu_valuation == 0 and residue(mu_unit, 8) == 1
        # 30 has local squareclass -2, with Hilbert readout on (-1, 2, 5).
        word = (hilbert_two(-2, -1), hilbert_two(-2, 2), 0, hilbert_two(-2, 5))
        assert word == (1, 0, 0, 1)
    else:
        mu_valuation, mu_unit = valuation_unit(MU, 3)
        assert mu_valuation == 0 and residue(mu_unit, 3) == 1
        word = tame_word(30, p)
    base = base_phases(p)
    for scale, orientation in product((1, 3), range(1, 32, 2)):
        gs = marked_generators(p, scale)
        for offset_mu, offset_lambda, offset_two in product(range(8), range(16), range(2)):
            offsets = (offset_two, offset_lambda, offset_mu, 0, 0, 0)
            local = apply_offsets(gs, base, orientation, offsets, phases)
            if local is None:
                continue
            beta, matrix, primitive = local_witness(gs, local, normal)
            value, weight = binary_term(gs, beta, primitive, 3, word)
            independence(matrix, weight)
            counts[(scale*orientation % 16, value)] += 1
    assert counts == {(7, 16): 64, (15, 16): 64}, (p, counts)
    return counts


def vector_join(vector, roots):
    return multiply(*(power(root, exponent) for root, exponent in zip(roots, vector)))


def steinberg_arguments(argument):
    if argument == 'u':
        return E[7], cert.add(cert.rational_vector(MU), cert.scale(-1, E[8]))
    if argument == 'r':
        return cert.add(E[0], E[7]), E[8]
    return cert.rational_vector(argument), cert.rational_vector(1 - argument)


@cache
def unaligned_primitive(field, r, orientation):
    z, argument = field.argument(r)
    v, k = field.artin(argument)
    base = [field.rational(a) for a in cert.BASIS[:7]] + [field.negate(r), z]
    roots = [power(a, Q(1, 8)) for a in base]
    roots[0] = field.zeta(16, orientation)
    phases = [field.kappa(root, 8, v, k, orientation) for root in roots]
    chi = pow(field.p, v, 32)
    assert phases[0] == (chi - 1)//2 % 8
    value = sum(4*coefficient*phases[i]*phases[j] for i, j, coefficient in cert.X_TERMS)
    for i, coefficient in cert.M_TERMS:
        phase = field.kappa(power(roots[i], Q(1, 2)), 16, v, k, orientation)
        value += coefficient*2*pow(chi, -1, 32)*phase
    for argument, coefficients in cert.STEINBERG_TERMS:
        a, b = steinberg_arguments(argument)
        variants = ((a, b), (cert.scale(-1, a), cert.add(E[0], b, cert.scale(-1, a))),
                    (cert.scale(-1, b), cert.add(E[0], a, cert.scale(-1, b))))
        for coefficient, (first, second) in zip(coefficients, variants):
            if coefficient:
                value += 4*coefficient*field.steinberg(vector_join(first, roots),
                                                       vector_join(second, roots), v, k, orientation)
    return v, k, value % 32, phases, roots


def split_transfer(g, primitive, normal):
    tau = ell.GENERATORS[0]
    tau_phases = (0, 1, 0, 0, 0, 0)
    shift = ell.beta_value(tau, tau_phases, normal)
    inverse_action = ell.primal_rows(inverse(tau, MATRIX_MODULUS))
    shifted = tuple(x + 2*y for x, y in zip(primitive, shift))
    transferred = tuple(ell.dot(row, shifted) % 32 for row in inverse_action)
    return conjugate(g, tau), transferred, inverse_action


def aligned_term(field, gs, offsets, primitive, orientation, swap, z_sign, normal):
    r, s, lambda_inverse = field.marked_leads(orientation)
    if swap:
        r = field.negate(r)
    v, k, f, phases, roots = unaligned_primitive(field, r, orientation)
    g = matrix_product(matrix_power(gs[0], v), matrix_power(gs[1], k))
    assert g[2] % 4 == 0
    inverse_action = None
    if swap:
        g, primitive, inverse_action = split_transfer(g, primitive, normal)
    chi = ell.determinant(g) % 32
    assert chi == pow(field.p, v, 32)

    def actual(value, degree, offset):
        return multiply(power(field.rational(value), Q(1, degree)),
                        power(field.zeta(degree, orientation), offset))

    o2, ol, om, o3, o5, o7 = offsets
    ar = field.zeta(16, orientation)
    u_root = multiply(power(ar, -1), actual(LAMBDA, 16, -ol - swap))
    mu_root = actual(MU, 8, om)
    assert field.equal(power(mu_root, 4), s)
    assert field.equal(power(u_root, 8), field.negate(r))
    assert field.equal(power(u_root, -2), multiply(power(ar, 2), lambda_inverse,
                                                   field.zeta(8, orientation) if swap else ONE))
    if field.p in (5, 43):
        z_fourth = multiply(field.zeta(4, orientation), power(lambda_inverse, -2))
        z_sign = field.offset(z_fourth, power(roots[8], 4), 2, orientation)
    d2 = field.offset(actual(2, 8, o2), roots[1], 8, orientation)
    d3 = field.offset(actual(3, 8, o3), roots[2], 8, orientation)
    d5 = field.offset(actual(5, 8, o5), roots[3], 8, orientation)
    d7 = field.offset(actual(7, 8, o7), roots[4], 8, orientation)
    du = field.offset(u_root, roots[7], 8, orientation)
    mu_vector = cert.rational_vector(MU)
    dm = field.offset(mu_root, vector_join(mu_vector, roots), 8, orientation)
    d_left, d_right = (dm + 4*z_sign) % 8, (6*d2 + 4*d5 - du) % 8
    left = ell.dot(cert.add(mu_vector, cert.scale(4, E[8])), phases) % 8
    right = (6*phases[1] + 4*phases[3] - phases[7]) % 8
    aligned_left = (left + (chi - 1)*d_left) % 8
    assert aligned_left == g[1]//2*pow(g[0], -1, 8)*chi % 8

    shift = 4*(-d_left*right + chi*aligned_left*d_right)
    shift += 16*(-du*(phases[1] + phases[2] + phases[4]) + phases[7]*(d2 + d3 + d7)
                 - z_sign*(phases[1] + phases[8]) + phases[8]*(d2 + z_sign))
    # M(8) has odd coefficient and its chosen 2-root contributes this extra term.
    shift -= 16*phases[8]*d2
    weight = divided_row(g, 3, 8)
    value = (f + shift - ell.dot(weight, primitive)) % 32
    if inverse_action is not None:
        weight = tuple(ell.dot(weight, column) % 32 for column in zip(*inverse_action))
    return value, tuple(-x for x in weight)


def large_places(p, phases, normal):
    field = TameField(p)
    base = base_phases(p)
    counts = Counter()
    for scale, orientation in product((1, 3), range(1, 32, 2)):
        gs = marked_generators(p, scale)
        _, s, lambda_root = field.marked_leads(orientation)
        ol0 = -field.exact_offset(power(lambda_root, -1), LAMBDA, 8, orientation) % 8
        om0 = field.exact_offset(s, MU, 2, orientation)
        o2 = field.exact_offset(field.sqrt_two(orientation), 2, 2, orientation)
        for om, ol, z_sign in product(range(om0, 8, 2), (ol0, ol0 + 8), range(2)):
            offsets = (o2, ol, om, 0, 0, 0)
            local = apply_offsets(gs, base, orientation, offsets, phases)
            if local is None or (p == 5 and (ol % 2 or om % 2 != 1)):
                continue
            if p in (5, 43):
                mu_fourth = multiply(power(field.rational(MU), Q(1, 4)),
                                     power(field.zeta(4, orientation), om))
                f1_b = multiply(power(lambda_root, -2), power(field.zeta(8, 1), -1))
                if scale == 1:
                    f1_b = field.negate(f1_b)
                if not field.equal(mu_fourth, f1_b):
                    continue
            beta, matrix, primitive = local_witness(gs, local, normal)
            terms = [aligned_term(field, gs, offsets, primitive, orientation, swap, z_sign, normal)
                     for swap in range(1 + int(p in (7, 17)))]
            terms += [binary_term(gs, beta, primitive, i, tame_word(value, p))
                      for i, value in ((3, 30), (4, MU))]
            values, weights = zip(*terms)
            independence(matrix, tuple(map(sum, zip(*weights))))
            label = scale*orientation % 16 if p in (5, 43) else None
            counts[label, sum(values) % 32] += 1
    assert counts == {5: {(7, 26): 32, (15, 10): 32}, 7: {(None, 28): 64},
                      17: {(None, 16): 128}, 43: {(7, 26): 32, (15, 10): 32}}[p], (p, counts)
    return counts


def check_offset_rows():
    changes = [tuple(2*(actual//original)*x for x in vector)
               for actual, original, vector in zip(ell.KERNEL_STEPS, ell.OVERGROUP_STEPS, ell.RADICAL_BETA)]
    count = 0
    for g in ell.group(32):
        if g[2] % 4:
            continue
        b, c = g[1]//2 % 2, g[2]//4 % 2
        assert tuple(ell.dot(divided_row(g, 3, 8), shift) % 32 for shift in changes) == (
            16*b, 16*b, 0, 16*c, 16*b, 16*c), g
        count += 1
    assert count == 16384
    print(f'Dropped offsets: 6 generators on {count} matrices')


def main():
    cert.check_tensor()
    a = Q(5, 12)
    x, y = Q(1), Q(1)
    for _ in range(20):
        x, y = x - a*LAMBDA*y, y - a*x
    divisor = (1 - a*a*LAMBDA)**10 * 5**20
    assert valuation_unit(x/divisor - 1, 2)[0] == 9 and valuation_unit(y/divisor, 2)[0] == 4
    assert valuation_unit(LAMBDA, 3)[0] == 1 and valuation_unit(a, 3)[0] == -1
    phases = ell.quadratic_phases()
    normal = ell.witness_normal_forms()
    check_offset_rows()
    results = {}
    for p in (2, 3, 5, 7, 17, 43):
        counts = small_places(p, phases, normal) if p in (2, 3) else large_places(p, phases, normal)
        results[p] = {label: value for label, value in counts}
        print(f'p={p}: {dict(sorted(counts.items()))}')
    assert 0 < LAMBDA < 1 and 0 < MU < 1 and 0 < Q(5, 12) < 1
    print('Real contribution: 0')
    # The Weil-pairing convention makes scale*orientation the same at 5 and 43.
    fixed = 16 + 16 + results[7][None] + results[17][None]
    naive = {(fixed + left + right) % 32 for left, right in product(results[5].values(), results[43].values())}
    matched = {key: (fixed + results[5][key] + results[43][key]) % 32 for key in (7, 15)}
    assert naive == {0, 16} and matched == {7: 0, 15: 0}
    print(f'Independent orientation sums: {sorted(naive)}')
    print(f'Weil-paired sums modulo 32: {matched}; d/2 mod 2 = 0')


if __name__ == '__main__':
    main()
