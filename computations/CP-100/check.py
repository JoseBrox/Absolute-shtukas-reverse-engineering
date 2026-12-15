"""CP-100 certificates and finite diagnostics. Python 3.12, standard library."""
from fractions import Fraction as Q
from itertools import product, permutations
from math import comb, factorial
from pathlib import Path
from random import Random
import json
import runpy

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

# Reuse CP-099's integer log bounds and Machin intervals.
cp = runpy.run_path(str(Path(__file__).resolve().parents[1] / "CP-099" / "check.py"))


def degree_endpoint(b, a):
    m = b*a
    # sqrt(m) asin(1/sqrt(m)), with nonnegative coefficients at most one.
    low = sum(Q(comb(2*n, n), (2*n+1)*(4*m)**n) for n in range(12))
    high = low+Q(1, (m-1)*m**11)
    e0 = sum(Q(1, factorial(n)) for n in range(30))
    e1 = e0+Q(2, factorial(30))
    l2, u2, l4, u4 = [Q(cp[k], cp["P"]) for k in ("L2", "U2", "L43", "U43")]
    # Compare b log(4/3) asin(1/sqrt(m)) to 4 pi (2 log 2 - 1/(2e)).
    rhs0 = 4*cp["pi0"]*(2*l2-1/(2*e0))
    rhs1 = 4*cp["pi1"]*(2*u2-1/(2*e1))
    assert 0 < rhs0 < rhs1
    lo = (b*low*l4)**2-m*rhs1**2
    hi = (b*high*u4)**2-m*rhs0**2
    assert lo > 0 or hi < 0
    return dict(blocks=b, profile_factor=a, works=hi < 0)


def weights():
    rows = []
    for b in range(1, 7):
        a = s = 0
        for j in range((b+1)//2):
            a += comb(b, j)
            s += (b-2*j)*comb(b, j)
            d = 2**b
            ok = 2**s*a**a*(d-a)**(d-a) <= d**d
            assert ok == ((b, j) != (6, 2))
            rows.append(ok)
    return dict(knots=len(rows), first_failure=[6, 2])


def span(rows, p):
    piv = {}
    for orig in rows:
        v = list(orig)
        for i in sorted(piv):
            if v[i]:
                v = [(x-v[i]*y) % p for x, y in zip(v, piv[i])]
        j = next((i for i, x in enumerate(v) if x % p), None)
        if j is None:
            continue
        v = [x*pow(v[j], -1, p) % p for x in v]
        for i in list(piv):
            if piv[i][j]:
                piv[i] = [(x-piv[i][j]*y) % p for x, y in zip(piv[i], v)]
        piv[j] = v
    return [piv[i] for i in sorted(piv)]


def perp(U, n, p):
    A = span(U, p)
    piv = {next(i for i, a in enumerate(row) if a): row for row in A}
    return [[(-piv[i][j]) % p if i in piv else int(i == j) for i in range(n)]
            for j in range(n) if j not in piv]


def meet(U, V, n, p):
    return span(perp(perp(U, n, p)+perp(V, n, p), n, p), p)


def exterior(p):
    # Multiplication on the left by each label in the exterior algebra.
    out = {}
    for v in range(1, 8):
        rows = []
        for x in range(8):
            w = [0]*8
            for z in (1, 2, 4):
                if z & v and not z & x:
                    w[x | z] = (-1)**((x & (z-1)).bit_count()) % p
            rows.append(w)
        out[v] = span(rows, p)
    return out


def fano(U, n, p):
    inter = {(i, j): meet(U[i], U[j], n, p) for i, j in permutations(U, 2)}
    union = {(i, j): span(U[i]+U[j], p) for i, j in permutations(U, 2)}
    delta = eta = zeta = 0
    for i, j, k in permutations(U, 3):
        if i ^ j == k:
            delta = max(delta, len(span(union[i, j]+U[k], p))-len(union[i, j]))
            eta = max(eta, len(inter[i, j])-len(meet(inter[i, j], U[k], n, p)))
        else:
            a = len(U[i])+len(union[j, k])-len(span(U[i]+union[j, k], p))
            zeta = max(zeta, a-len(span(inter[i, j]+inter[i, k], p)))
    left = len(span(U[7]+union[2, 4], p))-len(union[2, 4])
    if p != 2:
        assert left <= 9*delta+2*eta+2*zeta
    return [left, delta, eta, zeta]


def test_fano():
    ex = {p: fano(exterior(p), 8, p) for p in (2, 3, 5)}
    assert ex[2] == [1, 0, 0, 0] and ex[3] == ex[5] == [1, 1, 1, 0]
    rng = Random(100)
    for i in range(40):
        p = (3, 5)[i % 2]
        n = 3+i % 6
        U = {j: span([[rng.randrange(p) for _ in range(n)]
                     for _ in range(rng.randrange(n+1))], p) for j in range(1, 8)}
        fano(U, n, p)
    return dict(exterior_dimensions=ex, random_diagrams=40)


def test_jets():
    # N=8. Two origin strips of threshold 2 intersect in the polynomial
    # model at X^3 Y^3 times <degree 2>. A has first-order jets at (2/5,3/5).
    X, Y = Q(2, 5), Q(3, 5)
    mono = [(i, j) for i, j in product(range(8), repeat=2) if i+j < 8]
    keep = [(i, j) for i, j in mono if i > 2 and j > 2 and i+j < 8]
    assert len(keep) == 3
    rows = [[comb(i, a)*comb(j, b)*X**(i-a)*Y**(j-b) for i, j in keep]
            for a, b in ((0, 0), (1, 0), (0, 1))]
    a, b, c = rows
    det = abs(sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3])
                  for i in range(3)))
    assert det == X**9*Y**9 and (det*5**18) % (2**3*3**3) == 0
    checked = 0
    for p in (521, 523, 541):
        for x, y in product(range(-2, 3), repeat=2):
            u, v = 2*pow(5, -1, p)+p*x, 3*pow(5, -1, p)+p*y
            M = [[comb(i, a)*comb(j, b)*pow(u, i-a, p)*pow(v, j-b, p) % p
                  for i, j in keep] for a, b in ((0, 0), (1, 0), (0, 1))]
            assert len(span(M, p)) == 3
            checked += 1
    return dict(two_factor_jet_determinant=str(det), reductions=checked)


