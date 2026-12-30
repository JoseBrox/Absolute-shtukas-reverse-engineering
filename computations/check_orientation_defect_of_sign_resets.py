#!/usr/bin/env python3
"""Exact replay for research/intrinsic-comparison/orientation-defect-of-sign-resets.md.

This is a test of written proofs, not a proof. Integer arithmetic only.

Provenance. Adapted from the frozen test `signreset_test.py` of the preregistration
`PREREG_SIGNRESET.md` (sha256 9bd953bf82d237da6b280fc12f6aeaf3a7dc1661dbd273f4e37dd762ddd03a76) and its
two dated addenda; those files and the original result are kept unchanged in
`orientation-defect-of-sign-resets/` beside this script. Changes from the frozen test, none of
which touches the random stream, the cases or the predictions:
  * the brute-force S5 count uses numpy.unique (compiled) instead of a Python set of tuples;
  * the two negative controls on non-primitive lattices are computed explicitly (they were
    added after the original run; see RESULT_SIGNRESET.md);
  * a section `upstream_row` applies the criteria to the explicit mixed row of
    sixteen-letter-controlled-cycle-obstruction.md (rank r = 1..4 after a basis of J);
  * the exit status is non-zero if any check fails.

Inputs. Seed 20261229 (lattices) and Random(1) (S3 subset sample, addendum 1). 400 primitive
lattices L = image of A in Z^n, 3 <= n <= 7: 200 dense, 200 block sums; all 2^n sign choices D.
Checks, with P the projection on the coordinates N where D = -1 and Pbar : L -> Z^n/L:
  S1 Smith([A | DA]) = (1^m, 2 Smith(Pbar));
  S2 DL = L  <=>  Pbar = 0  <=>  N is a union of connected components of the row matroid;
  S3 equal Gram matrix, equal Smith form, A = DA mod 2, and pi_S(DL) = Z^S whenever
     pi_S(L) = Z^S (six sampled S per D, addendum 1);
  S4 circuit rows n = 3..6;
  S5 |image of [A | DA] mod 2^d| = 2^l, l = (m+k)d - sum min(d, 1 + v_2(s_i)), d = 1, 2, 3,
     by enumeration when m <= 2 and n <= 5.
Pbar is computed by an independent integer row reduction; Smith forms by FLINT, validated
against sympy on 200 random matrices.

Versions used for the recorded output: Python 3.14.4, python-flint 0.9.0, numpy 2.6.0,
sympy 1.14.0. Run: python3 check_orientation_defect_of_sign_resets.py [output.json]
Limits: random small lattices (n <= 7, entries from short unimodular walks); S3 projections
sampled; S5 only for m <= 2, n <= 5, d <= 3. Finite tests cannot replace the proofs.
"""
import itertools, json, random, sys
from fractions import Fraction
import numpy as np
import flint
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form

random.seed(20261229)
rs = random.Random(1)


def snf_diag(M):
    """Nonzero invariant factors of an integer matrix (FLINT)."""
    M = [list(map(int, r)) for r in M]
    if not M or not M[0]:
        return []
    S = flint.fmpz_mat(M).snf()
    return [abs(int(S[i, i])) for i in range(min(S.nrows(), S.ncols())) if S[i, i] != 0]


def hnf_U(A, n, m):
    """Unimodular U (n x n) with U A = [H; 0], by integer row reduction; returns U, rank."""
    A = [list(r) for r in A]; U = [[int(i == j) for j in range(n)] for i in range(n)]; r = 0
    for c in range(m):
        while True:
            nz = [i for i in range(r, n) if A[i][c]]
            if len(nz) <= 1:
                break
            p = min(nz, key=lambda i: abs(A[i][c]))
            for i in nz:
                if i != p:
                    q = A[i][c] // A[p][c]
                    A[i] = [a - q * b for a, b in zip(A[i], A[p])]; U[i] = [a - q * b for a, b in zip(U[i], U[p])]
        nz = [i for i in range(r, n) if A[i][c]]
        if nz:
            A[r], A[nz[0]] = A[nz[0]], A[r]; U[r], U[nz[0]] = U[nz[0]], U[r]; r += 1
    return U, r


