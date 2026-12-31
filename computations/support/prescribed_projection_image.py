"""Exact calculations for AP-007.34x8j7, including the test at seven.

Run with Python 3 and SymPy with assertions enabled. Keep cp397_midpoint.py
and cp397_simultaneous_lifts.py in the same directory. The physical inputs
are the coordinates, five holds and four aggregates in those papers.
"""
from math import gcd

from sympy import Matrix, Rational as Q, diag, eye, zeros

from cp397_midpoint import denominator, joint, kernel, records


def vp(x, p):
    def order(n):
        exponent = 0
        while n % p == 0:
            n //= p
            exponent += 1
        return exponent

    if not x:
        return float("inf")
    return order(abs(int(x.p)))-order(int(x.q))


def pivots(M, p):
    """Choose row and column bases over Z_p by minimum valuation."""
    rows, cols = list(range(M.rows)), list(range(M.cols))
    orders = []
    while M.rows and M.cols:
        e, r, c = min((vp(M[i, j], p), i, j)
                      for i in range(M.rows) for j in range(M.cols))
        if e == float("inf"):
            break
        assert not orders or orders[-1] <= e
        orders.append(e)
        j = len(orders)-1
        rows[j], rows[j+r] = rows[j+r], rows[j]
        cols[j], cols[j+c] = cols[j+c], cols[j]
        M.row_swap(0, r)
        M.col_swap(0, c)
        M = M[1:, 1:]-M[1:, :1]*M[:1, 1:]/M[0, 0]
    return rows[:len(orders)], cols[:len(orders)], orders


def support():
    a, b, totals, hold = records()
    w = Matrix([0, 285, -267, 315, -297, 9, 0, 312, -348, 312, -348, -18,
                0, 36, 36, 36, 36, 36, 0, -29597, 29102, 45, 45, 45])/45
    W = kernel(hold.col_join(a-b))
    assert W.cols == 13
    assert W.T*a.T*b*w == Q(106, 5)*W.T*(totals[0, :]+totals[3, :]).T
    assert hold*w == zeros(5, 1) and totals*w == joint.h
    transition = eye(24)+w*totals[3, :]/15
    assert transition.det() == Q(7, 15)
    assert all(gcd(int(t.q), 14) == 1 for t in transition)

    # Work in the 24+24 tag coordinates before the 48 common free
    # directions are added. The map below parametrizes supported pairs
    # in the basis used by the joint covariance calculation.
    held = kernel(hold)
    hidden = kernel(hold.col_join(totals))
    U, V = a*held, b*held
    H = Matrix.hstack(*(a*hidden).row_join(b*hidden).columnspace())
    GU, GV, GH = (M.T*M for M in (U, V, H))
    X = totals*held
    first = U*GU.inv()*X.T*joint.G
    last = V*GV.inv()*X.T*joint.F
    second = last-H*GH.inv()*H.T*last
    phi = Matrix.vstack(
        GU.inv()*U.T*Matrix.hstack(H, first, zeros(168, 4)),
        GV.inv()*V.T*Matrix.hstack(H, zeros(168, 4), second))
    pair = diag(held, held)*phi
    metric = phi.T*diag(GU, GV)*phi
    diff = (-transition).row_join(eye(24))*pair
    assert (pair.rank(), diff.rank()) == (27, 8)
    assert (pair.cols+48, pair.cols-diff.rank()+48) == (75, 67)
    return pair, diff, metric, GH


def change(u, metric, GH):
    z, a0, p0 = joint.point(u)
    assert 0 < a0 < 1 and p0 > 0
    K = (z-a0*joint.r)*(joint.Sstar*z).T*joint.G/(p0*joint.gamma)
    Ginv, Cinv = joint.G.inv(), joint.C.inv()
    residual = Matrix.vstack(Ginv.row_join(Ginv*K.T),
                             (K*Ginv).row_join(Cinv))
    assert all(t > 0 for t in joint.pivots(residual))
    Kstar = Ginv*K.T*joint.C
    # The regression contributed by the kernel on a matching pair.
    assert joint.c*(eye(4)-K*Kstar).inv()*(joint.S-K) == zeros(1, 4)
    return (diag(GH, residual.inv())-metric/2)/2