def test_null(p):
    # Nonlinear relation Z-X^2-Y, toy k=3. Compute the bounded spaces,
    # including multiplier cuts. This tests the algebra only.
    def mon(i=0, j=0, k=0):
        return {(i, j, k): 1}

    def mul(a, b):
        out = {}
        for x, u in a.items():
            for y, v in b.items():
                z = tuple(i+j for i, j in zip(x, y))
                out[z] = (out.get(z, 0)+u*v) % p
        return {k: v for k, v in out.items() if v}

    rho = {(0, 0, 1): 1, (2, 0, 0): -1, (0, 1, 0): -1}
    R = [rho, mul(rho, rho), mul(mul(rho, rho), rho)]
    small = [v for v in product(range(4), repeat=3) if sum(v) <= 3]
    mult = [mon(*v) for v in small]
    old = []
    dims = []
    for cut in (2, 3):
        terms = [[mul(m, a) for m in mult for a in [f]+R+old]
                 for f in (mon(2), mon(0, 2))]
        allowed = [mon(*v) for v in small if v[0]+v[1]+2*v[2] <= cut]
        basis = sorted(set().union(*sum(terms, allowed)))
        def vec(a):
            return [a.get(v, 0) % p for v in basis]
        new = [vec(a) for a in allowed]
        for term in terms:
            new = meet(new, [vec(a) for a in term], len(basis), p)
        V = span(new+[vec(a) for a in old], p)
        old = [{b: x for b, x in zip(basis, v) if x} for v in V]
        for a in old:
            # Exact polynomial substitution Z=S^2+T.
            image = {}
            for (i, j, k), u in a.items():
                for h in range(k+1):
                    ij = i+2*h, j+k-h
                    image[ij] = (image.get(ij, 0)+comb(k, h)*u) % p
            assert not any(image.values())
        dims.append(len(old))
    assert dims == [1, 3]
    return dims


