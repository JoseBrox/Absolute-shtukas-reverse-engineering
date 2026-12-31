"""Exact controls for AP-007.34x8j12, An integral degree for arbitrarily many directions.

Python 3.10+ and SymPy (tested with Python 3.12.14 and SymPy 1.14).
Use ordinary Python with assertions enabled. All arithmetic is exact.
Matrices of lattice generators store the generators as columns.
"""

from functools import cache
from itertools import combinations
from math import comb

from sympy import (Matrix, Rational as Q, ZZ, diag, eye, kronecker_product,
                   zeros)
from sympy.matrices.normalforms import smith_normal_form


def determinant(a):
    return a.det(method="domain-ge")


def columns(a, indices):
    return a.extract(range(a.rows), indices)


class Model:
    """Ordered monomials, Clifford matrices and the unscaled rational form."""

    def __init__(self, m, common=False):
        self.m = m
        self.n = n = m + int(common)
        self.d = d = 2**n
        self.common = common
        self.words = [tuple(i for i in range(n) if j & (1 << i))
                      for j in range(d)]
        index = {v: i for i, v in enumerate(self.words)}

        def polar(i, j):
            if common and max(i, j) == m:
                return 4 if i == j else 2
            return 2 if i == j else 1

        @cache
        def left_word(i, w):
            if not w or i < w[0]:
                return {(i, *w): 1}
            j, rest = w[0], w[1:]
            if i == j:
                return {rest: polar(i, i)//2}
            return {rest: polar(i, j),
                    **{(j, *u): -c for u, c in left_word(i, rest).items()}}

        self.left = []
        for i in range(n):
            matrix = zeros(d)
            for j, w in enumerate(self.words):
                for v, c in left_word(i, w).items():
                    matrix[index[v], j] = c
            self.left.append(matrix)

        @cache
        def scalar(w):
            if not w:
                return Q(1)
            if len(w) % 2:
                return Q(0)
            return sum((-1)**(j+1) * Q(polar(w[0], w[j]), 2)
                       * scalar(w[1:j] + w[j+1:]) for j in range(1, len(w)))

        self.base = Matrix([[scalar(u[::-1] + w) for w in self.words]
                            for u in self.words])
        for i, a in enumerate(self.left):
            assert a.T*self.base == self.base*a
            for j, b in enumerate(self.left):
                assert a*b + b*a == polar(i, j)*eye(d)
        z = (self.left[m]/2 if common else sum(self.left, zeros(d))/(m+1))
        self.gram = self.base * (eye(d) - z)
        self.even = columns(eye(d), [i for i in range(d) if i.bit_count() % 2 == 0])
        odd = self.left[0]*self.even
        self.marks = [self.even, odd] + [
            (eye(d)+a)*self.even for a in self.left[:m]]
        self.c2 = Q(2) if common else Q(2*(m+1), m+2)

    def right(self, seed):
        """Columns of right multiplication by seed."""
        result = []
        for word in self.words:
            v = seed
            for j in reversed(word):
                v = self.left[j]*v
            result.append(v)
        return Matrix.hstack(*result)

    def check(self):
        d, g = self.d, self.gram
        rho = 1 - 1/self.c2
        assert g == g.T and determinant(g) > 0
        for u in self.marks:
            assert determinant(u.T*g*u)**2 == determinant(g)*self.c2**(d//2)
        for u, v in combinations(self.marks, 2):
            assert abs(determinant(u.row_join(v))) == 1
            mixed = u.T*g*v
            assert mixed*(v.T*g*v).inv()*mixed.T == rho*(u.T*g*u)
        self.check_exchange()
        if d <= 8:
            self.check_row_metric()
        return comb(len(self.marks), 2)

    def check_exchange(self):
        # Extend the generator substitution multiplicatively, then shear.
        e = self.left[0]
        changed = [-e] + [v-e for v in self.left[1:self.m]]
        if self.common:
            changed.append(self.left[-1] - 2*e)
        vectors = []
        for word in self.words:
            v = eye(self.d)[:, 0]
            for i in reversed(word):
                v = changed[i]*v
            if len(word) % 2 == 0:
                v += e*v
            vectors.append(v)
        a = Matrix.hstack(*vectors)
        assert abs(determinant(a)) == 1
        assert a.T*self.gram*a == self.gram
        for i, u in enumerate(self.marks):
            j = {0: 2, 2: 0}.get(i, i)
            assert (a*u).row_join(self.marks[j]).rank() == self.d//2

    def check_row_metric(self):
        chosen = self.marks + self.marks[:1]
        b, d = len(chosen), self.d
        r = Matrix(b, b, lambda i, j: int(i == j) + min(i, j)+1)
        p = diag(*chosen)
        a = p.T*kronecker_product(r, self.gram)*p
        # Square the Gram determinant and remove the ambient scalar.
        left = determinant(a)**2 / determinant(self.gram)**b
        right = determinant(eye(b)+r)**(2*d) / 2**(b*d)
        assert left <= right


def replicate(small, large):
    """Integral copies by the parity-corrected right monomials."""
    d = small.d
    inc = eye(large.d)[:, :d]
    masks = range(0, large.d, d)
    maps = []
    for mask in masks:
        v = eye(large.d)[:, mask]
        if mask.bit_count() % 2:
            v = large.left[0]*v
        maps.append(large.right(v)*inc)
    assert abs(determinant(Matrix.hstack(*maps))) == 1
    return maps


def volume_ratio(m, w, r):
    # For rank exactly half of all rows this equals exp(4 D f).
    assert 2*w.cols == r.rows*m.d
    v = w.T*kronecker_product(r, m.gram)*w
    return determinant(v)**2 / determinant(m.gram)**r.rows


def check_restriction(small, large):
    copies = replicate(small, large)
    d = small.d
    sign = diag(*[(-1)**len(w) for w in small.words])
    j = small.right(eye(d)[:, 1])*sign
    assert j*j == -eye(d) and j.T*small.base*j == small.base
    e = small.left
    f = sum(((i+2)*x for i, x in enumerate(e)), zeros(d))
    u = small.even
    cases = [(u, eye(1)), ((eye(d)+f)*u, eye(1)),
             (eye(d).col_join(f+sign), Matrix([[3, 1], [1, 2]]))]
    for w, metric in cases:
        b = metric.rows
        lifted = Matrix.hstack(*(kronecker_product(eye(b), a)*w for a in copies))
        # Compressed J in the original basis times c_q. The scalar c_q
        # cancels after squaring. No matrix square roots are needed.
        comp = ((w.T*kronecker_product(metric, small.gram)*w).inv()
                * w.T*kronecker_product(metric, small.base*j)*w)
        delta = large.c2/small.c2 - 1
        factor = determinant(eye(w.cols)+delta*(eye(w.cols)+comp**2/small.c2))
        left = volume_ratio(large, lifted, metric)
        right = (volume_ratio(small, w, metric)*factor)**len(copies)
        assert left == right, (small.m, large.n, b, left, right)
    return len(cases)


def graph_marks(a):
    i = eye(a.rows)
    x = i.col_join(zeros(a.rows))
    y = zeros(a.rows).col_join(i)
    return x, y, x+y, i.col_join(a)


def companion(coeff):
    n = len(coeff)
    return eye(n)[:, 1:].row_join(-Matrix(coeff))


def check_arithmetic():
    t = companion([1, -1])
    inner = graph_marks(t)
    count = 0
    for h in range(5):
        a, b = 0, 2**h
        for k in range(6):
            assert b*b+a*b+a*a == 4**h * 7**k
            # Monic polynomials, constant coefficient first, leading one omitted.
            small = [1+b, a-1]
            wide = [1, b-2, 3+a-b, -a-2]
            for coeff in (small, wide):
                s = companion(coeff)
                scalar = graph_marks(s)
                if coeff == wide:
                    assert all(abs(determinant(x.row_join(y))) == 1
                               for x, y in combinations(scalar, 2))
                matrix = Matrix.hstack(*(kronecker_product(x, y)
                                         for x, y in zip(scalar, inner)))
                diag_smith = smith_normal_form(matrix, domain=ZZ).diagonal()
                actual = [abs(c) for c in diag_smith]
                expected = [1]*(matrix.rows-2)+[2**h, 2**h*7**k]
                assert actual == expected, (h, k, coeff, actual)
                count += 1
            a, b = b-2*a, -a-3*b
    print(f"Mixed integral matrices, Smith form checked: {count}")


def log_bounds(x):
    """Bounds by the first 20 terms after a power-of-two change of scale."""
    def local(y):
        w = (y-1)/(y+1)
        assert 0 <= w <= Q(1, 3)
        a = 2*sum(w**(2*i+1)/(2*i+1) for i in range(20))
        return a, a + 2*w**41/(41*(1-w*w))

    x, j = Q(x), 0
    while x < 1:
        x *= 2
        j -= 1
    while x > 2:
        x /= 2
        j += 1
    a, b = local(x)
    c, d = sorted(j*y for y in local(Q(2)))
    return a+c, b+d


def influence(k, t):
    return Q(k*comb(k-1, t-1), 2**(k-1))


def check_entropy():
    lo, hi = log_bounds(2)
    lo3, hi3 = log_bounds(3)
    c_lo, c_hi = lo - hi3/2, hi - lo3/2
    count = 0
    for k in (8, 36):
        for t in range(k//2+1, k+1):
            u = Q(sum(comb(k, s) for s in range(t, k+1)), 2**k)
            entropy_lo = -u*log_bounds(u)[1]-(1-u)*log_bounds(1-u)[1]
            b = influence(k, t)
            if k == 8:
                assert b*hi < Q(984, 1000)*(2*entropy_lo + u*(1-u))
            else:
                cap = Q(9992, 10000) if t == 19 else Q(990, 1000)
                assert b*c_hi < cap*entropy_lo
            count += 1
    assert influence(13, 7) < 3 and influence(25, 13) > 4
    assert influence(51, 26)*c_hi < lo + c_lo
    assert influence(147, 74)*c_lo/4 > Q(3484, 10000) > Q(3466, 10000) > hi/2
    print(f"Certified binomial thresholds: {count}, plus 4 majority tests")
    cases = (
        (145, c_lo, c_hi, 9987, 10017),
        (72, (lo3-hi)/2, (hi3-lo)/2, 9930, 10003),
        (24, lo/2, hi/2, 9857, 10073),
    )
    tests = 0
    for size, w_lo, w_hi, upper, lower in cases:
        for k in (size, size+1):
            stop = k+1 if k == size else k//2+2
            for t in range(k//2+1, stop):
                u = Q(sum(comb(k, s) for s in range(t, k+1)), 2**k)
                x, y = log_bounds(1/u), log_bounds(1/(1-u))
                b = influence(k, t)
                if k == size:
                    assert b*w_hi < 2*Q(upper, 10000)*(u*x[0] + (1-u)*y[0])
                else:
                    assert b*w_lo > 2*Q(lower, 10000)*(u*x[1] + (1-u)*y[1])
                tests += 1
    print(f"One-row feasibility, certified tail comparisons: {tests}")


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions for this check.")
    finite = {m: Model(m) for m in range(1, 6)}
    common = {m: Model(m, common=True) for m in range(1, 5)}
    pairs = sum(a.check() for a in (*finite.values(), *common.values()))
    print(f"Integral complementary pairs with angles checked: {pairs}")
    cases = 0
    for m in range(1, 4):
        for large in (finite[m+1], finite[m+2], common[m]):
            cases += check_restriction(finite[m], large)
    print(f"Exact compression determinant identities: {cases}")
    check_arithmetic()
    check_entropy()


if __name__ == "__main__":
    main()
