"""Exact path checks for CP-116. Python 3.12.16 and SymPy 1.14.0."""
from collections import Counter
from functools import lru_cache
from itertools import product, permutations
from math import comb, gcd, prod
from random import Random

from sympy import Matrix, ZZ, eye, zeros, kronecker_product as kron
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.matrices.normalforms import smith_normal_decomp

COLORS = (1, 2, 4)
std = {1: Matrix([1, 0]), 2: Matrix([0, 1]), 4: Matrix([1, 1])}


@lru_cache(None)
def flat(n, c, t):
    """First t word layers on color c. High vectors and an integral completion."""
    if not t:
        return zeros(2**n, 0)
    a, b = std[c], std[1 if c == 2 else 2]
    return Matrix.hstack(*(kron(*[b if j else a for j in word])
                           for word in product((0, 1), repeat=n) if sum(word) < t))


def tail(n, t):
    return sum(comb(n, j) for j in range(t))


@lru_cache(None)
def cells(n, ts):
    """Return all line counts and plane multiplicity using CP114-G (2)."""
    b = 2**n
    size = {c: tail(n, t) for c, t in zip(COLORS, ts)}
    small, mid, large = sorted(ts)
    if mid+large <= n+1:
        planes = tail(n, sum(ts)-n-1)
    elif small+mid >= n+1:
        planes = tail(n, 2*n+2-sum(ts))
    else:
        planes = min(tail(n, small), b-tail(n, large))
    pair = {a|c: max(size[a]+size[c]-b, 0) for a, c in permutations(COLORS, 2)}
    # Total dimension and single, pair counts determine all masks given
    # the triple intersection. Use the high dual formula for that intersection.
    triple = sum(size.values())-2*b+planes if small+mid >= n+1 else 0
    line = {7: triple}
    for ac in pair:
        line[ac] = pair[ac]-triple
    for c in COLORS:
        line[c] = size[c]-planes-sum(line[a] for a in line if a & c)
    line[0] = b-2*planes-sum(line.values())
    assert min(*line.values(), planes) >= 0
    return tuple(line[i] for i in range(8)), planes


def simulate(n, path):
    """Glue one packet by matching masks. Record marks at every vertex."""
    b = 2**n
    lines = {i: [] for i in range(8)}
    lines[0] = [eye(b)[:, j] for j in range(b)]
    planes, vertices, ts = [], [], [0]*3
    switches = 0

    def snapshot():
        counts, expected = cells(n, tuple(ts))
        assert tuple(map(len, lines.values())) == counts and len(planes) == expected
        result = {}
        for c in COLORS:
            vectors = [v for a in lines if a & c for v in lines[a]]
            vectors += [p[c] for p in planes]
            result[c] = Matrix.hstack(zeros(b, 0), *vectors)
        return result

    vertices.append(snapshot())
    for c in path:
        ts[COLORS.index(c)] += 1
        counts, expected = cells(n, tuple(ts))
        y, z = [a for a in COLORS if a != c]
        while len(planes) < expected:
            a, d = lines[y].pop(), lines[z].pop()
            planes.append({y: a, z: d, c: a+d, 0: c})
        while len(planes) > expected:
            p = planes.pop()
            switches += int(p[0] != c)
            for i in (y, z):
                lines[c|i].append(p[i])
        for a in range(8):
            if not (a & c):
                assert len(lines[a]) >= counts[a]
                while len(lines[a]) > counts[a]:
                    lines[a|c].append(lines[a].pop())
        vertices.append(snapshot())
    return vertices, switches


def elementary_profile(M):
    if not M.rows or not M.cols:
        return ()
    return tuple(abs(int(a)) for a in smith_normal_form(M, domain=ZZ).diagonal() if a)