def admissible_family():
    # k=N=8, c=2, E=16, q=5. J=6m, y=(2^m,3^m), e=(m,m).
    # w=theta=1/8, g=(3,1/8), gamma=1/4, P1=Y-order>2, P2=0.
    k = 8
    R = 2*k*comb(2+k-1, 2)
    Q0 = 32*k*16*R**2
    m = Q0
    # e log 5 <= 9m/4 and 2m log 3 <= 9m/4. Use rational exp lower bound.
    assert sum(Q(9, 4)**j/factorial(j) for j in range(10)) > 9
    # mu1=(log 2)/2 > 1/4+u via log 2 > 2/3.
    assert Q(cp["L2"], cp["P"])/2 > Q(1, 4)+Q(8*R**2, k*Q0)
    ambient = [(i, j) for i in range(k) for j in range(k-i)]
    P1 = {(i, j) for i, j in ambient if j > 2}
    P2 = set()
    K = ({(i, j) for i, j in ambient if i+j < 4}
         & (P1 | {(i, j) for i, j in ambient if i > 25})
         & (P2 | {(i, j) for i, j in ambient if j > 2}))
    assert K == {(0, 3)}
    for p in (521, 523, 541):
        x, y = [pow(z*pow(5, -1, p), m, p) for z in (2, 3)]
        def rank(S):
            return len(span([[comb(i, a)*comb(j, b)*pow(x, i-a, p)*pow(y, j-b, p) % p
                              for a, b in ((0, 0), (1, 0), (0, 1))]
                             for i, j in S], p))
        assert [rank(S) for S in (K, P1, P2)] == [1, 3, 0]
    return dict(m=m, ranks=[1, 3, 0], factor_jet_ranks=[0, 0])


def witt_translation(p):
    # One shallow X and one deep variable with digits Y,Z.
    # Columns are monomials of normalized degree < 2, scaled by p.
    # Translate (Y,Z) by (2,1) under actual length-two Witt addition.
    mono = [(i, j, k) for i, j, k in product(range(2), range(2*p), range(2))
            if p*(i+k)+j < 2*p]
    def image(a):
        i, j, k = a
        co = {}
        for r in range(j+1):
            v = comb(j, r)*2**(j-r)
            if k:
                terms = [(0, 1, 1), (0, 0, 1)]+[(s, 0, -comb(p, s)//p*2**(p-s))
                                                for s in range(1, p)]
            else:
                terms = [(0, 0, 1)]
            for s, t, z in terms:
                u = i, r+s, t
                assert u in mono
                co[u] = (co.get(u, 0)+v*z) % p
        return [co.get(b, 0) for b in mono]
    mat = [image(a) for a in mono]
    n = len(mono)
    assert len(span(mat, p)) == n
    # K in polynomial coordinates is the sum of an origin strip X>0
    # with a jet at the common deep center, intersected with a cut.
    def high(min_order):
        return perp([list(col) for b, col in zip(mono, zip(*mat))
                     if b[1]+p*b[2] <= min_order], n, p)
    def coords(predicate):
        return [[int(a == b) for b in mono] for a in mono if predicate(*a)]
    tests = 0
    for s, t in product((0, p-1, p), (p, p+2, 2*p)):
        W = meet(high(s)+coords(lambda i, j, k: i > 0),
                 coords(lambda i, j, k: p*i+j+p*k < t), n, p)
        A = high(p)
        directed = len(span(A+W, p))-len(A)
        split = sum((i > 0 or j+p*k > s) and p*i+j+p*k < t and j+p*k <= p
                    for i, j, k in mono)
        assert directed == split
        tests += 1
    return tests


def main():
    endpoints = [degree_endpoint(b, a) for a, b in
                 ((1, 2758), (1, 2759), (2, 5516), (2, 5517))]
    assert [row["works"] for row in endpoints] == [True, False, True, False]
    print(json.dumps(dict(degree=endpoints, weights=weights(), fano=test_fano(),
                          jets=test_jets(), admissible=admissible_family(),
                          common_center={p: witt_translation(p) for p in (3, 5, 7)},
                          stages={p: test_null(p) for p in (5, 7, 11)}),
                     indent=2))


if __name__ == "__main__":
    main()
