"""Exact checks for AP-007.34x8j6.

Run with Python 3, SymPy and assertions enabled. Keep the companion
cp397_simultaneous_lifts.py in the same directory. The choice of a
rational parameter is solely for verifying an exact comparison. It is
not the algebraic optimizer.
"""
from itertools import combinations, permutations
from math import gcd, lcm

from sympy import Matrix, Rational as Q, diag, eye, zeros

import cp397_simultaneous_lifts as joint


def kernel(matrix):
    return Matrix.hstack(*matrix.nullspace())


def records():
    """Build the original axes before omitting the common free directions."""
    tags = ["".join(w) for w in permutations("0123")]
    pins = [tags.index(s) for s in ("0123", "1023", "2013", "3012")]
    assert pins == [0, 6, 12, 18]
    totals = Matrix(4, 24, lambda i, j: int(i == int(tags[j][0])))
    p = eye(24)[pins, :]
    contrast = Matrix([[0, 184, -184, 204, -204, 0,
                        0, 220, -220, 220, -220, 0,
                        0, 0, 0, 0, 0, 0, 0, 9, -9, 0, 0, 0]])
    holds = Matrix.vstack(p[0, :], 85*p[1, :]-2*totals[1, :]-totals[2, :],
                          p[2, :]+2*p[1, :], 3*p[3, :]+5*p[1, :],
                          contrast-joint.c*totals)
    original, modified = zeros(168, 72), zeros(168, 72)
    free, axis = 24, 0
    for j, tag in enumerate(tags):
        site = int(tag[0])
        modified[axis, j] = original[axis, j] = 1
        axis += 1
        for target in range(4):
            step = (target-site) % 4
            if not step:
                continue
            for slot in range(2):
                if step == 2:
                    original[axis, free] = modified[axis, free] = 1
                    free += 1
                elif step == 1 or slot == 0:
                    modified[axis, j] = 1
                    if (site, step, slot) != (3, 1, 1):
                        original[axis, j] = 1
                axis += 1
    assert (axis, free) == (168, 72)
    assert original[:, 24:] == modified[:, 24:]
    for system, count in ((original, 30), (modified, 24)):
        assert sum(system.row(i).is_zero_matrix for i in range(168)) == count
        assert system[:, 24:].T*system == zeros(48, 24).row_join(eye(48))
    # In each system the remaining 48 columns are identical independent
    # free axes. In the support the two copies of each free axis agree.
    return original[:, :24], modified[:, :24], totals, holds


