#!/usr/bin/env python3
"""Exact degree-bounded check of the m=2 cyclic monodromy trace identity."""
def det(m):
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]


def adj(m):
    return [[m[1][1], -m[0][1]], [-m[1][0], m[0][0]]]


def mul(a, b):
    return [[sum(a[i][k]*b[k][j] for k in range(2))
             for j in range(2)] for i in range(2)]


def diag(a, b):
    return [[a, 0], [0, b]]


def trace(m):
    return m[0][0] + m[1][1]


def tests(q):
    x = [q**i for i in range(1, 7)]
    def Q2(t):
        return (t-x[2])*(t-x[3])

    d1 = diag(Q2(x[0]), Q2(x[1]))
    d3 = diag(Q2(x[4]), Q2(x[5]))
    # W = L/(x_6-x_5), and the scalar denominator cancels.
    L = [[x[5]-u, u-x[4]] for u in x[:2]]
    num = mul(mul(mul(d1, L), adj(d3)), adj(L))
    den = det(d3)*det(L)
    claimed = -(q*q+q+1)*(q**4+2*q**3+2*q+1)
    assert q**7*trace(num) == claimed*den
    assert q**8*det(d1) == det(d3)


# Trace cross-multiplied difference has degree at most 40:
# deg d1 <=7, d3 <=12 and det(d3) <=22, deg L <=6.
# The second difference has degree at most 22:
# deg det(d1) <=14, deg det(d3) <=22.
for q in range(41):
    tests(q)
print("41 exact integer checks for each of two degree-bounded polynomial identities")