def quotient_basis(M):
    """Unimodular target frame, retaining the quotient by the rational span."""
    if not M.rows or not M.cols:
        return eye(M.rows)
    D, S, T = smith_normal_decomp(M.to_DM().convert_to(ZZ))
    assert S*M.to_DM().convert_to(ZZ)*T == D
    r = sum(bool(a) for a in D.to_Matrix().diagonal())
    return S.to_Matrix()[r:, :]


def cost(path, sizes, B, sim):
    """Compute each actual successive Smith list by incremental saturation."""
    b = prod(2**n for n in sizes)
    ctr = Counter()
    ans, seen = [], Counter()
    Q = eye(B.rows*b)
    for f, c in path:
        ctr[f, c] += 1
        seen[f] += 1
        if f == -1:
            U, cols = eye(b), [B.cols-1]
        else:
            F = (sim[f][seen[f]][c] if sim else flat(sizes[f], c, ctr[f, c]))
            U = kron(*[F if i == f else eye(2**n) for i, n in enumerate(sizes)])
            col = 3*f+COLORS.index(c)
            cols = [col]+([B.cols-2] if col == 0 else [])
        D = Q*kron(B[:, cols], U)
        ans.append(elementary_profile(D))
        Q = quotient_basis(D)*Q
    assert not Q.rows
    return ans


