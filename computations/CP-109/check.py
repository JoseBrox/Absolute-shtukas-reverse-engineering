"""Exact finite checks for CP-109. Run with assertions enabled."""
from fractions import Fraction
from itertools import combinations, permutations, product
from math import gcd, comb
import sympy as sp
from sympy import Matrix as Mat, eye, zeros, diag
from sympy.matrices.normalforms import smith_normal_form


def subsets(n, k):
    return list(combinations(range(n), k))


def minor_data(A):
    for k in range(1, min(A.shape) + 1):
        for cols in subsets(A.cols, k):
            for rows in subsets(A.rows, k):
                yield rows, cols, int(A.extract(rows, cols).det())


def val(a, p):
    a = abs(int(a))
    assert a
    if not p:
        return 0
    j = 0
    while a % p == 0:
        a //= p
        j += 1
    return j


def prefixes(A, a, b, p):
    out = [0] + [None] * A.rank()
    for rows, cols, m in minor_data(A):
        if m:
            v = sum(a[i] for i in cols) - sum(b[i] for i in rows) - val(m, p)
            k = len(cols)
            out[k] = v if out[k] is None else max(out[k], v)
    d = [v - u for u, v in zip(out, out[1:])]
    assert d == sorted(d, reverse=True)
    return out


def smith(A, a, b, p):
    # Clear exponents on both sides before taking ordinary integer Smith form.
    t, u = max(a), min(b)
    B = diag(*(p**(v-u) for v in b)) * A * diag(*(p**(t-v) for v in a))
    S = smith_normal_form(B, domain=sp.ZZ)
    out = [0]
    for v in S.diagonal():
        if v:
            out.append(out[-1] + t - u - val(v, p))
    return out


def prefix_tests():
    Q = Mat([[1, 2, 0], [3, 7, 6], [0, 0, 1]])
    assert Q.det() == 1
    cases = improvements = 0
    for A in [Q, Q.inv(), Q.row_join(Mat([2, 0, 3]))]:
        for a in product([-1, 2], repeat=A.cols):
            for b in [(1, 0, -1), (-2, 1, 2)]:
                h = prefixes(A, a, b, 0)
                for p in (2, 3, 7):
                    v = prefixes(A, a, b, p)
                    assert v == smith(A, a, b, p)
                    assert all(x <= y for x, y in zip(v, h))
                    if A.rows == A.cols:
                        assert v[-1] == h[-1]
                    improvements += int(v != h)
                    cases += 1
    print("relative prefixes versus integer Smith", cases, "strict", improvements)


def index(A):
    k = A.rank()
    return gcd(*(abs(m) for r, c, m in minor_data(A) if len(c) == k))


def stages():
    # Initial rows e1 and (1,2), then two groups in successive row directions.
    U = Mat([[1, 0], [0, 0], [0, 1], [0, 2]])
    for v in [(1, 1), (2, 2), (3, 6), (0, 3)]:
        A = sp.kronecker_product(Mat(v), eye(2))
        B = sp.kronecker_product(Mat([2, 1]), eye(2))
        k = U.row_join(A).rank() - 2
        # Quotient by U via primitive row functionals.
        P = Mat([[0, 1, 0, 0], [0, 0, -2, 1]])
        assert P * U == zeros(2, 2) and index(P) == 1
        Y = P * A
        h = index(Y)
        if k == 1:
            w = next(y for y in Y.columnspace() if y != zeros(2, 1))
            R = Mat([[-w[1], w[0]]]) / gcd(*w)
            h *= index(R * P * B)
        else:
            assert k == 2
        values = [abs(int(U.row_join(A[:, a]).row_join(B[:, b]).det()))
                  for a in subsets(2, k) for b in subsets(2, 2-k)]
        assert gcd(*values) == h > 0
        print("successive", v, "increments", (k, 2-k), "index", h)
    for b in range(2, 65):
        for k in range(1, b):
            assert comb(b, k) * k**k * (b-k)**(b-k) < b**b
    print("strict binomial saving", sum(range(1, 64)))


