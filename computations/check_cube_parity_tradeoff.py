"""Exact controls for flip-invariant half flags and both parity projections."""
from sympy import ZZ, zeros
from sympy.matrices.normalforms import smith_normal_form


def smith(A):
    D = smith_normal_form(A, domain=ZZ)
    return tuple(abs(int(D[i, i])) for i in range(min(D.shape)) if D[i, i])


def check(n, t):
    n2 = n * n
    d = 2 * n2
    m = n * (n - 1)
    F = zeros(2 * d, 2 * d)
    for k in range(m):
        F[2*k, 2*k + 1] = F[2*k + 1, 2*k] = 1
    for i in range(2*m, d):
        F[i, i] = 1
    for k in range(n2):
        i = d + 2*k
        F[i, i + 1] = F[i + 1, i] = 1
    assert F[:d,:d].trace() == 2*n and F[d:,d:].trace() == 0
    A = zeros(2*d, d)
    for j in range(2*m):
        A[j, j] = A[d+j, j] = 1
    U = zeros(d, d)
    for k in range(m + n - t):
        U[2*k, 2*k + 1] = U[2*k + 1, 2*k] = 1
    for j in range(2*(m+n-t), d):
        U[j, j] = 1
    e = 2*m
    for k in range(n):
        j = 2*(m+k)
        if k < n-t:
            A[e, j] = A[e, j+1] = 1
            A[d+j, j] = A[d+j+1, j+1] = 1
            e += 1
        else:
            A[e, j] = A[e+1, j+1] = 1
            A[d+j, j] = A[d+j+1, j] = 1
            e += 2
    assert F*A == A*U
    assert smith(A) == (1,)*d
    assert smith(A[:d,:]) == (1,)*(d-(n-t))
    assert smith(A[d:,:]) == (1,)*(d-t)


for n in range(1, 5):
    for t in range(n+1):
        check(n, t)
print("14 exact primitive projection pairs for the sharp parity tradeoffs.")
