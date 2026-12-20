"""Integer Smith checks for AP-007.12e. Requires SymPy, no input files."""

from sympy import (
    Matrix, Poly, ZZ, diag, eye, factor_list, prod, resultant, symbols, zeros,
)
from sympy.matrices.normalforms import smith_normal_form

s, t = symbols("s t")


def degree(f):
    terms = Poly(f, s, t).terms()
    degrees = {i+j for (i, j), c in terms if c}
    assert len(degrees) == 1
    return degrees.pop()


def sylvester(A, e, h, j):
    """S_(jd-1)^n + S_(e-1)^n -> S_(jd+e-1)^n."""
    b, n = degree(h)*j, A.rows
    target = b+e
    matrix = zeros(target*n)

    def put(poly, width, row, col):
        for (u, v), a in Poly(poly, s, t).terms():
            if not a:
                continue
            assert u+v == target-width
            for k in range(width):
                matrix[row+v+k, col+k] = a

    for r in range(n):
        for l in range(n):
            put(A[r, l], b, r*target, l*b)
        put(h**j, e, r*target, b*n+r*e)
    return matrix


def invariants(M):
    a = smith_normal_form(M, domain=ZZ).diagonal()
    return sum(int(z == 0) for z in a), abs(prod(z for z in a if z))


def homogeneous_resultant(h, g):
    u = next(k for k in range(degree(h)+degree(g)+1)
             if (h*g).subs({s: 1, t: k}))
    # The substitution has determinant -1 and avoids both leading zeros.
    return abs(resultant(h.subs({s: t, t: u*t+1}, simultaneous=True),
                         g.subs({s: t, t: u*t+1}, simultaneous=True), t))


def audit(A, e, h, limit):
    f = A.det().expand()
    assert degree(f) == A.rows*e
    rem, common = f, 0
    for q, power in factor_list(f, s, t)[1]:
        if Poly(h, s, t).rem(Poly(q, s, t)).is_zero:
            rem = Poly(rem, s, t).exquo(Poly(q**power, s, t)).as_expr()
            common += degree(q)*power
    expected = homogeneous_resultant(h, rem)
    values = [invariants(sylvester(A, e, h, j)) for j in range(1, limit+1)]
    start = next(i for i, (q, _) in enumerate(values) if q == common)
    assert start+2 <= limit
    constant = expected**(start+1)//values[start][1]
    assert constant >= 1
    for j in range(start+1, limit+1):
        q, torsion = values[j-1]
        assert q == common and torsion*constant == expected**j
    return expected, constant, values


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    cases = 0
    M = Matrix([[8*t-7*s, 14*(t-s), 0],
                [2*(t-s), 4*(t-s), s],
                [14*(t-s), 28*(t-s), 0]])
    for h, torsion, residue in [(t, 7, 4), (t-s, 1, 28), (s, 4, 7)]:
        value, correction, terms = audit(M, 1, h, 5)
        assert (value, correction, terms[0]) == (28, residue, (1, torsion))
        cases += 1
    for p in (2, 3, 5, 7):
        for a in range(4):
            A = Matrix([[p*s, t], [p**a*t, 0]])
            value, correction, terms = audit(A, 1, t, 5)
            assert terms[0] == (1, p) and terms[1] == (2, p if a else 1)
            assert value == p**a and correction == (p**(2*a-1) if a else 1)
            cases += 1
    q = t**2 - 2*s**2
    for A, e in [(M, 1), (diag(M, s*eye(2)), 1),
                 (Matrix([[6*s**2, q], [10*q, 0]]), 2),
                 (Matrix([[2*t**2 + 3*s**2, s*t], [0, 3*(t-s)**2]]), 2)]:
        for h in (t*(t-s), s*t*(t-s), t**2*(t-s), q, q**2, 2*t**2 + 3*s**2,
                  2*t**3 + 3*s**3, 6*t**2 + 5*s*t + 6*s**2):
            audit(A, e, h, 4)
            cases += 1
    print(cases, "families passed, including repeated, shared and nonmonic tests.")


if __name__ == "__main__":
    main()
