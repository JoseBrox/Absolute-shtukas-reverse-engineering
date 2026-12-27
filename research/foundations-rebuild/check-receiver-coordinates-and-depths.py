"""Finite controls for Changing receiver coordinates and growing depths.

Proposed by @artuskg (AI-assisted research). Standard library only.
Run with assertions enabled. The installed signed marks, their primitive
sections and their kernel image are inputs, not recomputed matrices.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, gcd, lcm


if not __debug__:
    raise RuntimeError("Enable assertions")


def vp(n, p):
    assert n
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def dot(xs, ys):
    return sum(x*y for x, y in zip(xs, ys))


def scaled(v, c):
    return tuple(c*x for x in v)


def sub(u, v):
    return tuple(x-y for x, y in zip(u, v))


def mul(A, B):
    return tuple(tuple(dot(row, col) for col in zip(*B)) for row in A)


def mv(A, v):
    return tuple(dot(row, v) for row in A)


def det(A):
    (a, b), (c, d) = A
    return a*d-b*c


def adj(A):
    (a, b), (c, d) = A
    return ((d, -b), (-c, a))


def scale(A, k):
    return tuple(scaled(row, k) for row in A)


def inverse(A):
    return scale(adj(A), F(1, det(A)))


I = ((1, 0), (0, 1))
SWAP = ((0, 1), (1, 0))
P = ((2, -1), (1, 2))
PT = ((2, 1), (-1, 2))
J = ((1, 0), (0, -1))
K = ((1, -1), (0, -1))
# Integral two-dimensional representation of S_3.
R = ((0, -1), (1, -1))


def power(A, n):
    v = I
    while n:
        if n % 2:
            v = mul(A, v)
        A = mul(A, A)
        n //= 2
    return v


def residue(A, p):
    return tuple(tuple(x.numerator*pow(x.denominator, -1, p) % p
                       for x in row) for row in A)


def group(gens, p):
    """Return the finite enumeration or a nonidentity congruence witness."""
    known = {I: I}
    todo = [I]
    for u in todo:
        for a in gens:
            v = mul(a, u)
            m = residue(v, p)
            if m not in known:
                known[m] = v
                todo.append(v)
            elif known[m] != v:
                return None, mul(inverse(known[m]), v)
    return tuple(todo), None


def groups():
    reflection = mul(mul(P, inverse(PT)), J)
    assert all(mul(x, x) == I for x in (reflection, J, K))
    finite = infinite = 0
    for p in (3, 7, 11):
        for generators, order in (((R, SWAP), 6), ((SWAP, J), 8),
                                  ((reflection,), 2), ((J, K), 0),
                                  ((J, reflection), 0)):
            elements, witness = group(generators, p)
            if order:
                assert len(elements) == order and witness is None
                finite += 1
            else:
                assert witness != I and residue(witness, p) == I
                # Check the first two strict valuation jumps.
                prev = None
                for n in (1, p, p*p):
                    X = power(witness, n)
                    t = min(vp((X[i][j]-I[i][j]).numerator, p)
                            for i, j in product(range(2), repeat=2)
                            if X[i][j] != I[i][j])
                    assert prev is None or t == prev+1
                    prev = t
                infinite += 1
    print("finite enumerations", finite, "infinite witnesses", infinite)


class Equations:
    """Homogeneous integer equations, indexed by variable names."""

    def __init__(self):
        self.names = {}
        self.rows = []

    def col(self, key):
        return self.names.setdefault(key, len(self.names))

    def row(self, *terms):
        r = {}
        for key, a in terms:
            i = self.col(key)
            r[i] = r.get(i, 0)+a
        self.rows.append({i: v for i, v in r.items() if v})

    def lattice(self, ports):
        # Intersect integer kernels, one equation at a time. Euclidean
        # operations are unimodular on the current basis columns.
        n = len(self.names)
        basis = [tuple(int(i == j) for j in range(n)) for i in range(n)]
        for row in self.rows:
            vals = [sum(v[j]*a for j, a in row.items()) for v in basis]
            nz = [(a, v) for a, v in zip(vals, basis) if a]
            if not nz:
                continue
            basis = [v for a, v in zip(vals, basis) if not a]
            nz.sort(key=lambda e: abs(e[0]))
            a, u = nz[0]
            for b, v in nz[1:]:
                while b:
                    c = b//a
                    b, v = b-c*a, sub(v, scaled(u, c))
                    if b:
                        a, b, u, v = b, a, v, u
                basis.append(v)
        assert all(sum(v[j]*a for j, a in row.items()) == 0
                   for v in basis for row in self.rows)
        return [tuple(v[self.names[t]] for t in ports) for v in basis]

    def fresh(self, ports, p, h):
        # A least-valuation pivot divides all residual entries. Solve its
        # equation, retaining the free annihilator in the chosen reads.
        q = p**h
        active = set(range(len(self.names)))
        A = [{j: a % q for j, a in row.items() if a % q} for row in self.rows]
        F0 = [{self.names[key]: 1} for key in ports]
        gens = []
        while True:
            best = None
            for i, row in enumerate(A):
                if row:
                    cand = min((gcd(v, q), j) for j, v in row.items())
                    if best is None or cand[0] < best[0]:
                        best = (*cand, i)
                    if best[0] == 1:
                        break
            if best is None:
                break
            s, j, i = best
            row = A.pop(i)
            active.remove(j)
            inv = pow(row.pop(j)//s, -1, q)
            factors = {k: v//s*inv % q for k, v in row.items()}
            if s > 1:
                gens.append(tuple((q//s)*f.get(j, 0) % q for f in F0))
            for f in A+F0:
                a = f.pop(j, 0)
                if a:
                    for k, x in factors.items():
                        v = (f.get(k, 0)-a*x) % q
                        if v:
                            f[k] = v
                        else:
                            f.pop(k, None)
        gens.extend(tuple(f.get(j, 0) for f in F0) for j in sorted(active))
        return gens


def check_small():
    tested = 0
    for p, h in ((2, 1), (2, 2), (2, 3), (3, 2), (5, 1)):
        q = p**h
        for a, b, c, d in product(range(-2, 3), repeat=4):
            E = Equations()
            E.row((0, a), (1, b))
            E.row((0, c), (1, d))
            sols = {(x, y) for x, y in product(range(q), repeat=2)
                    if (a*x+b*y) % q == (c*x+d*y) % q == 0}
            got = {(0, 0)}
            for u, v in E.fresh((0, 1), p, h):
                got = {((x+i*u) % q, (y+i*v) % q)
                       for x, y in got for i in range(q)}
            assert got == sols
            kernel = E.lattice((0, 1))
            assert len(kernel) == (0 if a*d != b*c else 1 if any((a, b, c, d)) else 2)
            if len(kernel) == 1:
                assert gcd(*kernel[0]) == 1
            tested += 1
    print("small systems", tested)


def frames(p):
    s0 = ((p*p, 0), (-p, 1))
    s2 = ((p*p, 0), (0, 1))
    return s0, mul(s0, SWAP), s2, mul(s2, SWAP)


def arrows(p):
    ss = frames(p)
    base = adj(ss[0])
    G = [I]+[mul(s, base) for s in ss[1:]]
    assert all(abs(det(g)) == p**4 and min(vp(x, p) for row in g
               for x in row if x) < 2 for g in G[1:])
    steps = {(i, j): mul(G[j], inverse(G[i])) for i, j in product(range(4), repeat=2)}
    for i, j, k in product(range(4), repeat=3):
        assert mul(steps[j, k], steps[i, j]) == steps[i, k]
    return G


W1, W4 = 126, -98
OMEGA = W1*W4
XY = ('x', 'y')


def four_charts(n, p, unit=False):
    """Use the raw marked equations first, without rational normalization.

    There is one root gauge pair at each of n+1 zero vertices. Vertex n
    serves also as the common anchor. f_1, f_4 and a at the testing copies
    are the specified integer arrows applied to the corresponding marks.
    """
    G = [I]*4 if unit else arrows(p)
    E = Equations()
    for i in range(n):
        for test, j in enumerate((i % 2, 2+i % 2)):
            g = G[j]
            modulus = p**(i+2+2*int(j != 0))
            for b in range(2):
                a, f, t = (('mark', i, j, b, r) for r in ('a', 'f1', 'f4'))
                E.row((a, 1), *[((n, k), -7*g[b][k]) for k in range(2)])
                E.row((f, 1), *[((i, k), -W1*g[b][k]) for k in range(2)])
                read = [(f, W4), (a, -18*W4)]
                if test:
                    E.row((t, 1), *[((i+1, k), -W4*g[b][k]) for k in range(2)])
                    read += [(t, -W1), (a, -14*W1)]
                E.row(*read, (('slack', i, j, b), -modulus))
                if not (i or test or b):
                    E.row(*read, ('x', -p*p), ('extra', p**3))
    E.row(('y', 1), ('x', -1))
    return E


def first_index(vectors, q=0):
    assert all((x-y) % q == 0 if q else x == y for x, y in vectors)
    return gcd(q, *(x for x, _ in vectors))


def moving_digits():
    raw = fresh = controls = 0
    for p in (5, 11):
        assert OMEGA % p
        for n in range(1, 11):
            E = four_charts(n, p)
            assert first_index(E.lattice(XY)) == p
            raw += 1
            for h in range(1, n+6):
                idx = first_index(E.fresh(XY, p, h), p**h)
                assert idx == (1 if h <= n+2 else p)
                fresh += 1
            for q in (2, 3, 7):
                assert first_index(E.fresh(XY, q, 3), q**3) == 1
                controls += 1

            # Replace every transport by the identity. Coordinate one
            # is now separately free of the other throughout. Check the
            # actual index and the stabilization of its visible depth.
            T = four_charts(n, p, unit=True)
            exact = first_index(T.lattice(XY))
            for h in (5, n+6):
                assert first_index(T.fresh(XY, p, h), p**h) == exact
                controls += 1
    print("four charts", raw, "moving depths", fresh, "controls", controls)


def single_row():
    # The two adjacent reads are -98*t and 126*t. Each equality of
    # successive reads is required only modulo 3^(2*n+1).
    fresh = 0
    for n in range(1, 17):
        E = Equations()
        for i in range(n+1):
            terms = [(('slack', i), -3**(2*n+1))]
            terms += [(i-1, W1)] if i else [('u', 1)]
            if i != n:
                terms += [(i, -W4)]
            E.row(*terms)
        E.row(('x', 1), ('u', -1), ('extra', -3))
        E.row(('x', 1), ('y', -1))
        assert first_index(E.lattice(XY)) == 3
        for h in range(1, 2*n+4):
            assert first_index(E.fresh(XY, 3, h), 3**h) == (1 if h <= 2*n else 3)
            fresh += 1
    print("one optional row", 16, "depths", fresh)


def scalar_ratio(n):
    E = Equations()
    for i in range(n):
        E.row((i+1, 3), (i, -2))
    E.row(('x', 1), (n, -2), (0, 1))
    E.row(('y', 1), (0, -1))
    return E, 3**n, 2**(n+1)-3**n


def shear(n):
    E = Equations()
    for t in range(2*n):
        A = (J, K)[t % 2]
        for b in range(2):
            E.row(((t+1, b), 1), *[((t, a), -A[b][a]) for a in range(2)])
    E.row(((0, 0), 1))
    E.row(('x', 1), ((0, 1), -1), ((2*n, 0), -1), ((0, 0), 1))
    E.row(('y', 1), ((0, 1), -1))
    assert power(mul(K, J), n) == ((1, n), (0, 1))
    return E, 1, 1+n


def rotation(n):
    E = Equations()
    for c in range(2):
        for i in range(n):
            for j, A in enumerate((PT, P)):
                for b in range(2):
                    E.row(((c, i+j, b), 1),
                          *[(('z', c, i, k), -A[b][k]) for k in range(2)])
        for b in range(2):
            E.row(((c, n, b), 2), ((c, 0, b), -1), ('x', -int(c == b)))
    E.row(('y', 1), ((0, 0, 0), -1), ((1, 0, 1), -1))
    ((a, _), (b, _)) = power(P, n)
    return E, 2*(a*a-3*b*b), a*a+9*b*b


def orbits():
    raw = fresh = local = 0
    for build in (scalar_ratio, shear, rotation):
        for n in range(1, 13):
            E, u, v = build(n)
            basis = E.lattice(XY)
            assert any(x for x, y in basis)
            assert all(y*v == u*x for x, y in basis)
            raw += 1
            for p in (2, 3, 5, 7, 11):
                if v % p == 0:
                    continue
                assert gcd(p, *(x for x, y in basis)) == 1
                for h in (1, 2, 4):
                    q = p**h
                    vecs = E.fresh(XY, p, h)
                    assert gcd(q, *(x for x, y in vecs)) == 1
                    assert all((v*y-u*x) % q == 0 for x, y in vecs)
                    fresh += 1
    for p in (2, 3, 5, 7, 11):
        for h in range(1, 8):
            q = p**h
            n = factorial(12) * p**h
            a, b = pow(3, n, q), pow(2, n+1, q)
            assert a*pow(b-a, -1, q) % q == {2: -1, 3: 0}.get(p, 1) % q
            assert pow(1+n, -1, q) == 1
            A, B, m = I, P, n
            while m:
                if m % 2:
                    A = residue(mul(A, B), q)
                B = residue(mul(B, B), q)
                m //= 2
            ((a, _), (b, _)) = A
            v = a*a+9*b*b
            u = 2*(a*a-3*b*b)
            assert u*pow(v, -1, q) % q == (-1 if p == 5 else 2) % q
            local += 3
    print("loop reports", raw, "full reductions", fresh, "tail residues", local)


def weighted_basis():
    # Two private columns and three block positions. Erasing arbitrary
    # sets of differences leaves partitions. Use nonunit row factors.
    rows = [(2, 0, -2, 0, 0), (-3, 3, 0, 0, 0), (0, 5, 0, -5, 0),
            (6, 0, 0, 0, -6), (0, 4, 0, 0, -4)]
    count = 0
    for p in (2, 3, 5):
        bases = []
        for i, j in combinations(range(len(rows)), 2):
            A = (rows[i][:2], rows[j][:2])
            if det(A):
                bases.append((i, j, vp(det(A), p), inverse(A)))
        for k in product(range(4), repeat=5):
            i, j, _, M = max(bases, key=lambda z: k[z[0]]+k[z[1]]-z[2])
            for t, row in enumerate(rows):
                (u, v), = mul((row[:2],), M)
                for c, y in ((u, i), (v, j)):
                    if c:
                        assert vp(c.numerator, p)-vp(c.denominator, p) >= k[t]-k[y]
                r = sub(sub(row, scaled(rows[i], u)), scaled(rows[j], v))
                assert not any(r[:2]) and sum(r) == 0 and sum(bool(x) for x in r) <= 2
            count += 1
    print("weighted basis choices", count)


def binary_rounding(active):
    """Exact stopping test for four sublattices of Z_2^2 with trivial group.

    They contain 4 Z_2^2, and their sum is the whole space in these tests.
    Below the root an exposed pair with different first digits need only
    be checked at relative exponents -1 and 0. Thus a parent needs only
    the child's first-digit map. Enumerate possible maps from the leaves.
    """
    D = tuple(product(range(2), repeat=2))
    digits = range(4)
    forms = tuple(frames(2)[j] for j in active)

    def mask(u):
        return sum(1 << i for i, A in enumerate(forms)
                   if all(a % 4 == 0 for a in mv(A, u)))

    lo = {(a, b): mask(scaled(sub(D[a], D[b]), 2))
          for a, b in product(digits, repeat=2)}
    hi = {}
    for a, b, c, d in product(digits, repeat=4):
        z = sub(D[a], D[b])
        hi[a, b, c, d] = mask(sub(z, scaled(sub(D[d], D[c]), 2)))

    def first_ok(f):
        return all(lo[a, b] & ~lo[f[a], f[b]] == 0
                   for a, b in combinations(digits, 2))

    def extends(f, available):
        chosen = []

        def go(b):
            if b == 4:
                return True
            for g in available:
                if all(hi[a, b, c, d] & ~hi[f[a], f[b], z[c], g[d]] == 0
                       for a, z in enumerate(chosen)
                       for c, d in product(digits, repeat=2)):
                    chosen.append(g)
                    if go(b+1):
                        return True
                    chosen.pop()
            return False
        return go(0)

    possible = [f for f in product(digits, repeat=4) if first_ok(f)]
    reached = {(i, i, i, i) for i in digits}
    counts = [len(reached)]
    identity = tuple(digits)
    assert extends(identity, [identity])  # first two prescribed digits
    while True:
        new = {f for f in possible if f not in reached and extends(f, sorted(reached))}
        if not new:
            break
        reached |= new
        counts.append(len(reached))
    return identity in reached, counts


def small_automata():
    for active in ((0, 1, 2, 3), (0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3), (2, 3)):
        passes, counts = binary_rounding(active)
        print("digit maps", active, counts, passes)
        assert passes == (len(active) < 4)


def homotheties():
    # Work with an actual noncommutative loop group. A cell is good if
    # it contains a representative fixed by its entire stabilizer.
    H, _ = group((R, SWAP), 7)
    cells = 0
    for p in (2, 3, 5):
        a = vp(len(H), p)
        bound = 1+a*(len(H).bit_length()-1)

        def mod(u, q):
            return tuple(x % q for x in u)

        def section(u, n):
            q = p**n
            K0 = [A for A in H if mod(mv(A, u), q) == u]
            for z in product(range(p**a), repeat=2):
                t = sub(u, scaled(z, -q))
                x = tuple(F(sum(c), len(K0)) for c in zip(*(mv(A, t) for A in K0)))
                if all(v.numerator % q == 0 and v.denominator % p
                       for v in sub(x, u)):
                    assert all(mv(A, x) == x for A in K0)
                    return x
            return None

        chosen = {}
        for n in range(1, bound+1):
            q = p**n
            for u in product(range(q), repeat=2):
                if (n, u) in chosen:
                    continue
                x = chosen.get((n-1, mod(u, q//p)))
                if x is None:
                    x = section(u, n)
                if x is None:
                    continue
                for A in H:
                    key = n, mod(mv(A, u), q)
                    value = mv(A, x)
                    assert chosen.setdefault(key, value) == value
        q = p**bound
        by_prefix = {}
        for u in product(range(q), repeat=2):
            x = chosen[bound, u]
            assert all(t.numerator % p == 0 and t.denominator % p for t in sub(x, u))
            for A in H:
                assert chosen[bound, mod(mv(A, u), q)] == mv(A, x)
            for m in range(1, bound+1):
                key = m, mod(u, p**m)
                old = by_prefix.setdefault(key, x)
                assert all(t.numerator % (p**m) == 0 for t in sub(old, x))
            cells += 1
    print("equivariant S3 rounding inputs", cells)


def index2(columns, q):
    vs = list(columns)+[(q, 0), (0, q)]
    return gcd(*(det(A) for A in combinations(vs, 2)))


def pinned_checks():
    """Compare two images as subgroups of (Z/q)^2 by their indices."""
    count = 0
    for p in (2, 3, 5):
        for n in range(2, 10):
            E = Equations()
            for i in range(n+1):
                A = (SWAP, R, I)[i % 3]
                j = (i+1) % (n+1)
                # Heterogeneous clocks including a high-clock segment
                # and a short edge, then a second route to vertex 0.
                for t, k, B, dest in [(0, 1 if i == n else n+4, A, j),
                                      (1, (2*i+n) % (n+2), I, 0)]:
                    for b in range(2):
                        E.row(((dest, b), 1), (('slack', t, i, b), -p**k),
                              *[((i, a), -B[b][a]) for a in range(2)])
            E.row(('x', -2), ((0, 0), 1), ((n, 1), -1))
            E.row(('y', -3), ((n, 0), 1), ((0, 1), 1))
            exact = E.lattice(XY)
            for h in (1, 2, 4, 6):
                q = p**h
                reduced = E.fresh(XY, p, h+5)
                assert index2(exact, q) == index2(reduced, q) == index2(exact+reduced, q)
                count += 1
    print("pinned comparisons at loss five", count)


def dyadic_chain(n, extra=1):
    # At label 0 the raw equations are imposed on the mark a=7*g.
    # Keep the factors 7, 126, 3 and 4, even in the auxiliary paths.
    E = Equations()
    for i in range(n+1):
        f, s = (i, 0), (i, 1)
        E.row((f, -8*7), (s, 16*7))
        E.row((f, -7), (s, 2*7))
        if i == n:
            E.row((f, 14))
            E.row((s, 14))
        else:
            u, v = ('aux', i, 0), ('aux', i, 1)
            E.row((u, 7), ((i+1, 1), -28))
            E.row(((i+1, 0), 7), (v, -28))
            for b, other in enumerate((u, v)):
                E.row(((i, b), W1), (other, -W1),
                      (('slack', i, b), -2**(i+1+extra)))
    E.row(('x', 2), ((0, 1), -W1), ((n, 1), W1), ('extra', -4))
    E.row(('y', 1), ('x', -1))
    return E


def dyadic():
    T = scale(((-5, 16), (-1, 5)), F(1, 3))
    W = ((0, 4), (F(1, 4), 0))
    assert mul(T, T) == mul(W, W) == I and mul(T, W) == scale(mul(W, T), -1)
    H, _ = group((T, W), 5)
    assert len(H) == 8 and scale(I, -1) in H
    S = ((1, 0), (0, 4))
    Z = mul(mul(S, T), inverse(S))
    assert mul(mul(S, W), inverse(S)) == SWAP
    assert mv(Z, (1, 2)) == (1, 2) and mv(Z, (2, 1)) == (-2, -1)
    assert residue(Z, 4)[0][1] == residue(Z, 4)[1][0] == 0
    count = control = 0
    for n in range(1, 17):
        E = dyadic_chain(n)
        assert first_index(dyadic_chain(n, extra=0).lattice(XY)) == 1
        assert first_index(E.lattice(XY)) == 2
        for h in range(1, n+5):
            assert first_index(E.fresh(XY, 2, h), 2**h) == (1 if h <= n+1 else 2)
            count += 1
        for p in (3, 5, 7):
            assert first_index(E.fresh(XY, p, 3), p**3) == 1
            control += 1
    print("dyadic chains", 16, "depths", count, "controls", control+16)


if __name__ == "__main__":
    check_small()
    groups()
    orbits()
    weighted_basis()
    single_row()
    moving_digits()
    dyadic()
    small_automata()
    homotheties()
    pinned_checks()