def matmul(X, Y):
    return [[sum(a * b for a, b in zip(row, col)) for col in zip(*Y)] for row in X]


def rand_unimod(n):
    M = [[int(i == j) for j in range(n)] for i in range(n)]
    for _ in range(4 * n):
        i, j = random.sample(range(n), 2); q = random.choice([-2, -1, 1, 2])
        if random.random() < .5:
            M[i] = [a + q * b for a, b in zip(M[i], M[j])]
        else:
            for row in M:
                row[i] += q * row[j]
    return M


def dense(n):
    m = random.randint(1, n - 1); M = rand_unimod(n); return [row[:m] for row in M], m


def blocks(n):
    parts = []; left = n
    for _ in range(random.choice([2, 3]) - 1):
        if left < 3:
            break
        k = random.randint(1, left - 2) if left > 2 else 1; parts.append(k); left -= k
    parts.append(left); rows = []; blks = []
    for k in parts:
        if k == 1:
            blks.append(([[1]], 1) if random.random() < .6 else ([[]], 0))   # coloop or zero coordinate
        else:
            blks.append(dense(k))
    mtot = sum(b[1] for b in blks); off = 0
    for B, mb in blks:
        for r in B:
            rows.append([0] * off + list(r) + [0] * (mtot - off - mb))
        off += mb
    if mtot == 0:
        return dense(n)
    perm = list(range(n)); random.shuffle(perm); return [rows[p] for p in perm], mtot


def solve_comb(M, v):
    """Coefficients c with sum c_i M_i = v over Q, or None (rows of M independent)."""
    k = len(M)
    if k == 0:
        return [] if all(x == 0 for x in v) else None
    m = len(v); aug = [[M[i][j] for i in range(k)] + [v[j]] for j in range(m)]; r = 0
    for c in range(k):
        p = next((i for i in range(r, m) if aug[i][c] != 0), None)
        if p is None:
            return None
        aug[r], aug[p] = aug[p], aug[r]; aug[r] = [x / aug[r][c] for x in aug[r]]
        for i in range(m):
            if i != r and aug[i][c] != 0:
                aug[i] = [a - aug[i][c] * b for a, b in zip(aug[i], aug[r])]
        r += 1
    if any(aug[i][k] != 0 for i in range(k, m)):
        return None
    return [aug[i][k] for i in range(k)]