def physical():
    a, b, totals, holds = records()
    held = kernel(holds)
    hidden = kernel(holds.col_join(totals))
    U, V = a*held, b*held
    H = Matrix.hstack(*(a*hidden).row_join(b*hidden).columnspace())
    free = 48
    dims = [held.cols+free, hidden.cols+free, H.cols+free,
            2*hidden.cols-H.cols+free]
    assert dims == [67, 63, 67, 59]
    GU, GV, GH = (M.T*M for M in (U, V, H))
    X = totals*held

    def least(metric):
        rep = metric.inv()*X.T
        return rep*(X*rep).inv()

    old, new = least(GU), least(GV)
    A = U*old
    Vleast = V*new
    B = Vleast-H*GH.inv()*H.T*Vleast
    assert A.T*H == zeros(4, H.cols)
    assert A.T*A == joint.G and B.T*B == joint.C and Vleast.T*Vleast == joint.F

    # Phi uses coefficients in the actual 19+19 nonfree held directions,
    # before any choice of Euclidean coordinates on the quotient.
    phi = Matrix.vstack(
        GU.inv()*U.T*Matrix.hstack(H, A, zeros(168, 4)),
        GV.inv()*V.T*Matrix.hstack(H, zeros(168, 4), B))
    assert phi.rank() == phi.cols == 27
    common = kernel((a*hidden).row_join(-b*hidden))
    common_axes = a*hidden*common[:hidden.cols, :]
    agreement = common_axes.T*U.row_join(-V)
    assert agreement.rank() == 11
    assert agreement*phi == zeros(11, 27)

    z, a0, p0 = joint.point(Q(1, 25))
    assert 0 < a0 < 1 and p0 > 0
    K = (z-a0*joint.r)*(joint.Sstar*z).T*joint.G/(p0*joint.gamma)
    assert K.rank() == 1
    left, right = joint.G.inv(), joint.C.inv()
    residual = Matrix.vstack(left.row_join(left*K.T),
                             (K*left).row_join(right))
    assert residual.det() == a0*(1-a0)/p0 * left.det()*right.det()
    assert all(t > 0 for t in joint.pivots(residual))
    law = diag(GH.inv(), residual)
    sigma = phi*law*phi.T
    assert sigma[:19, :19] == GU.inv() and sigma[19:, 19:] == GV.inv()

    # Condition on both sets of four sums and compare with the separate
    # least representatives for all matching values simultaneously.
    readings = diag(X, X)
    values = eye(4).col_join(eye(4)+joint.h*eye(4)[3, :]/15)
    mean = sigma*readings.T*(readings*sigma*readings.T).inv()*values
    assert mean == diag(old, new)*values
    # Forms in support coordinates. Each omitted pair of free coordinates
    # adds one identity direction to the law and squared norm two to Phi.
    change = law.inv()-phi.T*diag(GU, GV)*phi/2
    m, rank = phi.cols+free, change.rank()
    assert (m, rank) == (75, 16)
    assert 336-m+rank == 277
    assert rank == 2*m-2*dims[0]
    assert (m-dims[0], 336-m) == (8, 261)
    for k, n in ((16, 32), (19, 39), (64, 128)):
        assert k+4*((k+3)//4) == n
        assert n <= 54*(4 if k == 64 else 1)
    print("Physical pair. Support 75, endpoint rank 261, midpoint rank 16.")
    print("Both marginal metrics and both matched means verified.")


def denominator(M):
    """Use all minors on the small examples, including nonmaximal ones."""
    result = 1
    for k in range(1, min(M.shape)+1):
        for rows in combinations(range(M.rows), k):
            for cols in combinations(range(M.cols), k):
                result = lcm(result, int(M.extract(rows, cols).det().q))
    return result


def examples():
    # Endpoint (x,0,0), first portion a, with 3*a2+4*a3=x.
    F = Matrix([[0, 1, 0], [-1, 0, 4], [1, 0, -3],
                [1, -1, 0], [1, 0, -4], [-1, 0, 3]])
    minors = (int(F[list(I), :].det()) for I in combinations(range(6), 3))
    assert gcd(*minors) == 1
    A = eye(3).row_join(eye(3))
    assert A*F == diag(1, 0, 0)
    assert 3*F[1, :]+4*F[2, :] == F[0, :]+F[3, :]
    gram = F.T*F
    sigma = A*F*gram.inv()*F.T*A.T
    assert sigma == diag(Q(50, 29), 0, 0)
    assert denominator(sigma) == 29
    assert gram.det() == 58 == Q(29, 50)*4*25
    assert gram[1:, 1:].det() == 100
    for M in (diag(2, 3), diag(Q(3, 5), Q(5, 6)),
              Matrix([[Q(5, 8), Q(7, 9)], [Q(7, 9), Q(1, 2)]])):
        assert denominator(M.inv()) == abs(M.det())*denominator(M)
    # A finite pairing for which four equal copies are necessary.
    for p in (3, 7, 11, 19):
        squares = {i*i % p for i in range(p)}
        assert p-1 not in squares
        a, b = next((x, y) for x in range(p) for y in range(p)
                    if (x*x+y*y+1) % p == 0)
        graph = eye(2).col_join(Matrix([[a, -b], [b, a]]))
        assert (graph.T*graph) % p == zeros(2)
    # The obstruction to a uniform bound using only two extra equations.
    p, q = 17, 3
    squares = {x*x % p for x in range(p)}
    assert {1, 2, p-1} <= squares and {q, 2*q}.isdisjoint(squares)
    assert denominator(diag(p, Q(p, q))) == q
    assert all((q*x*x+y*y) % p for x in range(p) for y in range(p) if x or y)
    print("Small example. Squared volume 58, kernel 100, denominator 29.")
    print("Finite pairing and small-rank obstructions verified.")


if __name__ == "__main__":
    physical()
    examples()
