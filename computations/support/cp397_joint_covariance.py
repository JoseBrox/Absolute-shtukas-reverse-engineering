"""AP-007.34x8j1. Exact checks for the two marked integral systems.

Run with Python 3 and SymPy, with assertions enabled. No files are read.
All comparisons use integers and rationals. The four-site tag, arm,
hold and reading definitions below specify the entire input.
"""
from itertools import combinations, permutations
from math import gcd

from sympy import Matrix, Rational as Q, diag, eye, zeros


def columns(a):
    return Matrix.hstack(*a.columnspace())


def kernel(a):
    return Matrix.hstack(*a.nullspace())


def residue(a, p):
    """Reduction when the denominator is a unit."""
    a = Q(a)
    return int(a.p) * pow(int(a.q), -1, p) % p


def check():
    tags = ["".join(w) for w in permutations("0123")]
    pins = ["0123", "1023", "2013", "3012"]
    rest = [[j for j, t in enumerate(tags)
             if int(t[0]) == i and t not in pins] for i in range(4)]
    pin = eye(24)[[tags.index(t) for t in pins], :]
    X = Matrix(4, 24, lambda i, j: int(int(tags[j][0]) == i))
    contrast = zeros(1, 24)
    rows = [[184, -184, 204, -204, 0], [220, -220, 220, -220, 0],
            [0]*5, [9, -9, 0, 0, 0]]
    for indices, values in zip(rest, rows):
        for j, v in zip(indices, values):
            contrast[j] = v
    c = Matrix([[153, 18, -21, 36]])
    B = Matrix([[2, 1, 0, 0], [0, 2, 1, 0], [0, 0, 2, 1], [1, 0, 0, 1]])
    E = eye(4)
    B2 = B + E[:, 3]*E[3, :]
    hold = Matrix.vstack(pin[0, :], pin[2, :]+2*pin[1, :],
                         5*pin[1, :]+3*pin[3, :], 85*pin[1, :]-B[1, :]*X,
                         contrast-c*X)
    assert B.det() == 7 and B2.det() == 15
    a, b = zeros(168, 72), zeros(168, 72)
    obs = zeros(4, 168)
    free, axis = 24, 0
    for j, t in enumerate(tags):
        i = int(t[0])
        a[axis, j] = b[axis, j] = 1
        axis += 1
        for target in range(4):
            step = (target-i) % 4
            if step == 0:
                continue
            for k in range(2):
                if step == 2:
                    a[axis, free] = b[axis, free] = 1
                    free += 1
                else:
                    obs[i if step == 1 else target, axis] = 1
                    if step == 1 or k == 0:
                        b[axis, j] = 1
                        if (i, step, k) != (3, 1, 1):
                            a[axis, j] = 1
                axis += 1
    assert (axis, free) == (168, 72)
    assert a.T*a == diag(*([4]*18+[3]*6+[1]*48))
    assert b.T*b == diag(*([4]*24+[1]*48))
    assert a[:, 24:] == b[:, 24:]
    assert obs*a == (B*X).row_join(zeros(4, 48))
    assert obs*b == (B2*X).row_join(zeros(4, 48))

    # From here omit the 48 orthogonal free axes, common to both.
    a, b = a[:, :24], b[:, :24]
    D = kernel(hold)
    T = eye(24)[18:, :]
    W = kernel(hold.col_join(T))
    hidden = kernel(hold.col_join(X))
    H = columns((a*hidden).row_join(b*hidden))
    assert (D.cols, W.cols, hidden.cols, H.cols) == (19, 13, 15, 19)
    assert (T*D).rank() == 6 and (T*hidden).rank() == 4
    projected = (W.T*a.T*a*W).inv()*W.T
    PW = W*projected*a.T*a
    assert PW == W*projected*a.T*b
    assert all(gcd(int(v.q), 14) == 1 for v in PW)
    beta = W*projected*a.T*obs[3, :].T
    ell = Matrix([[4, -9, 21, 0]])
    assert ell*X*PW*D == ell*X*D
    assert (ell*X*beta)[0] == 5
    assert all(gcd(int(v.q), 14) == 1 for v in beta)

    def lift(u):
        z = D*(D.T*u.T*u*D).inv()*D.T*X.T
        return z*(X*z).inv()

    old, new = lift(a), lift(b)
    G, G4 = old.T*a.T*a*old, new.T*b.T*b*new
    J = Matrix.vstack(-B[1, :]/51, E[3, :]+B[1, :]/51)
    E2 = diag(1, Q(1, 5))
    C = G+J.T*E2*J
    delta = Q(2, 172353)-Q(1, 86190)
    assert G4-C == delta*c.T*c
    U = a*old
    V = b*new
    Vres = V-H*(H.T*H).inv()*H.T*V
    assert U.T*H == zeros(4, H.cols)
    assert (V.T*H).rank() == 1
    assert Vres.T*Vres == C and U.T*Vres == G
    R = Matrix([[1, 0], [0, 1], [0, -2], [0, 0]])
    G0 = R.T*G*R
    assert G0 == Matrix([[Q(1811, 1690), Q(18, 169)],
                         [Q(18, 169), Q(11612, 2873)]])
    rho = G0[1, 1]/16
    q = G0.inv()[0, 0]
    assert q == Q(29030, 31027) == 16*G0.inv().det()*rho

    # Five independent integral parameters for projected differences.
    def difference(x0, x1, d, last, e):
        y = zeros(24, 1)
        coeff = -x1+3*e
        for i, p in enumerate((0, 3*d, -6*d, -5*d)):
            y[tags.index(pins[i])] = p
        for i, mean in enumerate((x0, x1, 51*d-2*x1)):
            for j in rest[i]:
                y[j] = mean+contrast[j]*coeff/4
        y[rest[3][-1]] = last+5*d
        adj = (c*X*y-contrast*y)[0]/9
        y[rest[3][0]] += adj
        y[rest[3][-1]] -= adj
        assert all(t.q == 1 for t in y)
        assert hold*y == zeros(5, 1)
        return y

    K = Matrix.hstack(*(difference(*row) for row in eye(5).tolist()))
    assert X*K == Matrix([[5, 0, 0, 0, 0], [0, 5, 3, 0, 0],
                          [0, -10, 249, 0, 0], [0, 0, 0, 1, 0]])
    # Evaluate directly on all physical coordinates.
    # A dual test acts on the B coordinate in Phi^{-1}, not on the
    # projection of the second raw record to B. Solve for that coordinate.
    extra = columns((b-a)*hidden)
    system = (b*D).T*extra.row_join(Vres)
    rhs = (b*D).T*b*K
    sol = (system.T*system).inv()*system.T*rhs
    assert system*sol == rhs
    intmap = C*sol[4:, :]
    Z = Matrix([[0, -Q(1, 4), Q(1, 2), 0], [1, 0, 0, 0],
                [0, 0, 0, Q(5, 4)], [-Q(1, 4), Q(103, 20), Q(49, 20), -Q(1, 4)]])
    ZI = Z*intmap
    assert ZI == Matrix([[0, 10, 102, 0, -45], [4, -153, 0, 0, 459],
                         [0, -45, 5, 1, 135], [-1, 4, 575, 0, -18]])
    minors = [abs(int(ZI[:, list(I)].det())) for I in combinations(range(5), 4)]
    assert gcd(*minors) == 1
    pivots = (Z*C*Z.T).LDLdecomposition(hermitian=False)[1]
    assert pivots == diag(rho, Q(31027, 29030), Q(157295, 124108),
                           Q(21016501, 786475))

    G2 = (J*G.inv()*J.T).inv()
    Y = G2.inv()*E2
    assert Y.trace() == Q(6534178, 19824261)
    assert Y.det() == Q(775675, 1011037311)
    assert Y.det()/(eye(2)+Y).det() == Q(775675, 1345056064)
    assert residue(Y.trace()**2-4*Y.det(), 13) == 5
    form = G2*E2.inv()*G2+G2
    assert residue(form[0, 0], 11) == 4
    assert form.det().p % 11 == 0 and form.det().p % 121 != 0
    assert residue(6/form[0, 0], 11) == 7
    assert all(s*s % 11 != 7 for s in range(11))
    gram = B*G.inv()*B.T+6*E[:, 3]*E[3, :]
    small = (R.T*B.T*gram.inv()*B*R).inv()
    f = gram.inv()*B*R*small[:, 0]
    assert (G*R*G0.inv()[:, 0]).T == Matrix([[31027, 378, 189, 1836]])/31027
    assert f.T == Matrix([[22290068, -10826329, 5572517, -571865]])/44008271
    assert small[0, 0] == Q(41433880, 44008271) < gram[3, 3] == Q(55429397, 6608087)

    h = Matrix([1, -2, 4, -8])
    forward = E+h*E[3, :]/15
    assert B2*forward == B and forward.det() == Q(7, 15)
    assert (ell*h)[0] == 106
    # Construct one lift on the original tags over Z_(2) intersect Z_(7).
    offset = Q(106, 5)*beta
    aim = h-X*offset
    p1 = (B[1, :]*aim)[0]/85
    slope = -aim[0]/765
    part = (aim[2]-105*slope+2*p1)/5
    k = zeros(24, 1)
    for i, p in enumerate((0, p1, -2*p1, -5*p1/3)):
        k[tags.index(pins[i])] = p
    for i in range(3):
        for j in rest[i]:
            k[j] = part*B[1, i]+slope*(-c[i]+contrast[j])
    k[rest[3][-1]] = aim[3]+5*p1/3
    shift = (c*aim-contrast*k)[0]/9
    k[rest[3][0]] += shift
    k[rest[3][-1]] -= shift
    w = k+offset
    assert PW*w == offset and X*w == h and hold*w == zeros(5, 1)
    assert all(gcd(int(v.q), 14) == 1 for v in w)
    assert (eye(24)+w*X[3, :]/15).det() == Q(7, 15)

    plane = Matrix([1, -2, 4, 0])
    for metric, lift_map, last, expected_v, expected_norm in (
        (G, old, Q(1), Q(160877, 161009), Q(495123, 805045)),
        (G4, new, Q(7, 15), Q(11264246, 12073785), Q(160727644, 905533875)),
    ):
        point = E[:, 3]*last
        point -= plane*(plane.T*metric*point)[0]/(plane.T*metric*plane)[0]
        assert point[0]+(1 if last == 1 else 2)*last == expected_v
        assert (point.T*metric*point)[0] == expected_norm
        assert all(gcd(int(v.q), 14) == 1 for v in lift_map*point)

    pair = R.T*(G4*forward-G)
    assert pair.rank() == 2 and (pair*Matrix([4, -8, 16, 0]))[1] == 60*132*delta
    print("168 axes. Dimensions with free axes:", D.cols+48, W.cols+48, H.cols+48)
    print("Dual minors:", minors, "and gcd", gcd(*minors))
    print("Squared orthogonal lengths:", *pivots.diagonal())
    print("Angle product:", Y.det()/(eye(2)+Y).det())
    print("Squared costs:", q, small[0, 0], gram[3, 3])
    print("Matched least-section difference rank:", pair.rank())


if __name__ == "__main__":
    check()
