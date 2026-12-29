"""Test of PREREG_SIGNRESET.md (sha256 9bd953bf...). Exact integer arithmetic only.
Note: a first launch was stopped after ~20 min for slowness, before any output was read. Only change: the list of
subsets S with pi_S(L) = Z^S is computed once per lattice instead of once per sign choice. Statements, seed, cases unchanged.
Addendum 2 (before any result): Smith forms by FLINT; my pure-Python routine looped forever on some inputs.
Addendum 1 (written before any result): S3 projection check on a sample of 6 subsets per sign choice."""
import itertools, json, random, math
from fractions import Fraction
import numpy as np
import flint
random.seed(20261229)
rs = random.Random(1)   # separate stream for the S3 subset sample, so the lattices are those of the frozen seed

def snf_diag(M):
    """nonzero invariant factors of an integer matrix, by FLINT (addendum 2)."""
    M = [list(map(int, r)) for r in M]
    if not M or not M[0]: return []
    S = flint.fmpz_mat(M).snf(); return [abs(int(S[i, i])) for i in range(min(S.nrows(), S.ncols())) if S[i, i] != 0]

def hnf_U(A, n, m):
    """unimodular U (n x n) with U A = [H; 0]; returns U."""
    A = [list(r) for r in A]; U = [[int(i == j) for j in range(n)] for i in range(n)]; r = 0
    for c in range(m):
        while True:
            nz = [i for i in range(r, n) if A[i][c]]
            if len(nz) <= 1: break
            p = min(nz, key=lambda i: abs(A[i][c]))
            for i in nz:
                if i != p:
                    q = A[i][c] // A[p][c]
                    A[i] = [a - q * b for a, b in zip(A[i], A[p])]; U[i] = [a - q * b for a, b in zip(U[i], U[p])]
        nz = [i for i in range(r, n) if A[i][c]]
        if nz:
            A[r], A[nz[0]] = A[nz[0]], A[r]; U[r], U[nz[0]] = U[nz[0]], U[r]; r += 1
    return U, r

def matmul(X, Y): return [[sum(a * b for a, b in zip(row, col)) for col in zip(*Y)] for row in X]

def rand_unimod(n):
    M = [[int(i == j) for j in range(n)] for i in range(n)]
    for _ in range(4 * n):
        i, j = random.sample(range(n), 2); q = random.choice([-2, -1, 1, 2])
        if random.random() < .5: M[i] = [a + q * b for a, b in zip(M[i], M[j])]
        else:
            for row in M: row[i] += q * row[j]
    return M

def dense(n):
    m = random.randint(1, n - 1); M = rand_unimod(n); return [row[:m] for row in M], m

def blocks(n):
    parts = []; left = n
    for _ in range(random.choice([2, 3]) - 1):
        if left < 3: break
        k = random.randint(1, left - 2) if left > 2 else 1; parts.append(k); left -= k
    parts.append(left); rows = []; mtot = 0; blks = []
    for k in parts:
        if k == 1:
            blks.append(([[1]], 1) if random.random() < .6 else ([[]], 0))   # coloop or zero coordinate
        else: blks.append(dense(k))
    mtot = sum(b[1] for b in blks); off = 0
    for B, mb in blks:
        for r in B: rows.append([0] * off + list(r) + [0] * (mtot - off - mb))
        off += mb
    if mtot == 0: return dense(n)
    perm = list(range(n)); random.shuffle(perm); return [rows[p] for p in perm], mtot

def components(A, n, m):
    """connected components of the row matroid of A over Q via fundamental circuits."""
    rows = [[Fraction(x) for x in r] for r in A]; basis = []; red = []   # incremental Gaussian elimination
    coords = {}
    B = []
    for e in range(n):
        # express row e in terms of current basis rows (solve), else add to basis
        M = [rows[b] for b in B]
        sol = solve_comb(M, rows[e])
        if sol is None: B.append(e)
        else: coords[e] = {B[i] for i, c in enumerate(sol) if c != 0}
    parent = list(range(n))
    def f(x):
        while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for e, S in coords.items():
        for b in S: parent[f(b)] = f(e)
    comp = {}
    for e in range(n): comp.setdefault(f(e), set()).add(e)
    return list(comp.values())

def solve_comb(M, v):
    """coefficients c with sum c_i M_i = v over Q, or None. M rows independent."""
    k = len(M)
    if k == 0: return [] if all(x == 0 for x in v) else None
    m = len(v); aug = [[M[i][j] for i in range(k)] + [v[j]] for j in range(m)]; piv = []; r = 0
    for c in range(k):
        p = next((i for i in range(r, m) if aug[i][c] != 0), None)
        if p is None: return None
        aug[r], aug[p] = aug[p], aug[r]; aug[r] = [x / aug[r][c] for x in aug[r]]
        for i in range(m):
            if i != r and aug[i][c] != 0: aug[i] = [a - aug[i][c] * b for a, b in zip(aug[i], aug[r])]
        r += 1
    if any(aug[i][k] != 0 for i in range(k, m)): return None
    return [aug[i][k] for i in range(k)]

def rank(M): return len(snf_diag(M)) if M and M[0] else 0

