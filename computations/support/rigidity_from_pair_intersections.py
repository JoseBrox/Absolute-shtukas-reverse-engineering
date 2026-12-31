"""Exact examples for AP-007.34x8j13, Arithmetic rigidity from pair intersections.

Run under Python 3.10+ and SymPy 1.14 with assertions enabled.
All matrices and all tests of equality use exact arithmetic. The first
construction works on the exterior algebra, then changes to the ordered
integral Clifford basis before taking any Smith form or lattice volume.
"""

from itertools import combinations, permutations

from sympy import (Matrix, Rational as Q, ZZ, diag, eye, kronecker_product,
                   zeros)
from sympy.matrices.normalforms import smith_normal_form


def det(a):
    return a.det(method="domain-ge")


def elementary(a):
    s = smith_normal_form(a, domain=ZZ)
    return [abs(i) for i in s.diagonal() if i]


def exterior_model(m, extended):
    """Return left actions, unscaled Gram matrix, axes and graphs."""
    r = m + int(extended)
    d = 2**r
    g = (eye(r) + Matrix.ones(r, r))/2
    if extended:
        g[r-1, r-1] = 2
        for i in range(r-1):
            g[i, r-1] = g[r-1, i] = 1

    words = [[i for i in range(r) if mask & (1 << i)] for mask in range(d)]
    metric = Matrix([[det(g.extract(u, v)) if len(u) == len(v) else 0
                      for v in words] for u in words])
    # Exterior insertion plus contraction in the nonorthonormal basis.
    generators = []
    for i in range(r):
        op = zeros(d)
        for mask, w in enumerate(words):
            if i not in w:
                op[mask | (1 << i), mask] = (-1)**sum(j < i for j in w)
            for k, j in enumerate(w):
                op[mask ^ (1 << j), mask] = (-1)**k*g[i, j]
        generators.append(op)

    frame = eye(d)
    for mask, w in enumerate(words):
        v = eye(d)[:, 0]
        for j in reversed(w):
            v = generators[j]*v
        frame[:, mask] = v
    assert det(frame) == 1
    inv = frame.inv()
    left = [inv*x*frame for x in generators]
    assert all(v.is_Integer for op in left for v in op)
    for i, a in enumerate(left):
        for j, b in enumerate(left):
            assert a*b + b*a == 2*g[i, j]*eye(d)

    z = left[-1]/2 if extended else sum(left, zeros(d))/(m+1)
    gram = frame.T*metric*frame*(eye(d)-z)
    assert gram == gram.T and gram.is_positive_definite
    x = eye(d).extract(range(d), [i for i, w in enumerate(words) if len(w) % 2 == 0])
    y = left[0]*x
    marks = [x, y] + [x+a*x for a in left[:m]]
    assert all(abs(det(a.row_join(b))) == 1 for a, b in combinations(marks, 2))
    return left, gram, marks


def projection(x, y):
    return x*x.row_join(y).inv()[:x.cols, :]


def fourth(marks):
    x, y, d, g = marks
    p = projection(x, y)
    return p*projection(d, x)*projection(y, x)*projection(g, y)*p


def two_quadruples():
    left, gram, marks = exterior_model(2, True)
    t = fourth(marks)
    x, y = marks[:2]
    assert t*x == left[0]*left[1]*x and t*y == zeros(8, 4)
    assert t*t - t + projection(x, y) == zeros(8)
    kron = kronecker_product
    a = kron(t, eye(8)) - kron(eye(8), t)
    assert elementary(a) == [1]*40
    assert elementary(14*a) == [14]*40
    # Compute the primitive kernel independently of the Hermitian description.
    k = Matrix.hstack(*a.nullspace())
    assert k.shape == (64, 24) and elementary(k) == [1]*24
    gram2 = kron(gram, gram)
    sq_volume = det(k.T*gram2*k)/det(gram)**6
    assert sq_volume == (2**4 * 3**6)**2
    print("Two quadruples: rank 40, primitive kernel rank 24, volume 11664.")


