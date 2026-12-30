"""Exact checks for AP-007.34x8j3, including the degree-13 certificate.

Use Python 3 and SymPy with assertions enabled. All bounds below use
rational endpoints. The separate cp397_joint_covariance.py computes the
same quotient metrics directly on the 168 physical coordinates.
"""
from sympy import Matrix, Poly, Rational as Q, diag, eye, kronecker_product
from sympy import symbols, zeros


def gram(weight):
    """The squared norm of the least lift after imposing five equations."""
    out = zeros(4)
    for i, wi in enumerate((4, 4, 4, weight)):
        pin = pins.row(i)
        unpinned = I.row(i)-pin
        out += wi*(pin.T*pin + unpinned.T*unpinned/5)
    return out + c.T*c/(86136 + Q(162, weight))


def check_box(values, bounds):
    assert len(values) == len(bounds)
    for x, (lo, hi) in zip(values, bounds):
        assert Q(lo) < x < Q(hi)


def pivots(form):
    return list(form.LDLdecomposition(hermitian=False)[1].diagonal())


I = eye(4)
h = Matrix([1, -2, 4, -8])
c = Matrix([[153, 18, -21, 36]])
pins = Matrix([0, Q(1, 85), -Q(2, 85), -Q(1, 51)]) * Matrix([[0, 2, 1, 0]])
J = pins[3, :].col_join(I[3, :]-pins[3, :])
G, F = gram(3), gram(4)
C = G+J.T*diag(1, Q(1, 5))*J
alpha = Q(2, 172353)-Q(1, 86190)
r = C.inv()*c.T
gamma = (c*r)[0]
eps = alpha*gamma
S = C.inv()*F*(I+h*I[3, :]/15)
Sstar = G.inv()*S.T*C
T = S*Sstar
D = I-T


def data():
    assert F-C == alpha*c.T*c
    assert alpha == Q(3, 1650567230) and gamma == Q(488605507650, 21016501)
    assert eps == Q(51020415, 1207418998951)
    # The diagonal class X=e0 has tau=153*alpha, a unit at seven.
    assert 86190 % 7 and 172353 % 7
    value = 153*alpha
    assert value.p % 7 and value.q % 7 and (2*value).q % 2
    # The two contrast rows used to lift the held inputs independently.
    assert 2*184**2+2*204**2+4*220**2 == 344544 and 2*9**2 == 162
    plane = Matrix([[1, 0], [0, 1], [0, -2], [0, 0]])
    assert J*plane == zeros(2) and c*plane == Matrix([[153, 60]])
    assert (plane.T*(C*S-G)).rank() == 2
    assert 16/(plane.T*G*plane).det() == Q(114920, 31027)
    JG = J*G.inv()*J.T
    assert JG.det()/(JG+diag(1, 5)).det() == Q(775675, 1345056064)
    assert C*D == D.T*C
    assert 1+alpha*(c*D.inv()*r)[0] == Q(1207470019366, 2414889018317)
    check_box(pivots(C*D), [("-.001", "-.0009"), ("-.004", "-.003"),
                            ("-.006", "-.005"), (".80", ".82")])
    check_box(pivots(C*(T-Q(3, 20)*(D+alpha*r*c))),
              [("1.07", "1.08"), (".80", ".82"), (".93", ".94"), (".11", ".12")])


def point(u):
    z = (T-u*D).inv()*r
    w = gamma/(c*z)[0]
    z = w*z
    a = (z.T*C*D*z)[0]/gamma
    p = (z.T*C*T*z)[0]/gamma
    assert (c*z)[0] == gamma and w+u*a == p
    return z, a, p


def certify(beta, lo, hi, left, right, steps):
    """Use a decreasing function with the same zero as the optimizer."""
    def param(u):
        _, a, p = point(u)
        assert 0 < a < 1 and a+beta > 0
        return (1-beta-2*a)*p-u*(a+beta)*(1-a), (1-beta-2*a)/u

    assert param(lo)[0] > 0 > param(hi)[0]
    for _ in range(steps):
        mid = (lo+hi)/2
        if param(mid)[0] < 0:
            hi = mid
        else:
            lo = mid
    assert Q(left) < param(hi)[1] < param(lo)[1] < Q(right)
    print("Factor at", beta, "in", (left, right))


