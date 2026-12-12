"""A244 mod-eight reference against the independent strict 119 class."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'CP-IR03'))
import check_artin as art
from check_artin import (MU, TameField, diagonalize, ell, matrix_power,
                         matrix_product, multiply, power, tame_log, tame_word)
from strict_tensor import BASIS, X_TERMS, STEINBERG_TERMS, unit_vector as vector, verify

PREC = 1024
art.MATRIX_MODULUS = PREC
TAU = ell.GENERATORS[0]
INVERSE_ACTION = ell.primal_rows(art.inverse(TAU, PREC))
DOT = ell.dot


def row(g, i, d):
    r = art.difference_rows(g)[i]
    assert all(x % d == 0 for x in r)
    return tuple(x // d % 128 for x in r)


@cache
def diagonal_data(matrix):
    return diagonalize([list(r) for r in matrix], 128)


def solve(matrix, target):
    left, divisors, right = diagonal_data(matrix)
    transformed = [DOT(r, target) % 128 for r in left]
    assert all(x % d == 0 for x, d in zip(transformed, divisors))
    solution = [0] * len(right)
    for i in range(min(len(right), len(transformed))):
        solution[i] = transformed[i] // divisors[i]
    witness = tuple(DOT(r, solution) % 128 for r in right)
    assert all((DOT(r, witness) - x) % 128 == 0 for r, x in zip(matrix, target))
    return witness


def combined_root(a, roots):
    return art.vector_join(vector(a), roots)


@cache
def scalar(field, v, k, ori):
    """F initially with the monomial roots. Keep 8- and 16-th roots as in IR2c."""
    roots = [power(field.rational(a), Q(1, 8)) for a in BASIS]
    roots[0] = field.zeta(16, ori)
    phases = [field.kappa(root, 8, v, k, ori) for root in roots]
    f = sum(32*c*phases[i]*phases[j] for i, j, c in X_TERMS)
    for a, c in STEINBERG_TERMS:
        f += 32*c*field.steinberg(combined_root(a, roots), combined_root(1-a, roots), v, k, ori)
    # Choose the fourth roots of mu and 540 using M8^2 and the local
    # standard root of 540. The latter change is a coboundary on X.
    phase_right = DOT(vector(540), phases) % 4
    local_right = power(field.rational(540), Q(1, 8))
    offset_right = field.offset(local_right, combined_root(540, roots), 8, ori)
    return f, phase_right, offset_right, combined_root(MU, roots)


def place(field, gs, scale, ori, shift_540=0):
    p = field.p
    matrix = tuple(tuple(x % 128 for x in r) for g in gs for r in art.difference_rows(g))
    target, beta4 = [], []
    for pos, g in enumerate(gs):
        chi = ell.determinant(g)
        a, b, d = [ori*tame_log(w, p)[pos] for w in (-119, 64715, 540)]
        d += (chi-1)*shift_540
        target.extend((16*(a+2*b), 0, 64*(g[2]//2 % 2), 0, 32*d))
        beta4.append(16*d)
    primitive = solve(matrix, tuple(x % 128 for x in target))
    totals = []
    r, s, lambda_root = field.marked_leads(ori)
    # The required fourth-root offset is obtained on the local group.
    candidates = [i for i in range(4)
                  if all((ori*tame_log(MU, p)[j]+(ell.determinant(g)-1)*i
                          - ell.determinant(g)*row(g, 3, 8)[4]) % 4 == 0
                         for j, g in enumerate(gs) if g[2] % 4 == 0)]
    mu4 = multiply(power(lambda_root, -2), power(field.zeta(8, 1), -1))
    if scale == 1:
        mu4 = field.negate(mu4)
    if p in (5, 43):
        offsets = [field.exact_offset(mu4, MU, 4, ori)]
    else:
        offsets = [i for i in range(4) if i % 2 == field.exact_offset(s, MU, 2, ori)]
    for om in offsets:
        # Necessary tests on the fourth-root phase from IR2 and IR3.
        if om not in candidates:
            continue
        mu_root = multiply(power(field.rational(MU), Q(1, 8)), power(field.zeta(8, ori), om))
        contribution = []
        weight = [0]*5
        for swap in range(1+int(p in (7, 17))):
            _, arg = field.argument(field.negate(r) if swap else r)
            v, k = field.artin(arg)
            g = matrix_product(matrix_power(gs[0], v), matrix_power(gs[1], k))
            assert g[2] % 4 == 0
            chi = ell.determinant(g) % 8
            f, right, d_right, left_root = scalar(field, v, k, ori)
            d_left = field.offset(mu_root, left_root, 8, ori)
            aligned_left = field.kappa(mu_root, 8, v, k, ori) % 4
            if (chi*aligned_left - row(g, 3, 8)[4]) % 4:
                break
            f += 32*(-d_left*right + chi*aligned_left*(d_right + shift_540))
            if swap:
                g = art.conjugate(g, TAU)
                assert (chi*aligned_left - row(g, 3, 8)[4]) % 4 == 0
                t = row(g, 3, 8)
                f -= 64*t[2]
                t = tuple(DOT(t, col) for col in zip(*INVERSE_ACTION))
            else:
                t = row(g, 3, 8)
            weight = [x-y for x, y in zip(weight, t)]
            contribution.append((f-DOT(t, primitive)) % 128)
        else:
            for i, w in ((3, 30), (4, MU)):
                word = tame_word(w, p)
                ts = [row(g, i, 2) for g in gs]
                t = [DOT(word, col) for col in zip(*ts)]
                weight = [x-y for x, y in zip(weight, t)]
                x = (DOT(word, beta4) if i == 4 else 0)-DOT(t, primitive)
                assert x % 64 == 0
                contribution.append(x % 128)
            solve(tuple(zip(*matrix)), tuple(x % 128 for x in weight))
            totals.append((om, sum(contribution) % 128, tuple(contribution)))
    return totals


def check_rows():
    count = 0
    for g, (_, mu, _) in ell.quadratic_phases().items():
        chi = ell.determinant(g)
        r3, r4 = row(g, 3, 2), row(g, 4, 2)
        assert all(x % 128 == 0 for x in
                   (16*r3[0], 64*r3[2], 32*r3[4], 16*r4[0], 64*r4[2],
                    32*r4[4]-16*(chi-1)))
        if g[2] % 4:
            continue
        t = row(g, 3, 8)
        assert 16*t[0] % 128 == (t[4]-chi*mu) % 4 == 0
        count += 1
    assert count == 1024
    for i, multiple in ((0, 16), (2, 64), (4, 32)):
        assert all((multiple*(r[i]-int(j == i))) % 128 == 0
                   for j, r in enumerate(INVERSE_ACTION))
    print("Rational contractions: 2048 matrices. Quadratic contractions: 1024.")


def check_artin_sum():
    total = 64 + 64  # q3 at 2 and 3, verified by strict_small
    for p in (5, 7, 17, 43):
        field = TameField(p)
        outputs = Counter()
        for scale in (1, 3):
            gs = art.marked_generators(p, scale)
            for ori in range(1, 16, 2):
                if p in (5, 43) and scale*ori % 8 != 7:
                    continue
                out = place(field, gs, scale, ori)
                for shift in range(1, 8):
                    shifted = place(field, gs, scale, ori, shift)
                    assert [(a, b) for a, b, _ in out] == [(a, b) for a, b, _ in shifted]
                for _, value, _ in out:
                    outputs[value] += 1
        assert outputs == {5: {96: 4}, 7: {32: 16}, 17: {0: 16}, 43: {0: 4}}[p]
        total += next(iter(outputs))
        print(f"Prime {p}, totals modulo 128 and multiplicities: {dict(outputs)}")
    assert total % 128 == 0
    print("Strict 119 sum:", total, "=", total % 128, "modulo 128")


def check_prescribed():
    import check_a45 as a45
    reference = a45.reference_cochains()
    basis, solutions = a45.global_patterns(reference)
    a45.check_dyadic(reference, basis, solutions)
    masks = [tuple((s >> (7*j)) & 127 for j in range(5))
             for s in solutions if s >> 21 == 2 + (12 << 7)]
    assert masks == [(0, 120, 2, 2, 12)]
    characters = [a45.squareclass(m) for m in masks[0]]
    assert characters == [1, 25585, 2, 2, 15]
    for a, b, d in zip(characters, (1, 1, 2, 2, 2), (1, 1, 1, 1, -2)):
        v, unit = a45.valuation_unit(a*b*d, 2)
        assert v % 2 == 0 and a45.unit_residue(unit, 8) == 1
    print("Prescribed global squareclasses:", characters)


if __name__ == '__main__':
    import strict_small
    verify()
    check_rows()
    strict_small.dyadic_precision()
    strict_small.frame_lifts()
    for prime in (2, 3):
        print(f"Prime {prime}, q3 on generators: {dict(strict_small.table(prime))}")
    check_artin_sum()
    check_prescribed()