def shears():
    # Finite five-mark lattice: two copies with determinant-one relative scaling.
    left, gram, marks = exterior_model(3, False)
    x, y = marks[:2]
    d, r = x.rows, x.cols
    xx, yy = diag(x, x), diag(y, y)
    # Choose the shears on the integral axis, using independent upper entries.
    hs = [eye(r), 3*eye(r), 9*eye(r)]
    doubled = [xx, yy] + [
        Matrix.vstack(a.row_join(y*h), zeros(d, r).row_join(a))
        for a, h in zip(marks[2:], hs)]
    assert all(abs(det(a.row_join(b))) == 1 for a, b in combinations(doubled, 2))
    p = {(i, j): projection(doubled[i], doubled[j])
         for i, j in permutations(range(5), 2)}
    count = 0
    for i, j, k, l in permutations(range(5), 4):
        t = p[i, j]*p[k, i]*p[j, i]*p[l, j]*p[i, j]
        err = t*t - t + p[i, j]
        assert err.rank() == r and err*err == zeros(2*d)
        count += 1
    # Compare squared volumes in each graph with the unsheared copies.
    for a, b in zip(marks[2:], doubled[2:]):
        old = det(a.T*gram*a)**2
        ratios = []
        for n in (1, 2, 4, 8, 16, 32):
            h = diag(gram/n**2, gram*n**2)
            ratios.append(det(b.T*h*b)/old)
        assert all(x > y > 1 for x, y in zip(ratios, ratios[1:]))
        assert ratios[-1] < Q(1001, 1000)
    # The second example changes all graph multipliers at one prime.
    scaled = [x+2*a*x for a in left]
    for a, b in combinations(scaled, 2):
        assert elementary(a.row_join(b)) == [1]*r+[2]*r
    print(f"Shears: all {count} ordered quadruples have rank fraction 1/4.")

def determinant_cases():
    _, g, marks = exterior_model(1, True)
    p = [x*(x.T*g*x).inv()*x.T*g for x in marks]
    s = [2*u-eye(4) for u in p]
    assert all(a*b+b*a == zeros(4) for a, b in combinations(s, 2))

    # Rotate within each of three blocks of two repeated names.
    rot = Matrix([[3, -4], [4, 3]])/5
    pairs = Matrix([[1, 0, 1, 0, 0, 0],
                    [0, 0, 0, 1, 1, 0],
                    [0, 1, 0, 0, 0, 1]])
    a = pairs*diag(rot, rot.T, rot)
    b = diag(*(x for x in marks for _ in range(2)))
    assert a*a.T == 2*eye(3)
    assert abs(det(kronecker_product(a, eye(4))*b)) == 1
    t = eye(6)-a.T*a
    y = kronecker_product(t, eye(4))*diag(*(x for x in s for _ in range(2)))
    assert y**4 == -eye(24)
    assert det(eye(24)-y) == 2**6

    # An equality for which strictly positive scalings do not attain the infimum.
    a = Matrix([[1, 1, 1, 0], [0, 0, 1, 1]])
    b = diag(*(marks[:2]*2))
    assert abs(det(kronecker_product(a, eye(4))*b)) == 1
    minors = [det(a[:, list(idx)])**2 for idx in combinations(range(4), 2)]
    assert minors == [0, 1, 1, 1, 1, 1]
    for v in (1, Q(1, 10), Q(1, 1000)):
        assert det(a*diag(1, 1, v, v)*a.T)/v == 4+v

    # Two families with commuting reflections. The mixed matching is strict.
    kron = kronecker_product
    b = diag(*(kron(x, eye(4)) for x in marks[:2]),
             *(kron(eye(4), x) for x in marks[:2]))
    big_s = diag(*(kron(x, eye(4)) for x in s[:2]),
                 *(kron(eye(4), x) for x in s[:2]))
    for u, v, w in [(3, 4, 5), (5, 12, 13), (8, 15, 17)]:
        a = eye(2).row_join(Matrix([[u, -v], [v, u]])/w)
        assert a*a.T == 2*eye(2)
        assert (a.T*a).diagonal() == Matrix([[1, 1, 1, 1]])
        value = abs(det(kron(a, eye(16))*b))
        assert value == Q(u*v, w*w)**8 < 1
        t = eye(4)-a.T*a
        y = kron(t, eye(16))*big_s
        assert det(eye(64)-y) == 2**16*value**2
        assert 64+(y**4).trace() > 0
    print("Determinants: rotated pairs, boundary equality and three strict cross arrays.")