def local_data(pair, diff, R, p):
    # A saturated basis of the support at p. The selected physical rows
    # become an identity matrix and all rows are p-integral.
    rows, _, _ = pivots(pair.copy(), p)
    basis = pair[rows, :].inv()
    assert min(vp(x, p) for x in pair*basis) == 0
    form = basis.T*R*basis
    # The normalized row space gives coordinates on the quotient
    # by the radical.
    h, columns, _ = pivots(form.copy(), p)
    assert len(columns) == 16
    quotient = form.extract(h, columns).inv()*form[h, :]
    assert quotient[:, columns] == eye(16)
    assert min(vp(x, p) for x in quotient) == 0
    R0 = form.extract(columns, columns)
    assert form == quotient.T*R0*quotient
    # Row space of the graph equations on this quotient. Normalize again
    # to get the full annihilator over Z_p, rather than a sublattice.
    graph = diff*basis[:, columns]
    assert diff*basis == graph*quotient
    i, j, _ = pivots(graph.copy(), p)
    C = graph.extract(i, j).inv()*graph[i, :]
    assert C[:, j] == eye(8) and min(vp(x, p) for x in C) == 0
    B = R0.inv()
    return B, C


def original_pair():
    pair, diff, metric, GH = support()
    R = change(Q(1, 25), metric, GH)
    B, C = local_data(pair, diff, R, 7)
    for matrix, size in ((B, 16), (C*B*C.T, 8)):
        assert matrix.shape == (size, size)
        assert all(vp(x, 7) >= 0 for x in matrix)
        assert vp(matrix.det(), 7) == 0
        assert pivots(matrix.copy(), 7)[2] == [0]*size
    print("At 7, inverse on the quotient and graph Gram matrix are units.")
    print("Ranks 16 and 8. At least 24 midpoint equations already modulo 7.")
    B, C = local_data(pair, diff, R, 2)
    assert pivots(B.copy(), 2)[2] == [-1, -1]+[0]*7+[1]+[2]*6
    assert pivots(C*B*C.T, 2)[2] == [-1, -1, 0, 0, 0, 1, 1, 2]
    print("At 2, the graph Gram valuations are -1,-1,0,0,0,1,1,2.")


def examples():
    # The normals (3,4) and (5,0) give the same cost 1/25 at x=1.
    # Restricting to the actual integral image gives different denominators.
    for u, m, expected in ((Matrix([3, 4]), 1, 25), (Matrix([5, 0]), 5, 1)):
        assert (u.T*u)[0] == 25
        assert gcd(*map(int, u)) == m
        primitive = u/m
        R1 = Matrix([[Q(m*m, 25)]])
        F = m*u/25
        assert F.T*F == R1 and F.T*primitive == eye(1)
        assert (primitive.T*primitive)[0] == denominator(R1) == expected

    # A lattice whose dual has the requested Gram matrix. With E the
    # whole three-dimensional space, w=Yx admits exactly 7Z x Z.
    A = diag(7, 1)
    Y = Matrix([[Q(1, 7), 0], [0, 1], [Q(1, 7), 2]])
    F = Y*A
    assert F.T*F == Matrix([[2, 2], [2, 5]])
    assert F[:2, :] == eye(2)
    assert denominator(F.T*F) == 1
    assert denominator(Y.T*Y) == 49
    # Case t<r in the lower bound. At p=17 the protected column has
    # squared length p^2 and the next two have p/3 and p.
    p, q = 17, 3
    R1 = diag(p*p, Q(p, q), p)
    assert denominator(R1) == q
    squares = {i*i % p for i in range(p)}
    assert {1, 2, p-1} <= squares and {q, 2*q}.isdisjoint(squares)
    assert all((x*x+q*y*y) % p for x in range(p) for y in range(p) if x or y)

    # In the all-marked obstruction take r=3, proposed bound 3.
    # -b_i are square at 3 and have classes (-1,-1,1) at 2.
    m = 24**2
    b = (17, 17, 23)
    B = diag(*b)/m
    assert denominator(B) == m**3
    assert denominator(B.inv()) == B.det()*m**3
    assert all((-x) % 3 == 1 for x in b)
    assert [(-x) % 8 for x in b] == [7, 7, 1]
    units = [(-x) % 8 for x in b]
    # The determinant of the three forced classes is square at both
    # primes. At 2 their Hasse sign is -1 by the odd unit formula.
    assert (units[0]*units[1]*units[2]) % 8 == 1
    assert (-b[0]*b[1]*b[2]) % 3 == 1
    exponent = sum(((x-1)//2)*((y-1)//2) for i, x in enumerate(units)
                   for y in units[:i])
    assert exponent % 2 == 1
    print("Image identities and small examples of both lower bounds verified.")


if __name__ == "__main__":
    examples()
    original_pair()