def field_degree():
    u = symbols("u")
    pencil = T-u*D
    P = Poly(pencil.det(method="domain-ge"), u)
    B = Poly((c*pencil.adjugate(method="berkowitz")*r)[0]/gamma, u)
    U = P*B.diff()-P.diff()*B
    H = (B*B-2*U)*P*B-Poly(u, u)*U*U
    assert (P.degree(), B.degree(), H.degree()) == (4, 3, 13)
    for a, b in ((-13000, -12000), (0, Q(1, 20)), (Q(3, 4), Q(4, 5))):
        assert H(a)*H(b) < 0
    assert H(-13000) < 0 and H(0) > 0 and H(Q(3, 4)) < 0

    def mod(f):
        coeffs = [int(x.p)*pow(int(x.q), -1, 29) % 29 for x in f.all_coeffs()]
        return Poly.from_list(coeffs, gens=u, modulus=29)

    assert mod(P).as_expr() == -12*u**4+13*u**3-10*u**2+12*u-10
    assert mod(B).as_expr() == -3*u**3+4*u**2+u-5
    h29 = mod(H).monic()
    assert h29.as_expr() == (u**13+13*u**12-u**11+2*u**10+8*u**9+4*u**8+7*u**7
                             -2*u**6+4*u**5-14*u**4-13*u**3-7*u**2-2*u-5)
    # Perform the two Frobenius tests directly.
    X = Poly(u, u, modulus=29)
    f = X
    for j in range(13):
        b = f
        f = Poly(1, u, modulus=29)
        for t in range(29):
            f = (f*b).rem(h29)
        if j == 0:
            assert h29.gcd(f-X).degree() == 0
    assert f == X
    print("Degree", H.degree(), "with three real sign changes and irreducible reduction at 29.")


def joint_example():
    """A non-diagonal matrix of contributions on two copies.

    Build the cross block in the original metrics, test positivity there
    and check the regression given both observations by a direct inverse.
    No algebraic optimizing parameter is required for this rational test.
    """
    O = Matrix([[3, -4], [4, 3]])/5
    change = O*diag(1, Q(1, 2))
    E = kronecker_product(eye(2), r)
    C2, G2, S2 = (diag(M, M) for M in (C, G, S))
    contrib = E*change
    H2 = eye(8) + alpha*(E*E.T-contrib*contrib.T)*C2
    assert H2[:4, 4:] != zeros(4)
    matrices = []
    predicted = 1
    for beta, u in ((0, Q(1, 25)), (3*eps/4, Q(1, 23))):
        z, a, p = point(u)
        assert 0 < a < 1
        matrices.append((z-a*r)*(Sstar*z).T*G/(p*gamma))
        predicted *= (a+beta)*(1-a)/p
    rotation = kronecker_product(O, I)
    K = rotation*diag(*matrices)*rotation.T
    assert K[:4, 4:] != zeros(4)
    Kstar = G2.inv()*K.T*C2
    residual = H2-K*Kstar
    assert (C2*residual).is_positive_definite
    assert residual.det() == predicted
    assert contrib.T*C2*residual.inv()*(S2-K) == zeros(2, 8)
    # Unconditioned observations in ordinary coordinate covariance.
    observed = ((eye(8)+alpha*E*E.T*C2)*C2.inv())
    covariance = Matrix.vstack(G2.inv().row_join(G2.inv()*K.T),
                               (K*G2.inv()).row_join(observed))
    cross = zeros(2, 8).row_join(alpha*contrib.T)
    assert cross*covariance.inv()*eye(8).col_join(S2) == zeros(2, 8)
    print("Two coupled copies. Matching means exact and determinant equals product.")


if __name__ == "__main__":
    data()
    check_box([point(0)[1], point(Q(3, 20))[1]],
              [(".395", ".396"), ("1.054", "1.055")])
    certify(0, Q(408255676853534, 10**16), Q(408255676853535, 10**16),
            ".28027084344678", ".28027084344679", 20)
    certify(eps, Q(1, 25), Q(1, 20), ".28029", ".28030", 25)
    field_degree()
    joint_example()
