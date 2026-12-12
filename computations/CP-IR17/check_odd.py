"""IR17. Recover the dyadic Hilbert functional from odd and real data."""
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
import sys

BASE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(BASE / 'CP-IR03'), str(BASE / 'CP-IR16')]
import check_projected as c16
from check_artin import ell
from check_a45 import (GEN, ODD_PLACES, PLACES, PROJECTIONS, U, binary_rref,
                       binary_solutions, chi_two, diagonalize, dot, dual, eye,
                       hilbert_two, local_character, marked, matmul, parity,
                       reference_cochains)
from tame import ONE, TameField, divide, multiply, power

# Local masks on (0, 4, Sigma, 1, 3) in order of increasing significance.
MASKS = {3: (10, 11), 5: (12, 4), 7: (6, 4), 17: (6, 0), 43: (11, 11), 0: (2,)}
M = 1024


def check_functional():
    for index in range(5):
        for u in U:
            bits = sum(bit*((mask >> index) & 1) for p in PLACES
                       for bit, mask in zip(local_character(u, p), MASKS[p])) % 2
            assert bits == hilbert_two(u, (-10, 1, -5, 10, 1)[index])
    for p, masks in MASKS.items():
        # A simultaneous flip of sqrt(15), sqrt(30) changes the two norm signs.
        assert not sum(((mask >> 1) & 1)*b + ((mask >> 2) & 1)*t for mask, b, t in
                       zip(masks, local_character(25585, p), local_character(-714, p))) % 2
    print("Hilbert mask identity: all 35 columns. Norm-sign shifts: all six places.")


def local_matrix(p, gs, multiplier):
    identity = eye(5)
    if p:
        f, inertia = (dual(g, M) for g in gs)
        t, series = identity, [[0]*5 for _ in range(5)]
        for _ in range(p):
            series = [[(x+y) % M for x, y in zip(a, b)] for a, b in zip(series, t)]
            t = matmul(t, inertia, M)
        matrix = [[(x-y) % M for x, y in zip(a+list(u), b+v)]
                  for a, b, u, v in zip(identity, t, f, series)]
    else:
        matrix = [[(x+y) % M for x, y in zip(a, b)]
                  for a, b in zip(identity, dual(gs[0], M))]
    for k in range(len(gs)):
        before, after = [0]*(5*k), [0]*(5*(len(gs)-1-k))
        for factor, block in ((128, identity), (multiplier, PROJECTIONS)):
            matrix.extend(before + [factor*x for x in r] + after for r in block)
    return matrix