def finite_angles():
    """Recover the centered fourth-moment identity at unequal angles."""
    families = []
    for m in (1, 2, 3):
        _, g, marks = exterior_model(m, False)
        s = [2*x*(x.T*g*x).inv()*x.T*g-eye(g.rows) for x in marks]
        lam = -Q(1, m+1)
        for i, j in permutations(range(m+2), 2):
            a, b = s[i], s[j]
            ident = eye(g.rows)
            assert a*b+b*a == 2*lam*ident
            h = b-lam*a
            assert h*h == (1-lam**2)*ident and a*h+h*a == zeros(g.rows)
            assert det(ident-a*b) == (2*(1-lam))**(g.rows//2)
        families.append((s, lam, g))

    (r, x, p), (s, y, q) = families[:2]
    kron = kronecker_product
    g = kron(p, q)
    d = g.rows
    reflection = diag(*(kron(a, eye(q.rows)) for a in r[:2]),
                      *(kron(eye(p.rows), b) for b in s[:2]))
    l = kron(diag(x, x, y, y), eye(d))
    metric = kron(eye(4), g)

    def adjoint(a):
        return metric.inv()*a.T*metric

    exchange = diag(Matrix([[0, 1], [1, 0]]), Matrix([[0, -1], [-1, 0]]))
    cross = Matrix([[0, 0, 1, 0], [0, 0, 0, 1],
                    [1, 0, 0, 0], [0, 1, 0, 0]])
    v = Matrix([1, 2, -2, 3])
    mixed = eye(4) - 2*v*v.T/(v.T*v)[0]
    for i, t in enumerate([exchange, cross, mixed, mixed*Q(2, 3)]):
        a = kron(t, eye(d))*reflection
        a2 = a*a
        defect = 4*d + (a2*a2-4*l*a2+2*l*l).trace()
        w = a2+adjoint(a2)-2*l
        assert defect == 4*d - (adjoint(a2)*a2).trace() + (adjoint(w)*w).trace()/2
        assert (defect == 0) == (i == 0)
        assert defect >= d*(4-(t*t).trace())
        # Every odd block trace cancels separately in the exact system.
        a3 = a2*a
        for j in range(4):
            assert a3[j*d:(j+1)*d, j*d:(j+1)*d].trace() == 0
    print("Finite angles: three sizes and four heterogeneous fourth moments.")


def witnesses():
    # Axes generated by (1,0) and (1,p); the projection is not integral.
    # A full witness sends (a,b) to (a+b,pb) and reads a. Restrict the input
    # to the sublattice generated by (1,0),(0,p) and use its own modulus.
    for p in (2, 3, 5, 7):
        a = Matrix([[1, 1], [0, p]])
        assert elementary(a) == [1, p]
        for j in (1, 2):
            q = p**j
            old = {((r+s) % q, (p*s) % q, r)
                   for r in range(q) for s in range(q)}
            changed = {((r+s) % q, s, r)
                       for r in range(q) for s in range(q)}
            assert len(old) == len(changed) == q*q
            assert len({(x, y) for x, y, _ in old}) == q*q//p
            assert len({(x, y) for x, y, _ in changed}) == q*q
            zero_fibre = {v for x, y, v in old if (x, y) == (0, 0)}
            assert len(zero_fibre) == p
            assert {v for x, y, v in changed if (x, y) == (0, 0)} == {0}
    print("Witnesses: eight nonsplit reductions and their split sublattices.")


if __name__ == "__main__":
    two_quadruples()
    shears()
    determinant_cases()
    finite_angles()
    witnesses()
