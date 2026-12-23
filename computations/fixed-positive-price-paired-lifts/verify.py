"""Exact fixed-price controls on the original strict and paired coefficient lists."""
from sympy import Matrix, Rational as R, diag, eye, factor, kronecker_product as K, symbols

b = (Matrix([1, 2, 0]), Matrix([1, 1, 1]), Matrix([1, 0, 3]))
e1, e2 = eye(2)[:, 0], eye(2)[:, 1]
c = {1: e1, 2: e2, 3: e1 + e2, 4: e1 + 7 * e2}
low = Matrix.hstack(*(K(b[j], c[i]) for j, pair in enumerate(((1, 3), (2, 3), (2, 3))) for i in pair))
high = Matrix.hstack(*(K(b[j], c[i]) for j, pair in enumerate(((1, 3), (1, 3), (2, 3))) for i in pair))
y = K(b[1], e1)
assert abs(low.det()) == abs(high.det()) == 1
assert (low.inv()*y).dot(low.inv()*y) == 2 and list(high.inv()*y) == [0, 0, 1, 0, 0, 0]

q, u = symbols('q u', positive=True)
# Rows of the route-output matrices are e1*T, e2*T, e1*P, e2*P.
R0 = Matrix([[1, 0, 0, 0], [1, 1, 0, 0],
             [0, 0, 1, 1], [0, 1, q, 0]])
R1 = Matrix([[1, 0, 0], [0, 0, 0], [0, 1, 1], [0, 0, q]])
L0 = Matrix([[1, q], [-1, -q], [0, 1], [0, -1]])
L1 = Matrix([[q, 1], [1, 0], [-1, 0]])
X, Y = Matrix([1, 0, 0, -1]), Matrix([1, 0, 0, 0])
assert factor(R0.det()) != 0 and R1.rank() == 3
assert R0 * L0 == Matrix.hstack(X, q*Y)
assert R1 * L1 == Matrix.hstack(q*X, Y)
A0 = L0.T * diag(1, 1, 1, u) * L0
A1 = L1.T * diag(u, u, 1) * L1
assert A0 == Matrix([[2, 2*q], [2*q, 2*q*q+1+u]])
assert (A1-Matrix([[(q*q+1)*u+1, q*u], [q*u, u]])).applyfunc(factor) == Matrix.zeros(2)
D0, D1 = diag(q*q, 1, 1, 1), diag(1, 1, 1, q*q)
P0, P1 = D0*K(A0,A0)*D0, D1*K(A1,A1)*D1
assert factor(P1.det()/P0.det()) == u**4/16
X0, X1 = (P.extract([1,2], [1,2]) for P in (P0,P1))
assert factor(X0.det()-4*(u+1)*(4*q*q+u+1)) == 0
assert factor(X1.det()-u*u*(u+1)*(2*q*q*u+u+1)) == 0
assert factor((X0+X1).det()-(u+1)*(u+2)*(2*q*q*u*u+8*q*q+u*u+3*u+2)) == 0
for sign, exact in [(1, (u-2)*(2*q*q*u+u+4*q*q+1)), (-1, (u-2)*(u+1))]:
    v = Matrix([1, sign])
    assert factor(((X1-X0)*v)[0] - exact) == 0
for t, expected in [(R(1,2), R(1588,201)), (R(3,4), R(3776,5367))]:
    v0, v1, vp = tuple(A.det().subs({q:7,u:t**-2}) for A in (X0,X1,X0+X1))
    assert v1/v0 == expected
    print(f'tau={t}: exchanged declared-route determinants {v0}, {v1}, {vp}; ratio {v1/v0}')

qbase=(2,7,7,2,2,7)
right=(b[0],eye(3)[:,0],b[1],eye(3)[:,1],b[2],eye(3)[:,2])
C=Matrix.hstack(*(K(right[j],a) for j in range(6) for a in (e1,e2,e1+e2,e1+qbase[j]*e2)))
assert (C*C.T).trace()==414
p = symbols('p', positive=True)  # p is the marked base price tau**2
W = eye(24)
W[8, 8] = p  # right 2+, left label 1 in the declared order
G = C * W * C.T
assert factor(G.det() - (271217948 + 44380341*p)) == 0
assert G.det().subs(p, R(1,4)) == R(1129252133,4)
print('Original coefficient Gram: trace at unit prices 414, determinant 271217948 + 44380341*tau**2.')
print('Full two-slot declared-route determinant ratio u^4/16.')
