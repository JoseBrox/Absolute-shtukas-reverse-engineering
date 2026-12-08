#!/usr/bin/env python3
"""Exact arithmetic checks for AP27; no computation in Fontaine period rings."""
from fractions import Fraction as F


def vp(a, p):
    if not a:
        return float('inf')
    n, d = abs(a.numerator), a.denominator
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    while d % p == 0:
        d //= p
        v -= 1
    return v


def bound(p, e, r):
    j, best = 1, 0
    while True:
        power = p**j
        best = max(best, r*j - power//e)
        if power >= e*r:
            return best
        j += 1


def case(p, e, r, shape, steps):
    # Q[pi]/(pi^e-p), Eisenstein local valuation. Sparse coordinates.
    def scalar(a):
        return {0: F(a)} if a else {}

    def add(a, b):
        out = a.copy()
        for i, x in b.items():
            out[i] = out.get(i, F(0)) + x
            if not out[i]:
                del out[i]
        return out

    def neg(a):
        return {i: -x for i, x in a.items()}

    def mul(a, b):
        out = {}
        for i, x in a.items():
            for j, y in b.items():
                q, s = divmod(i+j, e)
                out = add(out, {s: x*y*p**q})
        return out

    def val(a):
        return min((e*vp(x, p)+i for i, x in a.items()), default=float('inf'))

    def mm(A, B):
        return tuple(add(mul(A[2*i], B[j]), mul(A[2*i+1], B[2+j]))
                     for i in range(2) for j in range(2))

    def mv(A):
        return min(map(val, A))

    def diff(A, B):
        return tuple(add(a, neg(b)) for a, b in zip(A, B))

    def det(A):
        return add(mul(A[0], A[3]), neg(mul(A[1], A[2])))

    Z, O = scalar(0), scalar(1)
    I = (O, Z, Z, O)
    C = (O, Z, Z, scalar((-p)**r))
    Ci = (O, Z, Z, scalar(F(1, (-p)**r)))
    Cp = Cpi = Ap = Api = I
    Xold = Yold = I
    c = bound(p, e, r)
    for j in range(1, steps+1):
        q, s = divmod(p**j, e)
        u = {s: F(p**q)}
        E = p**(p**j)-p
        D = (O, Z, Z, scalar(E**r))
        Di = (O, Z, Z, scalar(F(1, E**r)))
        P, Pi = (O, u, Z, O), (O, neg(u), Z, O)
        Q, Qi = (O, Z, u, O), (O, Z, neg(u), O)
        if shape == 'mixed':
            A, Ai = mm(mm(P, D), Q), mm(mm(Qi, Di), Pi)
        else:
            A, Ai = mm(D, P), mm(Pi, Di)
        assert mm(A, Ai) == I and mm(Ai, A) == I
        assert mv(A) >= 0 and mv(Ai) >= -e*r
        assert mv(diff(A, C)) >= p**j
        Cp, Cpi = mm(Cp, C), mm(Ci, Cpi)
        Ap, Api = mm(Ap, A), mm(Ai, Api)
        # X_j = C^j A_j^-1 ... A_1^-1; inverse in reverse order.
        X, Y = mm(Cp, Api), mm(Ap, Cpi)
        assert mm(X, Y) == I and mm(Y, X) == I
        assert mv(diff(X, Xold)) >= p**j-e*r*j
        assert mv(diff(Y, Yold)) >= p**j-e*r*j
        assert mv(X) >= -e*c and mv(Y) >= -e*c
        assert val(det(X)) == 0 and val(det(Y)) == 0
        Xold, Yold = X, Y
    return min(mv(Xold), mv(Yold))


def main():
    count = 0
    for p in (2, 3, 5, 7, 11):
        for e in (1, 2, 3, 6, 12, 48):
            for r in range(1, 101):
                c = bound(p, e, r)
                assert c == max(0, *(r*j - p**j//e for j in range(1, 31)))
                assert (c == 0) == (e*r <= p or (e*r > p and r <= p//e))
                count += 1
    products = 0
    for p in (2, 3, 5, 7):
        for e in (1, 2, 3, 6, 48):
            for r in (1, 2, 3, 5, 8):
                for shape in ('mixed', 'upper'):
                    case(p, e, r, shape, 3)
                    products += 3
    assert case(2, 1, 3, 'upper', 4) == -2
    print(f'{count} exact bound checks; {products+4} matrix-product stages; '
          'sharp synthetic example p=2,e=1,r=3: exponent 2')


if __name__ == '__main__':
    main()