def ordered_allocations():
    # All half-integral selections on three flags. Enumerate the tails and
    # compare feasibility with actual basis domination, allowing lower scores.
    n = 0
    for order in product([0, 1], repeat=3):
        frames = [eye(2)[:, [i, 1-i]] for i in order]
        A = Mat.hstack(*frames)
        feasible = [I for I in subsets(6, 2) if A[:, I].det()]
        def count(I, t):
            return sum(j % 2 < t[j // 2] for j in I)
        tails = {t: A[:, [j for j in range(6) if j % 2 < t[j // 2]]].rank()
                 for t in product(range(3), repeat=3)}
        for I in subsets(6, 2):
            ok = all(count(I, t) <= r for t, r in tails.items())
            lifted = any(all(count(I, t) <= count(J, t) for t in tails)
                         for J in feasible)
            assert ok == lifted
            n += int(ok and I not in feasible)
    print("ordered allocations", 8 * 15, "requiring redistribution", n)


def scalar_tests():
    # Ambient two-dimensional lattices in Hermite coordinates. Saturate every
    # line in ambient coordinates, then test the two projected deficiencies.
    n = 0
    for power in range(5):
        d = 2**power
        for offset in range(d):
            for e in [1, 2, 4, 8]:
                L = Mat([[d, offset], [0, e]])
                inverse = L.adjugate()
                for a in [2, 4, 6, 10, 12, -2]:
                    def primitive(x):
                        y = inverse * Mat(x)
                        return y / gcd(*y)
                    U, V, D, R = [primitive(x) for x in
                                  [(1, 0), (0, 1), (1, 1), (1, a)]]
                    assert sum(int(x.row_join(y).det() % 2 == 0)
                               for x, y in [(D, V), (R, U)]) >= 1
                    n += 1
    print("scalar obstructions at 2", n)


def seven():
    T = Mat([[0, -1], [1, 1]])
    assert T*T - T + eye(2) == zeros(2)
    I, Z = eye(2), zeros(2)
    U, V = I.col_join(Z), Z.col_join(I)
    D, R = I.col_join(I), I.col_join(T)
    for X, Y in combinations([U, V, D, R], 2):
        assert abs(X.row_join(Y).det()) == 1
    frames = [diag(eye(4), R.row_join(V)),
              Mat.vstack(zeros(4), V.row_join(U)).row_join(eye(4).col_join(zeros(4))),
              Mat.vstack(D.row_join(V), D.row_join(V)).row_join(zeros(4).col_join(eye(4)))]
    for F in frames:
        assert abs(F.det()) == 1
    # Dynamic cofactor expansion along the first selected row.
    n = 0
    for F in frames:
        det = {((), ()): 1}
        for k in range(1, 9):
            for a, b in product(subsets(8, k), repeat=2):
                v = sum((-1)**i * int(F[a[0], j]) * det[a[1:], b[:i]+b[i+1:]]
                        for i, j in enumerate(b) if F[a[0], j])
                assert abs(v) <= 1
                det[a, b] = v
                n += 1
        assert det[tuple(range(8)), tuple(range(8))] == F.det()
    print("unit pairs", 6, "unimodular-frame minors", n)

    # Work in the quadratic field with exact conjugation.
    z = (1 + sp.I*sp.sqrt(3))/2
    P = -(1+sp.conjugate(z))/3
    H = Mat([[1, P], [sp.conjugate(P), 1]]) * sp.sqrt(6)/2
    G = Mat([[2, -1], [-1, 2]]) / sp.sqrt(3)
    B = Mat([[0, -1], [1, -1]])
    C = Mat([[0, 1], [z, 0]])
    S = Mat([[0, 1], [1, 0]])
    def clean(A):
        return A.applyfunc(lambda x: sp.simplify(sp.expand_complex(x)))
    assert sp.simplify(H.det()) == 1
    for W in [B, C, z*eye(2)]:
        assert clean(W.H*H*W - H) == zeros(2)
    assert B.T*G*B == S.T*G*S == G
    assert Mat.hstack(*(A.reshape(4, 1) for A in [eye(2), B, S, B*S])).rank() == 4
    lines = [Mat(v) for v in [(1, 0), (0, 1), (1, 1), (1, z)]]
    for a, b, c in permutations(lines, 3):
        A = a.row_join(b)
        x, y = clean(A.inv() * c)
        assert clean(diag(x, y).H * diag(x, y)) == eye(2)
        J = A * diag(x, y)
        assert clean(J.H * H * J) in [clean(H), clean(H.conjugate())]
    alpha = 3/sp.sqrt(8)
    assert clean(H.applyfunc(sp.re) - alpha*G) == zeros(2)
    assert clean(G*H.inv()*G - H.conjugate()) == zeros(2)
    print("ordered metric triples", 24, "Hermitian isometries", 3)
    # Strict inequalities by rational series, without approximating logarithms.
    # (1/4) log(3/sqrt(8)) < 0.015 iff 9/8 < exp(0.12).
    assert Fraction(9,8) < 1 + Fraction(12,100) + Fraction(12,100)**2/2
    log2lo = sum(2 * Fraction(1, 3)**(2*k+1)/(2*k+1) for k in range(5))
    elo = sum(Fraction(1, sp.factorial(k)) for k in range(8))
    assert log2lo - 1/(2*elo) > Fraction(509,1000)
    print("height increase < 0.015; injection margin > 0.509")


def tower():
    # Integral images of h_j under multiplication by 2, by multiplying two
    # copies of the generating series. No diagonalization or ghost input.
    def partitions(n, top):
        if not n:
            yield ()
        for k in range(min(n, top), 0, -1):
            for rest in partitions(n-k, k):
                yield (k,) + rest

    for d in range(1, 5):
        h = (1,) + sp.symbols("h1:"+str(d+1))
        twice = [sum(h[i]*h[k-i] for i in range(k+1)) for k in range(d+1)]
        rows = list(partitions(d, d))
        cols = [(a, b) for j in range(d+1) for a in partitions(j, j)
                for b in partitions(d-j, d-j)]
        polys = [sp.Poly(sp.prod(twice[i] for i in a)*sp.prod(h[i] for i in b),
                         *h[1:]) for a, b in cols]
        A = Mat([[f.coeff_monomial(sp.prod(h[i] for i in part))
                  for f in polys] for part in rows])
        n = len(rows)
        assert A.rank() == n
        det = {((), ()): 1}
        minors = []
        for k in range(1, n+1):
            for r, c in product(subsets(n, k), subsets(len(cols), k)):
                v = sum((-1)**i * int(A[r[0], j]) * det.get((r[1:], c[:i]+c[i+1:]), 0)
                        for i, j in enumerate(c) if A[r[0], j])
                if v:
                    det[r, c] = v
                    l = sum(len(cols[i][0]) for i in c)
                    m = sum(len(cols[i][1]) for i in c)
                    excess = sum(len(rows[i]) for i in r) - l - m
                    assert excess >= 0
                    minors.append((k, l, m, excess, v))
        def evaluate(p, a, b, R):
            out = [0]+[-10**6]*n
            for k, l, m, e, v in minors:
                out[k] = max(out[k], l*a + m*b - e*R - val(v, p))
            return out
        if d == 2:
            assert evaluate(2, 1, 0, 0)[-1] == 1
        for p, a, b in product((2, 3, 5), (1, -3, 4), (0, -2)):
            out = evaluate(p, a, b, 8*n*d+1)
            s = max(a-val(2, p), b)
            assert [v-u for u, v in zip(out, out[1:])] == sorted(
                (len(row)*s for row in rows), reverse=True)
        print("Witt weight", d, "shape", A.shape, "nonzero minors", len(minors),
              "scored lists", 18)


if __name__ == "__main__":
    prefix_tests()
    stages()
    ordered_allocations()
    scalar_tests()
    seven()
    tower()