def solve_place(p, scale, ref, phases):
    if p:
        gs = [marked(g, ODD_PLACES[p][0], scale, M) for g in ((p, 0, 0, 1), GEN[-1])]
    else:
        gs = [(M-1, 0, 0, 1)]
    matrix = local_matrix(p, gs, 32)
    rhs = [0]*5
    for i, g in enumerate(gs):
        B = g[1]//2 % 2
        g0 = tuple(x % 32 for x in g)
        _, m, j = phases[tuple(x % 16 for x in g)]
        t = local_character(30, p)[i]
        rhs.extend(128*x % M for x in (0, 4*j, 4*j, m+4*t, 4*B))
        classes = (0, B, chi_two(g), chi_two(g), t ^ chi_two(g))
        rhs.extend(32*((x+16*y) % 32) for x, y in zip(ref[g0], classes))
    left, divisors, right = diagonalize(matrix, M)
    transformed = [dot(r, rhs) % M for r in left]
    assert all(v % i == 0 for v, i in zip(transformed, divisors))
    diag = [transformed[i]//divisors[i] for i in range(len(right))]
    sol = [dot(r, diag) % M for r in right]
    assert all((dot(r, sol)-x) % M == 0 for r, x in zip(matrix, rhs))
    readings = [[dot(r, sol[5*i:5*i+5]) % 64 for r in PROJECTIONS]
                for i in range(len(gs))]

    # Homogeneous differences have right sides 512 times bits in projection
    # positions. Only a zero Smith row modulo 1024 can restrict these bits.
    left, divisors, _ = diagonalize(local_matrix(p, gs, 16), M)
    width = 5*len(gs)
    rows = [sum((r[10+j%5+10*(j//5)] % 2) << j for j in range(width))
            for d, r in zip(divisors, left) if d == M]
    combined = sum(mask << (5*i) for i, mask in enumerate(MASKS[p]))
    for pattern in binary_solutions(binary_rref(rows, width), width):
        assert parity(pattern & combined) == 0
    return gs, readings


def norm_sign(field, u, v, s, i, o):
    # v is the lead of the quadratic generator. The paired roots multiply to s.
    z = field.add(field.rational(u), v)
    if z is None:
        z = divide(power(s, 2), field.add(field.rational(u), field.negate(v)))
    first = power(z, Q(1, 2))
    second = divide(s, first)
    swap = field.offset(field.action(v, 1-i, i), v, 2, o)
    acted = field.action(second if swap else first, 1-i, i)
    return field.offset(acted, first, 2, o)


def roots(f, scale, o, h_sign, m_sign):
    sign = 1 if scale == 1 else -1
    if f.p == 3:
        # Neither the lambda root nor S_8 occurs in the mask at 3.
        return None, ONE, None, f.rational(m_sign), f.rational(h_sign)
    r, s, lam = f.marked_leads(o)
    x = power(lam, -2)
    if f.p in (7, 17):
        h = multiply(f.zeta(4, o), x, f.sqrt_two(1))
        m8 = divide(multiply(f.rational(2*sign), (Q(1, 8), Q(0))), f.sqrt_two(o))
    else:
        h = multiply(f.zeta(4, o), x)
        y = multiply(f.rational(-sign), x, power(f.zeta(8, 1), -1))
        # The dominant numerator term in the IR2 formula for V.
        X = multiply(f.rational(Q(-1, 4)), power(f.zeta(16, 1), -scale),
                     (Q(scale, 8)-1, Q(0)))
        main = X if scale == 1 else divide(multiply(f.rational(4), power(s, 3)), X)
        V = divide(main, multiply(f.rational(2), power(y, 2)))
        m8 = divide(V, multiply(f.sqrt_two(o), f.rational(sign), y))
        if not f.equal(power(m8, 2), y):
            return None
    if not f.equal(power(m8, 4), s):
        return None
    return r, s, power(lam, -1), m8, h


def evaluate(p, scale, o, f, gs, readings, phases, stable, h_sign=1, m_sign=1):
    data = roots(f, scale, o, h_sign, m_sign)
    if data is None:
        return None
    r, s, xi, mu, h = data
    ht = power(h, Q(1, 2))
    hp = divide(power(mu, 2), ht)
    sqrt15 = power(f.rational(15), Q(1, 2))
    sqrt30 = multiply(f.sqrt_two(o), sqrt15)
    out = 0
    for i, (g, mask) in enumerate(zip(gs, MASKS[p])):
        A, B = g[2]//2 % 2, g[1]//2 % 2
        m = f.kappa(power(mu, Q(1, 2)), 16, 1-i, i, o)
        J = f.offset(f.action(hp if A else ht, 1-i, i), ht, 4, o)
        g0 = tuple(x % 16 for x in g)
        ell0, m0, j = phases[g0]
        if (p != 3 and (f.kappa(xi, 8, 1-i, i, o)+ell0) % 8) or (m-m0) % 8 or (J-j) % 2:
            return None
        h15 = norm_sign(f, 160, multiply(f.rational(215), s), sqrt15, i, o)
        sig = None
        if mask & 4:
            z = multiply(f.rational(Q(215, 4)), f.zeta(4, o), r, s)
            h30 = norm_sign(f, 6, z, multiply(f.rational(5), sqrt30), i, o)
            S = f.steinberg(xi, mu, 1-i, i, o)
            assert S % 4 == stable[g0]
            sig = 8*((3*m*m-m)//2 + 3*S + 2*J - 2*B + 4*(j*B+j+h30))
        refs = (32*j, -4*m*m+32*(j*B+j+chi_two(g)*B+h15), sig, -16*J)
        assert mask < 16
        for n in range(4):
            if (mask >> n) & 1:
                diff = readings[i][n]-refs[n]
                assert diff % 32 == 0
                out ^= diff//32 % 2
    return out


def main():
    check_functional()
    phases = ell.quadratic_phases()
    stable = c16.marked_steinberg(phases)
    ref = reference_cochains()
    outputs = {}
    for p in PLACES:
        if p == 0:
            _, readings = solve_place(p, 1, ref, phases)
            assert readings[0][1] == 0
            print("Real bit: 0")
            continue
        f = TameField(p)
        outputs[p] = Counter()
        for scale in (1, 3):
            gs, readings = solve_place(p, scale, ref, phases)
            for o in range(1, 32, 2):
                args = (p, scale, o, f, gs, readings, phases, stable)
                value = evaluate(*args)
                if value is None:
                    continue
                if p == 3:
                    for hm in ((1, -1), (-1, 1), (-1, -1)):
                        assert evaluate(*args, *hm) == value
                outputs[p][scale*o % 16, value] += 1
        print(f"Prime {p}, (scale times orientation mod 16, bit): {dict(outputs[p])}")
    assert outputs[3] == {(x, 1): 4 for x in range(1, 16, 2)}
    assert outputs[5] == {(7, 1): 4, (15, 0): 4}
    assert outputs[7] == {(1, 0): 4, (9, 1): 4}
    assert outputs[17] == {(1, 0): 4, (9, 0): 4}
    assert outputs[43] == {(7, 0): 4, (15, 0): 4}
    for label in (7, 15):
        total = 1
        for p in (5, 7, 17, 43):
            key = label if p in (5, 43) else -label % 16
            bits = [x for t, x in outputs[p] if t == key]
            assert len(bits) == 1
            total ^= bits[0]
        assert total == 1
        print(f"Weil label at 5 and 43: {label}. Hilbert functional: {total}")


if __name__ == '__main__':
    main()