res = {"prereg_sha256": "9bd953bf82d237da6b280fc12f6aeaf3a7dc1661dbd273f4e37dd762ddd03a76",
       "cases": 0, "D_tested": 0, "S1_fail": [], "S2_fail": [], "S3_fail": [], "S5_fail": [], "S5_checked": 0,
       "harmless_D": 0, "nontrivial_defect": 0, "max_s": 1, "nonprimitive_rejected": 0}

# validation of own SNF against sympy
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
bad = 0
for _ in range(200):
    R, C = random.randint(1, 5), random.randint(1, 5); M = [[random.randint(-4, 4) for _ in range(C)] for _ in range(R)]
    S = smith_normal_form(sp.Matrix(M), domain=sp.ZZ); d = sorted(abs(int(S[i, i])) for i in range(min(R, C)) if S[i, i] != 0)
    if d != sorted(snf_diag(M)): bad += 1
res["snf_vs_sympy_mismatch"] = bad

def one(A, n, m):
    U, r = hnf_U(A, n, m)
    if r != m or any(x != 1 for x in snf_diag(A)): res["nonprimitive_rejected"] += 1; return
    uni = [S for k in range(1, min(m, n - 1) + 1) for S in itertools.combinations(range(n), k) if snf_diag([A[i] for i in S]) == [1] * k]
    res["cases"] += 1; comps = components(A, n, m); G = matmul(list(map(list, zip(*A))), A); sA = snf_diag(A)
    for signs in itertools.product([1, -1], repeat=n):
        res["D_tested"] += 1; N = {i for i, s in enumerate(signs) if s < 0}
        DA = [[s * x for x in row] for s, row in zip(signs, A)]; PA = [[(x if i in N else 0) for x in row] for i, row in enumerate(A)]
        J = [ra + rd for ra, rd in zip(A, DA)]; sJ = sorted(snf_diag(J))
        Pbar = matmul(U, PA)[m:]; s = sorted(snf_diag(Pbar)) if Pbar and m else []
        if sJ != sorted([1] * m + [2 * x for x in s]): res["S1_fail"].append({"A": A, "D": signs})
        if s: res["nontrivial_defect"] += 1; res["max_s"] = max(res["max_s"], max(s))
        same = len(sJ) == m                                   # DL = L (both primitive, same rank)
        union = all(c <= N or not (c & N) for c in comps)
        if not (same == (len(s) == 0) == union): res["S2_fail"].append({"A": A, "D": signs})
        res["harmless_D"] += same
        ok3 = matmul(list(map(list, zip(*DA))), DA) == G and snf_diag(DA) == sA and all((a - b) % 2 == 0 for ra, rd in zip(A, DA) for a, b in zip(ra, rd))
        for S in (rs.sample(uni, 6) if len(uni) > 6 else uni):   # addendum 1: sample of 6 unimodular subsets per D
            if snf_diag([DA[i] for i in S]) != [1] * len(S): ok3 = False
        if not ok3: res["S3_fail"].append({"A": A, "D": signs})
        if m <= 2 and n <= 5:
            for d in (1, 2, 3):
                q = 2 ** d; X = np.array(list(itertools.product(range(q), repeat=2 * m)), dtype=np.int64)
                img = {tuple(v) for v in (X @ np.array(J, dtype=np.int64).T % q)}
                ell = (m + len(s)) * d - sum(min(d, 1 + (x & -x).bit_length() - 1) for x in s)
                res["S5_checked"] += 1
                if len(img) != 2 ** ell: res["S5_fail"].append({"A": A, "D": signs, "d": d, "got": len(img), "pred": 2 ** ell})

for t in range(400):
    n = random.randint(3, 7); A, m = (dense(n) if t < 200 else blocks(n)); one(A, n, m)

# S4 circuit rows
s4 = {}
for n in range(3, 7):
    A = [[int(i == j) for j in range(n - 1)] for i in range(n - 1)] + [[1] * (n - 1)]
    allproj = all(snf_diag([A[i] for i in S]) == [1] * (n - 1) for S in itertools.combinations(range(n), n - 1))
    c = len(components(A, n, n - 1)); ok = True
    for signs in itertools.product([1, -1], repeat=n):
        J = [ra + [s * x for x in ra] for s, ra in zip(signs, A)]
        want = [1] * (n - 1) if len(set(signs)) == 1 else [1] * (n - 1) + [2]
        ok &= sorted(snf_diag(J)) == want
    s4[n] = {"all_(n-1)_projections_unimodular": allproj, "components": c, "smith_ok": ok}
res["S4"] = s4
# negative control: non-primitive L
A = [[1, 1], [1, -1]]; DA = [[1, 1], [-1, 1]]; J = [a + b for a, b in zip(A, DA)]
res["neg_control"] = {"DL_equals_L": rank(J) == 2 and snf_diag(J) == snf_diag(A), "components": len(components(A, 2, 2)),
                      "S2_would_predict_equal": False, "control_bites": (snf_diag(J) == snf_diag(A))}
json.dump(res, open("RESULT_SIGNRESET.json", "w"), indent=1, default=str)
print({k: (len(v) if isinstance(v, list) else v) for k, v in res.items()})
