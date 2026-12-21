#!/usr/bin/env python3
"""Exact arithmetic for descent of the marked cuts. Standard library only.

Proposed by @artuskg (AI-assisted research). Source and scope in the note.
No input files, calls to external programs, or assertions disabled by -O.
"""

from collections import Counter
from functools import lru_cache
from itertools import permutations, product
from math import comb, gcd


def check(condition, label):
    if not condition:
        raise ArithmeticError(label)


def axis(n, j):
    return tuple(int(i == j) for i in range(n))


def lin(*terms):
    return tuple(sum(values) for values in zip(*terms))


def mul(a, row):
    return tuple(a * t for t in row)


def sub(row, a, other):
    return tuple(x - a * y for x, y in zip(row, other))


def dot(left, right):
    return sum(x * y for x, y in zip(left, right))


def tensor(left, right):
    return tuple(x * y for x in left for y in right)


def cross(left, right):
    return [tensor(x, y) for x in left for y in right]


def times(row, matrix):
    if not any(row):
        return (0,) * len(matrix[0])
    return lin(*(mul(v, r) for v, r in zip(row, matrix) if v))


def first(row):
    return next(i for i, x in enumerate(row) if x)


def basis(rows, order=None):
    """Triangular lattice basis by elementary integral row operations."""
    work = [tuple(r) for r in rows if any(r)]
    if not work:
        return []
    answer = []
    for j in (range(len(work[0])) if order is None else order):
        while True:
            pivots = [(abs(r[j]), i) for i, r in enumerate(work) if r[j]]
            if not pivots:
                break
            _, i = min(pivots)
            p = work.pop(i)
            if p[j] < 0:
                p = mul(-1, p)
            work = [sub(r, r[j] // p[j], p) if r[j] else r for r in work]
            if not any(r[j] for r in work):
                answer.append(p)
                break
            work.append(p)
    check(not any(any(r) for r in work), "incomplete pivot order")
    return answer


def inside(x, triangular):
    for p in triangular:
        j = first(p)
        q, rem = divmod(x[j], p[j])
        if rem:
            return False
        x = sub(x, q, p)
    return not any(x)


def invariants(rows, n):
    """Free rank and nonunit Smith factors of Z^n / span(rows)."""
    mat = basis(rows)
    rank = len(mat)
    factors = []
    while mat:
        _, i, j = min((abs(v), i, j) for i, r in enumerate(mat)
                      for j, v in enumerate(r) if v)
        p = mat.pop(i)
        if p[j] < 0:
            p = mul(-1, p)
        a = p[j]
        mat = [sub(r, r[j] // a, p) for r in mat]
        if any(r[j] for r in mat):
            mat.append(p)
            continue
        # After clearing column j, perform column operations on the pivot row.
        rem = tuple(v % a if k != j else a for k, v in enumerate(p))
        if any(v for k, v in enumerate(rem) if k != j):
            mat.append(rem)
            continue
        bad = next((r for r in mat if any(v % a for v in r)), None)
        if bad is not None:
            mat.append(lin(rem, bad))
            continue
        if a != 1:
            factors.append(a)
        mat = [r[:j] + r[j+1:] for r in mat]
    return n - rank, tuple(factors)


def receiver():
    """Pole 8, relative (8,9,4,2). Row covectors, physical index 8*x+y."""
    e = [axis(8, i) for i in range(8)]
    z = (0,) * 8
    e0, e1, e2, e3, e4, e5, e6, e7 = e
    # One-word T on input rows. The negative heads are tensor squares
    # of the transpose of I-T, in the same physical order.
    t1 = [e0, e0] + [z] * 6
    t2 = [z, sub(lin(e1, e3, e5, e7), 1, e0)] + [z] * 6
    t4 = [z] + [mul(-1, r) for r in (e5, e6, e7)] + e[4:]

    def opposite(t):
        u = list(zip(*(sub(r, 1, w) for r, w in zip(e, t))))
        return cross(u, u)

    q1, q2, q4 = map(opposite, (t1, t2, t4))
    raw = [sub(axis(64, i), 1, q2[i]) for i in range(64)]
    even = cross(e[::2], e[::2])
    # Free coordinates 3,5,6,7 in the one-word intersection.
    v = [(0, -a-b-d, -a+c+d, a, -b-c-d, b, c, d)
         for a, b, c, d in (axis(4, i) for i in range(4))]
    seed = [times(r, q2) for r in even] + cross(v, v)
    orbit = seed + [times(r, q1) for r in seed]
    closure = basis(orbit + [times(r, q4) for r in orbit])
    check(len(closure) == 33, "opposite closure")
    raw += even + closure
    u = sub(lin(e1, e2), 1, e3)
    probes = (tensor(u, e2), tensor(e2, u))
    detectors = (lin(tensor(lin(e4, e5, e2), e7),
                     tensor(e3, lin(e2, e3, e6))),
                 tensor(lin(e4, e5, e2, e3), e3))
    f = sub(sub(axis(64, 42), 1, axis(64, 10)), 1, axis(64, 34))
    return raw, probes, detectors, f


def part(v, b):
    return v[32*b:32*(b+1)]


def supported(rows, b):
    """A triangular order eliminating the other bit before this one."""
    here = list(range(32*b, 32*(b+1)))
    other = [i ^ 32 for i in here]
    mat = basis(rows, other + here)
    return [part(r, b) for r in mat if not any(part(r, 1-b))]


def lift(v, bit):
    zero = (0,) * len(v)
    return zero + v if bit else v + zero


def local_tests():
    raw, (p, q), (z, w), f = receiver()
    check(len(raw) == 113 and raw[42] == axis(64, 10), "raw rows")
    check(axis(64, 34) in raw and sub(axis(64, 42), 1, f) ==
          lin(axis(64, 10), axis(64, 34)), "landing")
    check(not any(p[32:] + q[32:]), "probe supports")
    check([dot(v, t) for v in (p, q) for t in (z, w)] == [-1, 0, 0, -1],
          "named detectors")
    check(all(dot(r, t) % 2 == 0 for r in raw for t in (z, w)), "parity")
    check(dot(f, z) == dot(f, w) == 0, "landing on testers")
    check(z[3] == w[3] == 0, "moving atom has no tester component")
    for i, j in ((23, 19), (39, 35)):
        check([z[i], z[j], w[i], w[j]] == [1, 0, 0, 1], "terminal minors")
    d = lin(mul(-1, axis(64, 40)), *(axis(64, j) for j in range(42, 46)))
    u = axis(64, 3)
    check(all(dot(r, t) == 0 for r in raw + [p, q] for t in (d, u)),
          "stable vectors")
    check((dot(f, d), dot(f, u), d[42], u[42]) == (1, 0, 1, 0), "landing pair")
    check(not any(d[:32]) and not any(u[32:]), "opposite supports")

    # Target-form §2 gives these projected pure rows on dropping the repair.
    # The old Smith exponents imply 7*g is in the span whenever 2*g is.
    parity = [(1, 1, 0, 1, 0, 0)] + [
        mul(k, axis(6, i)) for i, k in enumerate((0, 2, 1, 2, 1, 1)) if k]
    check(invariants(parity, 6) == (0, (2, 2)), "target parity lattice")
    for i in range(6):
        g = axis(6, i)
        check(inside(mul(2, g), basis(parity)) and
              sub(mul(7, g), 3, mul(2, g)) == g, "pure landing")

    for extra in (0, 1):
        rows = raw + [f] * extra
        check(invariants(rows, 64) == (16-extra, (2, 2)), "unsaturated")
        proj = [basis(part(r, b) for r in rows) for b in (0, 1)]
        caps = [supported(rows, b) for b in (0, 1)]
        split = [lift(v, b) for b in (0, 1) for v in proj[b]]
        cover = [lift(v, b) for b in (0, 1) for v in caps[b]]
        scalar = rows + [lift(mul(2, v), 0) for v in proj[0]]
        check(invariants(split, 64) == (14-extra, (2,)), "cut quotient")
        check(invariants(cover, 64) == (18-extra, (2, 2, 2)), "cut refinement")
        check(invariants(scalar, 64) == (14-extra, (2, 2, 2, 2)), "score")
        split_basis = basis(split)
        check([inside(v, split_basis) for v in (p, q)] == [False, True],
              "named cut losses")
        for name, rs in (("original", rows), ("score", scalar)):
            lattice = basis(rs)
            for v in (p, q, lin(p, q)):
                check(not inside(v, lattice) and inside(mul(2, v), lattice), name)
        for b in (0, 1):
            check(invariants(proj[b], 32) == [(5, (2,)), (9-extra, ())][b],
                  "restricted equations")
            check(invariants(caps[b], 32) == [(7, (2, 2)), (11-extra, (2,))][b],
                  "image modules")
            drows = basis(caps[b] + proj[1-b])
            check(all(inside(v, drows) for v in proj[b]) and
                  invariants(drows, 32) == (2, (2,)), "physical flip")
            hostile = rows + [lift(v, b) for v in proj[1-b]]
            check(invariants(hostile, 64) == [(11-extra, (2,)), (7, (2, 2))][b],
                  "physical flip quotient")
            hostile_basis = basis(hostile)
            check([inside(v, hostile_basis) for v in (p, q)] == [False, True],
                  "physical flip probe classes")
        print("raw" if not extra else "signed", "ranks M/cover/cuts/flip0/flip1",
              16-extra, 18-extra, 14-extra, 11-extra, 7)
    return d, u


def moved_atoms(u, m):
    # Positions with nonzero frame change modulo four.
    return [85 + 3*64 + i for i, v in enumerate(u) if (2*m*v) % 4]


def completions(d, u):
    # Use joint representatives of the 21a section 1 congruences on a and c.
    # a and c are independent here. No gcd inference from these residue tests.
    period = 343 * 32
    a = next(x for x in range(period) if x % 343 == 105 and x % 32 == 6)
    c = next(x for x in range(period) if x % 343 == 329 and x % 32 == 19)
    check((203//7 * (c//7) - (a//7) * (63//7)) % 7 != 0, "tail minors")
    for h in range(1, 13):
        mod = 1 << h
        # Paid z-quotient at two is cyclic of order gcd(2a,2^h).
        size = gcd(mod, 2*a)
        check(size == min(4, mod) and (-a - 2*c) % size == 0, "2H=x")
        check((a % size != 0) == (h >= 2), "probe")
    check(a % 4 == 2 and c % 2 == 1, "residues")
    # Use the affine map lambda -> lambda + m(target - lambda).
    # Four tests on each coordinate cover every input residue modulo four.
    count = 0
    for shift, eps in product((-1, 0, 1), (0, 1)):
        t = a + shift * period
        m = -(t // 2)
        check(m % 7 == 0 and m % 4 == 1 and 4*m == -2*t, "shear")
        target = lin(mul(c, d), mul(2*eps, u))
        check(target[42] == c and any(x % 4 for x in target[:32]) == bool(eps),
              "two completions")
        check(target[3] == 2*eps and moved_atoms(u, m) == [280], "one moving atom")
        for v, r in product(target, range(4)):
            check((r + m*(v-r) - v) % 4 == 0, "overwrite modulo four")
            count += 1
    for odd in (1, 3, 5, 7, 9, 11, 15, 343, 1001):
        factor = odd if odd % 4 == 1 else -odd
        m = -(a // 2) * factor
        check(m % 4 == 1 and m % (7*odd) == 0 and (4*m) % (2*a) == 0,
              "prescribed odd modulus")
    print("shear coordinate checks", count, "dyadic depths 1..12")


def match_tests():
    # A0 spans 0,1. A1 spans 2,3. Two partners. Local relations e0-e2,e1.
    # Index = 2*physical + partner. Every bijection from unequal to equal.
    eye = [axis(8, i) for i in range(8)]
    local = [sub(eye[i], 1, eye[4+i]) for i in (0, 1)] + eye[2:4]
    equal, unequal = (0, 2, 5, 7), (1, 3, 4, 6)
    hist = Counter()
    for perm in permutations(equal):
        lut = dict(zip(unequal, perm))

        def lower(row):
            return lin(*(mul(row[i], eye[lut[i]]) for i in unequal))

        forced = basis(local + [lower(r) for r in local])
        check(invariants(forced, 8)[1] == (), "small matching, integral")
        cost = len(forced) - len(local)
        check(cost == 2 + int(lut[6] == 2), "matching excess")
        hist[cost] += 1
        if 0 not in perm[:3]:
            check(not inside(eye[0], forced), "equality need not descend at minimum")

        # Two later selected standard pairs. Compute the coefficients by
        # expanding three literal tensor factors as polynomials.
        def expand(row, seq):
            terms = [row, lower(row)]
            for bit in seq:
                new = [(0,) * (2*len(terms[0]))] * (len(terms)+1)
                for k, v in enumerate(terms):
                    new[k] = lin(new[k], tensor(v, axis(2, bit)))
                    if bit:
                        new[k+1] = lin(new[k+1], tensor(v, (1, 0)))
                terms = new
            return terms

        tests = [expand(v, s) for v in local for s in product((0, 1), repeat=2)]
        first_two = basis([v for terms in tests for v in terms[:2]])
        want = basis(cross(forced, [axis(4, i) for i in range(4)]))
        check(all(inside(v, first_two) for v in want) and
              all(inside(v, want) for terms in tests for v in terms),
              "stopped coefficients through degree three")
    check(hist == {2: 18, 3: 6}, "matching census")
    print("toy matchings", sorted(hist.items()), "through degree 3")


@lru_cache(None)
def survives(lam, groups):
    # Four-primary control model. Images of x,E,H,F,T in Z/4 + Z/2.
    # F -> lam*z + T and T -> T are in bit 0 of receiver 3.
    vals = ((2, 0), (2, 0), (1, 0), (lam, 1), (0, 1))

    def image(row):
        return (sum(v[0]*i for v, i in zip(vals, row)) % 4,
                sum(v[1]*i for v, i in zip(vals, row)) % 2)

    killed = {(0, 0)}
    for row in product(range(4), repeat=5):
        if image(row) != (0, 0):
            continue
        for block in groups:
            a, b = image(tuple(x if j in block else 0 for j, x in enumerate(row)))
            killed |= {((c+r*a) % 4, (d+r*b) % 2)
                       for c, d in killed for r in (1, 2, 3)}
    return (2, 0) not in killed


def signature_groups(tag, first_sign, signs, budgets):
    def scores(s):
        # Zero denotes a nonhit. The other receiver's scores are constant.
        seq = ((s,) if s else ()) + signs
        return tuple(sum(seq[:b]) for b in budgets)

    marks = ((-first_sign, first_sign, 0, 0, 0) if tag == 0 else
             (0, 0, first_sign, -first_sign, -first_sign) if tag == 3 else
             (0, 0, 0, 0, 0))
    blocks = {}
    for i, sign in enumerate(marks):
        blocks.setdefault(scores(sign), []).append(i)
    return tuple(tuple(v) for v in blocks.values())


def stopping_tests():
    total = 0
    for n in range(1, 7):
        for mask in range(1 << (n-1)):
            budgets = tuple(i+1 for i in range(n-1) if mask >> i & 1) + (n,)
            b = len(budgets)
            histogram = Counter()
            for size in range(n+1):
                for signs in product((-1, 1), repeat=size):
                    for tag, sigma in ((0, 1), (0, -1), (3, 1), (3, -1), (9, 1)):
                        groups = signature_groups(tag, sigma, signs, budgets)
                        tie = size == n and all(signs[k-1] == sigma for k in budgets)
                        if tag == 3 and tie:
                            histogram[sigma + sum(signs[:n-1])] += 1
                        for lam in range(4):
                            prediction = tag == 9 or (tag == 3 and tie and lam == 0)
                            check(survives(lam, groups) == prediction, "universal quotient")
                            total += 1
            law = Counter()
            for k, sign in product(range(n-b+1), (-1, 1)):
                law[sign*b + 2*k - (n-b)] += comb(n-b, k)
            check(law == histogram, "conditional sign law")
    check((469-2*64, 469-2*64+32, 4*469) == (341, 373, 1876), "central bounds")
    print("signature checks", total, "budgets 63", "central 341/1876 or 373/1876")


if __name__ == "__main__":
    completions(*local_tests())
    match_tests()
    stopping_tests()
    print("OK")
