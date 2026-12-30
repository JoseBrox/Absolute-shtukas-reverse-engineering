"""Exact examples for AP-007.34x8j2.

Use Python 3 and SymPy with assertions enabled. No files are read.
The determinant example constructs the full covariance and checks it
on the observations. The tests do not replace the dimension proofs.
"""
from sympy import Matrix, Rational as Fr, diag, eye, zeros


def gram(x):
    return x.T*x


def two_sided(off):
    # A two-sided example with one null direction and two kernel inputs.
    # Columns of P and Q live on disjoint summands of the inputs.
    n = 5
    I = eye(n)
    S = diag(2, Fr(1, 2), 1, 1, Fr(3, 2))
    P = I[:, 0].row_join(zeros(n, 1))
    Q = zeros(n, 1).row_join(I[:, 1])
    d = I[:, 3]
    R = Q-S*P
    D = I-S*S.T
    W = Matrix([[-Fr(1, 2), 0], [0, 1], [2, -1], [0, 0], [0, 0]])
    assert R.T*W == eye(2)
    assert R.T*d == W.T*d == W.T*D*d == zeros(2, 1)
    assert d.T*D*d == zeros(1)
    assert W.T*D*W == diag(-Fr(3, 4), Fr(3, 4))
    A = eye(2)*Fr(3, 4)+Matrix([[0, off], [off, 0]])
    assert A.is_positive_definite
    Z = W*A.inv()
    U = S.T*Z
    V = Z-Q
    U2 = U+P
    overlap = Matrix.vstack(gram(U).row_join(U.T*U2),
                            (U2.T*U).row_join(gram(Z)))
    # Set the conditional covariance between the remainders to zero.
    K = V.row_join(Z)*overlap.inv()*U.row_join(U2).T + d*(S.T*d).T
    assert K*U == V and K.T*Z == U2
    M = Matrix.vstack(I.row_join(K.T), K.row_join(I))
    L = I.col_join(S)
    G = (-S.T).col_join(I)
    J = P.col_join(Q)
    null = G*d
    assert M*null == zeros(2*n, 1) and null.T*J == zeros(1, 2)
    assert M*G*Z == J and null.T*G*Z == zeros(1, 2)
    # A unit lift of the null eigenvalue gives the positive determinant.
    filled = M+null*null.T/2
    assert filled.is_positive_definite
    actual = filled.det()
    assert G.T*L == zeros(n)
    assert J.T*(filled+J*J.T).inv()*L == zeros(2, n)
    formula = 2*A.det()*Fr(1, 4)**2/(gram(W)-diag(0, Fr(3, 4))).det()
    assert actual == formula
    return actual


def examples():
    # The forced columns in the obstructed example.
    S = diag(2, Fr(1, 2))
    R = Matrix([[-2, Fr(5, 13)], [0, Fr(12, 13)]])
    W = R.T.inv()
    H = W.T*(eye(2)-S*S.T)*W
    assert -1 < H[0, 0] < 0 < H[1, 1] < 1 and H[0, 1] == Fr(195, 1152)
    # The rational example and its two-copy solution.
    S = diag(*([Fr(3, 5)]*3+[2]*2))
    D = eye(5)-S*S.T
    Q = eye(5)[:, 0]
    assert sum(1 for x in D.diagonal() if x > 0) == 3
    assert sum(1 for x in (Q*Q.T-D).diagonal() if x > 0) == 3
    assert {(x, y) for x in range(3) for y in range(3)
            if (x*x+y*y) % 3 == 0} == {(0, 0)}
    B = Matrix([[1, -1, -1, 0], [1, 1, 0, 1],
                [1, 0, 1, -1], [0, -1, 1, 1]])
    assert gram(B) == 3*eye(4)
    N = zeros(10, 4)
    for k in range(2):
        N[5*k+1:5*k+3, :] = Fr(5, 4)*B[2*k:2*k+2, :]
        N[5*k+3:5*k+5, :] = eye(4)[2*k:2*k+2, :]
    W = diag(Q, Q)
    form = diag(D, D)
    assert N.rank() == 4 and N.T*form*N == zeros(4)
    assert W.T*form*N == W.T*N == zeros(2, 4)
    assert W.T*form*W == Fr(16, 25)*eye(2)
    print("Off-diagonal obstruction:", H[0, 1])
    print("Rational null equations on two copies:", N.rank())


if __name__ == "__main__":
    best, other = two_sided(0), two_sided(Fr(1, 5))
    assert 0 < other < best
    print("Positive determinants at off-diagonal entries 0 and 1/5:", best, other)
    examples()
