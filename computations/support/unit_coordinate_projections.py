"""Exact finite checks for AP-007.34x8j5.

Run with Python 3 and SymPy, assertions enabled. These examples test the
formulas in the paper. They do not prove the local-to-global theorem.
"""

from itertools import product
from math import isqrt

from sympy import Matrix, Rational, diag, eye, zeros


def squares(n):
    for a in range(isqrt(n) + 1):
        for b in range(isqrt(n - a*a) + 1):
            for c in range(isqrt(n - a*a - b*b) + 1):
                rest = n - a*a - b*b - c*c
                d = isqrt(rest)
                if rest == d*d:
                    return Matrix([[a, -b, -c, -d], [b, a, -d, c],
                                   [c, d, a, -b], [d, -c, b, a]])
    raise AssertionError(n)


def check_projection(D, Y, R):
    assert D.T * Y == Y.T * Y == R
    P = Y * R.inv() * Y.T
    assert P.T == P == P*P
    assert P * D == Y
    assert all(x.is_Integer for x in D)


def check_examples():
    for r in range(1, 13):
        q = 4*((r + 3)//4)
        for a, b, h in [(1, 8, 1), (2, 3, 1), (17, 5, 2)]:
            B = diag(*([squares(a*(b*h*h-a))] * (q//4)))[:, :r]
            D = (h*eye(r)).col_join(zeros(q, r))
            Y = (a*eye(r)).col_join(B)/(b*h)
            check_projection(D, Y, Rational(a, b)*eye(r))
    for a, b in [(1, 8), (2, 3), (3, 1), (12, 7), (15, 11)]:
        C, F = squares(a), squares(b-1)
        A = eye(4).col_join(F)*C.inv()
        D = C.T.col_join(zeros(4))
        K = (-F.T).col_join(eye(4))
        R = Rational(a, b)*eye(4)
        check_projection(D, A*R, R)
        assert A.T * K == zeros(4)
        assert abs(D.row_join(K).det()) == a*a
        assert (K.T*K).det() == b**4
        assert (K.T*K).det() * R.det() == a**4


def check_mod_four():
    for r in range(1, 10):
        n = 2*r + 2
        e = eye(n)
        cols = [e[:, 2*i] + e[:, 2*i+1] for i in range(r-1)]
        cols += [e[:, 0] + (1 if r == 1 else -1)*e[:, 1]
                 + e[:, 2 if r == 1 else 2*r-2]]
        D = Matrix.hstack(*cols)
        R = diag(*([1]*(r-1) + [4]))
        assert D.T*D - R == diag(*([1]*(r-1) + [-1]))
        # One minor is odd, even when the last column reuses the first pair.
        rows = [2*i for i in range(r-1)] + [2 if r == 1 else 2*r-2]
        assert int(D[rows, :].det()) % 2 == 1
        for entry in D:
            assert ((entry + 4)**2 - entry**2) % 8 == 0
    assert all(sum(x*x for x in v) % 8
               for v in product(range(4), repeat=4) if any(x % 2 for x in v))


def dot(v, w, mod):
    return sum(a*b for a, b in zip(v, w)) % mod


def max_isotropic(r, mod):
    """Enumerate all subgroups on which the dot product vanishes."""
    start = frozenset({(0,)*r})
    pool = [v for v in product(range(mod), repeat=r) if not dot(v, v, mod)]
    todo, seen = [start], {start}
    while todo:
        H = todo.pop()
        for v in pool:
            if v in H or any(dot(v, w, mod) for w in H):
                continue
            K = frozenset(tuple((x + j*y) % mod for x, y in zip(w, v))
                          for w in H for j in range(mod))
            if K not in seen:
                todo.append(K)
                seen.add(K)
    return max(map(len, seen))


def check_finite_pairings():
    count = 0
    for p, e, r_max in [(2, 1, 5), (2, 2, 4), (2, 3, 3), (3, 1, 4),
                        (3, 2, 3), (5, 1, 4), (7, 1, 3)]:
        for r in range(1, r_max + 1):
            w = r//2 - int(p % 4 == 3 and r % 4 == 2)
            predicted = p**(r*(e//2) + (e % 2)*w)
            assert max_isotropic(r, p**e) == predicted
            count += 1
    print(count, "finite pairings checked by subgroup enumeration")


if __name__ == "__main__":
    check_examples()
    check_mod_four()
    check_finite_pairings()
    print("36 projections, 5 index examples and 9 residue prescriptions passed.")
