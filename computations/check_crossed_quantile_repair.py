"""Exact controls for hidden-digit winding and crossed rank change."""
from itertools import product
from sympy import ZZ, Matrix
from sympy.matrices.normalforms import smith_normal_form


def smith(A):
    D = smith_normal_form(A, domain=ZZ)
    return tuple(abs(int(D[i,i])) for i in range(min(D.shape)) if D[i,i])


counts = 0
for M,L in product(range(2, 12), range(2, 12)):
    target = set(product(range(M), range(L)))
    for ell in range(L):
        pairs = {(r//L, (ell+r%L)%L) for r in range(M*L)}
        assert pairs == target
        counts += 1
# X selects the same first coordinate line in both D bins.
X = Matrix([[1,0],[0,0],[0,1],[0,0]])
G = Matrix([[1,0],[0,1],[1,0],[0,1]])
Q = Matrix([[1,0,0,0],[0,1,0,0],[0,0,0,1],[0,0,1,0]])
assert smith(X.row_join(G)) == (1,1,1)
assert smith(X.row_join(Q*G)) == (1,1,1,1)
assert Q*Q == Matrix.eye(4)
print(f"{counts} exact finite digit checks; crossed graph ranks 3 and 4 with unit pivots.")