def components(A, n):
    """Connected components of the row matroid of A over Q, via fundamental circuits."""
    rows = [[Fraction(x) for x in r] for r in A]; coords = {}; B = []
    for e in range(n):
        sol = solve_comb([rows[b] for b in B], rows[e])
        if sol is None:
            B.append(e)
        else:
            coords[e] = {B[i] for i, c in enumerate(sol) if c != 0}
    parent = list(range(n))

    def f(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for e, S in coords.items():
        for b in S:
            parent[f(b)] = f(e)
    comp = {}
    for e in range(n):
        comp.setdefault(f(e), set()).add(e)
    return list(comp.values())


def image_size_mod(J, q, ncols):
    """Number of distinct vectors J x mod q, x in (Z/q)^ncols (exhaustive, numpy)."""
    X = np.indices((q,) * ncols).reshape(ncols, -1).T.astype(np.int64)
    img = X @ np.array(J, dtype=np.int64).T % q             # one image vector per row
    codes = img @ (q ** np.arange(img.shape[1], dtype=np.int64))   # injective base-q code
    return len(np.unique(codes))


res = {"prereg_sha256": "9bd953bf82d237da6b280fc12f6aeaf3a7dc1661dbd273f4e37dd762ddd03a76",
       "cases": 0, "D_tested": 0, "S1_fail": [], "S2_fail": [], "S3_fail": [], "S5_fail": [], "S5_checked": 0,
       "harmless_D": 0, "nontrivial_defect": 0, "max_s": 1, "nonprimitive_rejected": 0}

bad = 0
for _ in range(200):
    R, C = random.randint(1, 5), random.randint(1, 5); M = [[random.randint(-4, 4) for _ in range(C)] for _ in range(R)]
    S = smith_normal_form(sp.Matrix(M), domain=sp.ZZ); d = sorted(abs(int(S[i, i])) for i in range(min(R, C)) if S[i, i] != 0)
    if d != sorted(snf_diag(M)):
        bad += 1
res["snf_vs_sympy_mismatch"] = bad


def one(A, n, m):
    U, r = hnf_U(A, n, m)
    if r != m or any(x != 1 for x in snf_diag(A)):
        res["nonprimitive_rejected"] += 1; return
    uni = [S for k in range(1, min(m, n - 1) + 1) for S in itertools.combinations(range(n), k)
           if snf_diag([A[i] for i in S]) == [1] * k]
    res["cases"] += 1; comps = components(A, n); G = matmul(list(map(list, zip(*A))), A); sA = snf_diag(A)
    for signs in itertools.product([1, -1], repeat=n):
        res["D_tested"] += 1; N = {i for i, s in enumerate(signs) if s < 0}
        DA = [[s * x for x in row] for s, row in zip(signs, A)]
        PA = [[(x if i in N else 0) for x in row] for i, row in enumerate(A)]
        J = [ra + rd for ra, rd in zip(A, DA)]; sJ = sorted(snf_diag(J))
        Pbar = matmul(U, PA)[m:]; s = sorted(snf_diag(Pbar)) if Pbar and m else []
        if sJ != sorted([1] * m + [2 * x for x in s]):
            res["S1_fail"].append({"A": A, "D": signs})
        if s:
            res["nontrivial_defect"] += 1; res["max_s"] = max(res["max_s"], max(s))
        same = len(sJ) == m                     # DL = L, since L is saturated and DL has rank m
        union = all(c <= N or not (c & N) for c in comps)
        if not (same == (len(s) == 0) == union):
            res["S2_fail"].append({"A": A, "D": signs})
        res["harmless_D"] += same
        ok3 = (matmul(list(map(list, zip(*DA))), DA) == G and snf_diag(DA) == sA
               and all((a - b) % 2 == 0 for ra, rd in zip(A, DA) for a, b in zip(ra, rd)))
        for S in (rs.sample(uni, 6) if len(uni) > 6 else uni):
            if snf_diag([DA[i] for i in S]) != [1] * len(S):
                ok3 = False
        if not ok3:
            res["S3_fail"].append({"A": A, "D": signs})
        if m <= 2 and n <= 5:
            for d in (1, 2, 3):
                got = image_size_mod(J, 2 ** d, 2 * m)
                ell = (m + len(s)) * d - sum(min(d, 1 + (x & -x).bit_length() - 1) for x in s)
                res["S5_checked"] += 1
                if got != 2 ** ell:
                    res["S5_fail"].append({"A": A, "D": signs, "d": d, "got": got, "pred": 2 ** ell})


for t in range(400):
    n = random.randint(3, 7); A, m = (dense(n) if t < 200 else blocks(n)); one(A, n, m)

s4 = {}
for n in range(3, 7):
    A = [[int(i == j) for j in range(n - 1)] for i in range(n - 1)] + [[1] * (n - 1)]
    allproj = all(snf_diag([A[i] for i in S]) == [1] * (n - 1) for S in itertools.combinations(range(n), n - 1))
    c = len(components(A, n)); ok = True
    for signs in itertools.product([1, -1], repeat=n):
        J = [ra + [s * x for x in ra] for s, ra in zip(signs, A)]
        want = [1] * (n - 1) if len(set(signs)) == 1 else [1] * (n - 1) + [2]
        ok &= sorted(snf_diag(J)) == want
    s4[n] = {"all_(n-1)_projections_unimodular": allproj, "components": c, "smith_ok": ok}
res["S4"] = s4

# Negative controls on non-primitive lattices (columns of A span L).  Added after the original
# run; they record which equivalence fails without saturation.
A = [[1, 1], [1, -1]]; DA = [[1, 1], [-1, 1]]; J = [a + b for a, b in zip(A, DA)]
ctrl1 = {"DL=L": snf_diag(J) == snf_diag(A),
         "PL_in_L": snf_diag([a + [0, 0] for a in A]) == snf_diag([a + p for a, p in zip(A, [[0, 0], [1, -1]])])}
A = [[1, 0], [1, 4]]; DA = [[1, 0], [-1, -4]]; J = [a + b for a, b in zip(A, DA)]
ctrl2 = {"DL=L": snf_diag(J) == snf_diag(A), "snf_joint": snf_diag(J), "snf_A": snf_diag(A),
         "components": len(components(A, 2))}
res["neg_control"] = {"ctrl1": ctrl1, "ctrl2": ctrl2,
                      "control_bites": ctrl1["DL=L"] and not ctrl1["PL_in_L"] and not ctrl2["DL=L"]
                      and ctrl2["components"] == 2}

# Upstream mixed row: A_+(x, y) = (x, y, x + y) on J + J -> J^3, J = Z^r after a basis of J;
# the reset D = (1, 1, -1) on the three arms.  Coordinates ordered arm by arm.
up = {}
for r in range(1, 5):
    I = [[int(i == j) for j in range(r)] for i in range(r)]; Z = [[0] * r for _ in range(r)]
    A = [I[i] + Z[i] for i in range(r)] + [Z[i] + I[i] for i in range(r)] + [I[i] + I[i] for i in range(r)]
    n, m = 3 * r, 2 * r
    comps = components(A, n)
    arm = lambda a: set(range(a * r, (a + 1) * r))
    arm_harmless = []
    for eps in itertools.product([1, -1], repeat=3):
        N = set().union(*[arm(a) for a in range(3) if eps[a] < 0])
        if all(c <= N or not (c & N) for c in comps):
            arm_harmless.append(eps)
    D = [1] * (2 * r) + [-1] * r
    J = [ra + [d * x for x in ra] for d, ra in zip(D, A)]
    up[r] = {"primitive": snf_diag(A) == [1] * m, "components": sorted(sorted(c) for c in comps),
             "arm_level_harmless": arm_harmless, "arm_level_classes": 8 // len(arm_harmless),
             "coordinate_level_harmless_group_rank": len(comps),
             "coordinate_level_class_group_rank": n - len(comps),
             "smith_joint_reset_third_arm": snf_diag(J),
             "matches_upstream_(1^2r,2^r)": sorted(snf_diag(J)) == [1] * (2 * r) + [2] * r}
res["upstream_row"] = up

# An odd prime in the defect: L = Z (1, 3, 0), reset of the second coordinate.  Expect joint
# Smith (1, 6); the images of L and DL agree modulo 3 and differ modulo 9.
A = [[1], [3], [0]]; DA = [[1], [-3], [0]]; J = [a + b for a, b in zip(A, DA)]
odd = {"smith_joint": snf_diag(J)}
for q in (3, 9):
    odd["joint_image_size_mod_%d" % q] = image_size_mod(J, q, 2)
    odd["L_image_size_mod_%d" % q] = image_size_mod(A, q, 1)
odd["ok"] = (odd["smith_joint"] == [1, 6] and odd["joint_image_size_mod_3"] == odd["L_image_size_mod_3"] == 3
             and odd["joint_image_size_mod_9"] == 27 and odd["L_image_size_mod_9"] == 9)
res["odd_prime_example"] = odd

failures = (len(res["S1_fail"]) + len(res["S2_fail"]) + len(res["S3_fail"]) + len(res["S5_fail"])
            + res["snf_vs_sympy_mismatch"] + (not res["neg_control"]["control_bites"])
            + sum(not (v["all_(n-1)_projections_unimodular"] and v["components"] == 1 and v["smith_ok"]) for v in s4.values())
            + sum(not (v["primitive"] and v["matches_upstream_(1^2r,2^r)"]) for v in up.values())
            + (not odd["ok"]))
res["failures"] = failures
out = sys.argv[1] if len(sys.argv) > 1 else None
if out:
    with open(out, "w") as fh:
        json.dump(res, fh, indent=1, default=str)
print(json.dumps({k: (len(v) if isinstance(v, list) else v) for k, v in res.items() if k != "upstream_row"}, default=str))
for r, v in up.items():
    print("upstream row r=%d:" % r, json.dumps(v))
sys.exit(1 if failures else 0)