def fourth_cut():
    from fractions import Fraction as F
    from math import isqrt, perm

    assert F(2, 3)+34 < F(76, 2) and 2*577 < 34**2
    for lo, hi, low, high in [(249, 325, 101, 185), (50, 92, 13, 59)]:
        for m in range(lo, hi+1):
            assert 3*sum(comb(m, i) for i in range(low, high+1, 2)) > 2**m
    assert min(F(comb(m, 3), 2**m) for m in range(6, 30))/(18*32) > F(1, 2**27)
    # Construct (5) with columns in order of the two alternating copies,
    # then the four orbit sums. Verify simultaneous splitting modulo 2.
    e, f = std[1], std[2]
    alt = kron(e, f)-kron(f, e)
    copies = Matrix.hstack(kron(alt, e), kron(alt, f), kron(e, alt), kron(f, alt))
    sym = zeros(8, 4)
    for i in range(8):
        sym[i, i.bit_count()] = 1
    iso = copies.row_join(sym)
    assert iso.det() % 2
    for g in (eye(2), Matrix([[0, 1], [1, 0]]), Matrix([[1, 0], [1, 1]])):
        change = Matrix.diag(g, g, kron(g, g))
        assert not any(int(x) % 2 for x in kron(g, g, g)*iso-iso*change)
    count = 0
    for d in range(1, 34, 2):
        m = d//2
        for i, j in product(range(m+1), repeat=2):
            a = sum((-1)**k*comb(d, k)*perm(k, i)*perm(d-k, j) for k in range(m+1))
            assert a*(d-i-j) == (-1)**m*d*comb(d-1, m)*perm(m, i)*perm(d-m-1, j)
            count += 1
    print(f"fourth cut: {count} moment identities, binary cube splitting and probability bounds")
    out = []
    for n in (3, 5, 7):
        # Use the first-axis monomials directly. Avoid square-root ties.
        small = [i for i in range(2**n) if n-2*i.bit_count() > isqrt(n)]
        # The bottom dual word indexed by t requires its t positions
        # to be on the first axis, so they must avoid the low set.
        def entry(s, t):
            if s & t:
                return 0
            h = s.bit_count()
            return (-1)**(n//2)*comb(n-h-t.bit_count()-1, n//2-h)
        M = Matrix([[entry(s, t) for t in small] for s in small])
        if n <= 7:
            direct = Matrix([[sum((-1)**k.bit_count() for k in range(2**n)
                              if k & s == s and not k & t and k.bit_count() <= n//2)
                              for t in small] for s in small])
            assert M == direct
        D = elementary_profile(M)
        assert len(D) == len(small)
        out.append((n, len(D), sum(d % 2 == 0 for d in D)))
    assert out[0] == (3, 1, 1)
    print("strict cuts (length, rational rank, binary nullity)", out)


def large_prime():
    # Check single-scale character arithmetic. Decompose the integer
    # character by highest weight, using signed Weyl lengths (2).
    from fractions import Fraction as F
    for p in (101, 103, 107, 127):
        L = p
        w0 = 2*L+1
        w1 = 2*((21*L+19)//20)+1
        if w1-2 >= F(21*L, 10):
            w1 -= 2
        n = 2*(L**2//18)+1
        a = {w: comb(n, (n-w)//2) for w in range(1, n+1, 2)}
        assert 4*a[w1] < a[w0] and 29**2*n <= 100*L*L <= 31**2*n
        weyl = {w+1: a[w]-a.get(w+2, 0) for w in a}
        mass = selected = kernel = 0
        for v in range(n+1, 0, -2):
            mult = weyl[v]
            assert mult >= 0
            M, r = (v-v%p, v%p) if v >= p else (v, 0)
            signs = (-r, r) if r else (0,)
            for s in signs:
                weyl[M+s] -= mult
            dim = M*len(signs)
            mass += dim*mult
            if M == 2*L and 8*r < L:
                selected += dim*mult
                weights = [x+s for x in range(1-L, L, 2) for s in signs]
                high = sum((x+L)**2 > 16*n and x+L > 0 for x in weights)
                tail = sum(abs(x) >= L for x in weights)
                assert 20*(high-tail) >= dim
                kernel += (high-tail)*mult
            else:
                def copies(w):
                    return sum(abs(w-s) < M for s in signs)
                assert copies(w0) <= 2*copies(w1)
        assert not any(weyl.values()) and mass == 2**n
        assert selected >= L*a[w0] and 20*kernel >= selected
        print(f"p={p}, n={n}: character check, kernel lower bound per 10^12 = "
              f"{kernel*10**12//mass} (rounded down)")


def main():
    large_prime()
    fourth_cut()
    for k in range(1, 101):
        a, b = map(int, (Matrix([[2, -1], [1, 2]])**k)[:, 0])
        assert gcd(a, b) == 1 and a*a+b*b == 5**k
    print("100 primitive opposite pairs with determinant 5^k")
    for n in (1, 2, 3, 4):
        count = 0
        for ts in product(range(n+2), repeat=3):
            line, planes = cells(n, ts)
            A, B, C = [flat(n, c, t) for c, t in zip(COLORS, ts)]
            assert elementary_profile(A.row_join(B).row_join(C)) == (1,)*(2**n-line[0])
            assert (zeros(2**n, C.cols).row_join(B).row_join(-A)
                    .col_join(C.row_join(zeros(2**n, B.cols)).row_join(-A))).rank() == (
                        A.cols+B.cols+C.cols-line[7])
            count += 1
        print(f"n={n}  {count} flat triples: unit sum pivots and rational intersections")
    rng = Random(116)
    for sizes, tests in [((2,), 24), ((3,), 10), ((2, 1), 16)]:
        switches = nontrivial = steps = 0
        for _ in range(tests):
            path = [(i, c) for i, n in enumerate(sizes) for c in COLORS
                    for _ in range(n+1)]+[(-1, 0)]
            rng.shuffle(path)
            sim = []
            for i, n in enumerate(sizes):
                model, k = simulate(n, [c for f, c in path if i == f])
                switches += k
                sim.append(model)
            B = Matrix(2, 3*len(sizes)+2, lambda i, j: rng.randint(-4, 4))
            assert B.rank() == B.rows
            x, y = [cost(path, sizes, B, model) for model in (None, sim)]
            assert x == y
            steps += len(x)
            nontrivial += sum(any(d > 1 for d in e) for e in x)
        print(f"{sizes}  {tests} orders, {steps} matching Smith lists, "
              f"{nontrivial} nontrivial, {switches} changes of exiting color")
        assert switches and nontrivial


if __name__ == "__main__":
    main()
