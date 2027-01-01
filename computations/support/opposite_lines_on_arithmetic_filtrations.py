#!/usr/bin/env python3
"""AP-007.34x8j29a. Python 3.11+, standard library only.

The finite calculation used in the nonsquare theorem is enumerate_traces().
The remaining routines check the reduction and other portions independently.
Every comparison is exact. The list of finite flag examples is not a model
of the limiting arithmetic object.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import gcd, isqrt

counts = Counter()


def enumerate_traces():
    """Enumerate possible quadratics using the two discriminant formulas."""
    results = []
    for real in (True, False):
        out = set()
        for n in range(1, 5 if real else 4):
            for u in range(-19999, 20000):
                if real:
                    A, B = 24*n, 6*n*n-6*u*u
                    C = 3*n*n*u-6*n*u*u-u**3
                    q0 = 18*u*u+24*n*u+110*n*n
                    remainder = -7872*n**3*u-11776*n**4
                else:
                    A, B = 12*n, 18*n*u-3*n*n-6*u*u
                    C = 6*n*u*u-3*n*n*u-2*u**3
                    q0 = 18*u*u-30*n*u-7*n*n
                    remainder = -96*n**3*u+32*n**4
                D = B*B-4*A*C
                assert 9*D == q0*q0+remainder
                counts["bounded discriminants"] += 1
                if D < 0 or isqrt(D)**2 != D:
                    continue
                for sign in (-1, 1):
                    c, r = divmod(-B+sign*isqrt(D), 2*A)
                    if c <= 0 or r:
                        continue
                    assert A*c*c+B*c+C == 0
                    if real:
                        f = 2*c+u
                        b, odd = divmod(4*c+n-f, 2)
                        if odd:
                            continue
                        d = -f
                        assert -(4*c-2*b+d) == n
                    else:
                        f = c+u
                        b, d = f+c-n, f
                        if b < 0 or b*b >= 4*c*f:
                            continue
                        assert c-b+d == n
                    if f <= 0 or gcd(c, b, d) != 1:
                        continue
                    assert d*((d+3*c)**2-3*b*b) == 4*c**3
                    out.add((n, u, c, b, f))
        results.append(out)
    assert results == [{(1, 3, 3, 2, 9)}, set()]
    assert 7872*64*20000+11776*256 < 33*20000**2
    assert 30*4*20000+110*16 < 20000**2
    print("Primitive quadratic candidates", results)
    return results


def small_search():
    """Start instead with the norm equation for small leading coefficients.

    All roots of the norm equation in both cases are covered in the necessary
    small-value ranges. Solve for b^2 after choosing c and the signed constant.
    """
    out = [set(), set()]
    for c in range(1, 401):
        # If b>=0 in the imaginary case then |l|<=2. In the real
        # case of interest 2<l<1+sqrt(5), -sqrt(3)<l'<0.
        for d in range(-6*c, 4*c+1):
            if d == 0 or 4*c**3 % d:
                continue
            b2, rem = divmod((d+3*c)**2-4*c**3//d, 3)
            if rem or b2 < 0 or isqrt(b2)**2 != b2:
                continue
            for b in {isqrt(b2), -isqrt(b2)}:
                if gcd(b, c, d) != 1:
                    continue
                assert d*((d+3*c)**2-3*b*b) == 4*c**3
                counts["direct primitive norm equations"] += 1
                if d < 0:
                    n = 2*b-d-4*c
                    if 1 <= n <= 4:
                        out[0].add((n, -d-2*c, c, b, -d))
                elif b >= 0 and b*b < 4*c*d:
                    n = c-b+d
                    if 1 <= n <= 3:
                        out[1].add((n, d-c, c, b, d))
    return out


class Quad:
    """Rational operations in Q(sqrt(7)) for the isolated quadratic."""
    def __init__(self, a=0, b=0):
        self.a, self.b = Q(a), Q(b)

    def __add__(self, x):
        if not isinstance(x, Quad):
            x = Quad(x)
        return Quad(self.a+x.a, self.b+x.b)

    __radd__ = __add__

    def __mul__(self, x):
        if not isinstance(x, Quad):
            x = Quad(x)
        return Quad(self.a*x.a+7*self.b*x.b, self.a*x.b+self.b*x.a)

    __rmul__ = __mul__

    def __eq__(self, x):
        if not isinstance(x, Quad):
            x = Quad(x)
        return (self.a, self.b) == (x.a, x.b)

    def positive(self):
        if self.b >= 0:
            return self.a > 0 or self.a*self.a < 7*self.b*self.b
        return self.a > 0 and self.a*self.a > 7*self.b*self.b


def candidate():
    a, b = [Quad(Q(1, 3), Q(s*2, 3)) for s in (1, -1)]
    for t in (a, b):
        assert 3*t*t == 2*t+9
        y = t*t*t+(-3)*t
        assert 28*(y+(-2))*(y+(-2)) == (y+2)*(y+2)
        assert 28*t*t == (9+t)*(9+t)
    assert (a+(-2)).positive() and (b+2).positive()
    assert ((-1)*b).positive() and (3+(-1)*b*b).positive()
    # Absolute F(2) is 1. The ratio squared must exceed 3.
    num, den = 2*a, (a+2)*(2+b)
    assert (num*num+(-3)*den*den).positive()
    assert 3*5**2 > 2**6  # example with M=16
    assert 7**85 < 2**270  # sign for 196 marks
    # 3^(3/2)*2^4 > exp(4.416) using a rational upper bound.
    x = Q(8832, 1000)
    term = total = Q(1)
    for j in range(1, 65):
        term *= x/j
        total += term
    assert total+term*x/(65-x) < 27*2**8

class Spaces:
    """Subspaces of F_p^n, labelled by their actual vectors."""

    def __init__(self, p, n):
        self.p, self.n = p, n
        self.zero = frozenset({(0,)*n})
        self.X = frozenset(product(range(p), repeat=n))
        ranks = {p**k: k for k in range(n+1)}
        self.lines = {self.span(v) for v in self.X - self.zero}
        levels = [{self.zero}, self.lines]
        while len(levels) <= n:
            levels.append({self.join(U, V) for U in levels[-1]
                           for V in self.lines if not V <= U})
        self.spaces = [U for level in levels for U in
                       sorted(level, key=lambda a: sorted(a))]
        self.rank = {U: ranks[len(U)] for U in self.spaces}
        self.r = self.rank.__getitem__
        assert levels[n] == {self.X}

    def span(self, *vectors):
        p = self.p
        return frozenset(tuple(sum(x*y for x, y in zip(coef, col)) % p
                               for col in zip(*vectors))
                         for coef in product(range(p), repeat=len(vectors)))

    @lru_cache(maxsize=None)
    def join(self, U, V):
        return frozenset(tuple((x+y) % self.p for x, y in zip(a, b))
                         for a in U for b in V)


def flag(S, items):
    """Pairs (height, cumulative upper subspace) in decreasing height."""
    result = []
    prev = S.zero
    for t, A in items:
        assert prev <= A
        if prev == A:
            continue
        if result:
            assert result[-1][0] >= t
            if result[-1][0] == t:
                result.pop()
        result.append((Q(t), A))
        prev = A
    assert prev == S.X
    return tuple(result)


def step(S, x, t):
    return next((A for h, A in reversed(x) if h >= t), S.zero)


def integral(S, x, f):
    prev, total = S.zero, Q(0)
    for t, A in x:
        total += t*(f(A)-f(prev))
        prev = A
    return total


def pairing(S, x, z):
    return integral(S, x, lambda A: integral(S, z, lambda B: S.r(A & B)))


def distance2(S, x, z):
    return pairing(S, x, x)+pairing(S, z, z)-2*pairing(S, x, z)


def intervals(points):
    a = sorted(set(points))
    return list(zip(a, a[1:]))



def flags_and_indices():
    """Exhaust the two-step chains, including competitors mixing both axes."""
    F, G = Spaces(2, 2), Spaces(2, 4)
    s = Q(7, 3)
    t = Q(-5, 2)

    @lru_cache(maxsize=None)
    def block(A, B):
        return frozenset(a+b for a in A for b in B)

    def coordinates(Y):
        return (frozenset(y[:2] for y in Y), frozenset(y[2:] for y in Y))

    W, V = block(F.X, F.zero), block(F.zero, F.X)

    def embed(x):
        return flag(G, [(s, block(step(F, x, s), F.zero)),
                        (0, block(step(F, x, 0), F.X)), (t, G.X)])

    small = [flag(F, [(s, P), (0, U), (t, F.X)])
             for P in F.spaces for U in F.spaces if P <= U]
    targets = [(x, embed(x)) for x in small]
    for x, X in targets:
        for y, Y in targets:
            assert distance2(F, x, y) == distance2(G, X, Y)
            counts["embedded pairs"] += 1
        # The old change is reduction modulo a line, and the scalar
        # exponents on the first and auxiliary positions are 3 and 5.
        for K in F.lines:
            q = lambda A: F.r(A)-F.r(A & K)
            for u in (s, 0, t):
                A, Y = step(F, x, u), step(G, X, u)
                for both in (True, False):
                    N = block(K, K if both else F.X)
                    shift = 3 if both else 5
                    total = G.r(Y)-G.r(Y & N) + 3*G.r(Y & W)+shift*G.r(Y & V)
                    residual = (q(F.X) if both else 0)+shift*F.r(F.X)
                    assert total == q(A)+3*F.r(A)+(u <= 0)*residual
                    counts["ordered profiles"] += 1
    for A in G.spaces:
        a = coordinates(A & W)[0]
        u = coordinates(A)[1]
        assert F.r(a)+F.r(u) == G.r(A)
        for B in G.spaces:
            if not A <= B:
                continue
            b = coordinates(B)[0]
            v = coordinates(B & V)[1]
            assert a <= b and F.r(b)+F.r(v) == G.r(B)
            z = flag(G, [(s, A), (0, B), (t, G.X)])
            y = flag(F, [(s, a), (0, b), (t, F.X)])
            extra = s*s*F.r(u)+t*t*(F.r(F.X)-F.r(v))
            assert pairing(G, z, z) == pairing(F, y, y)+extra
            for x, X in targets:
                slack = distance2(G, z, X)-distance2(F, y, x)-extra
                assert slack >= 0
                counts["distance comparisons"] += 1
                counts["strict comparisons"] += (slack > 0)
    assert counts["strict comparisons"] > 0


def local():
    """Keep actual tensor words and the actual image in the ambient cap."""
    for p, c, k in product((2, 3, 5, 7), range(1, 4), range(1, 8)):
        for u in range(1, p):
            # w=(1,0) and v=(u,p^c). The only nonzero minor of a
            # given type uses the pure w row and one nonpure word.
            v = (u, p**c)
            col = [1]
            for _ in range(k):
                col = [a*b for a in col for b in v]
            assert col[0] == u**k
            assert gcd(*col[1:]) == p**c
            assert all(x % p**c == 0 for x in col[1:])
            assert (p**c)**k == p**(k*c)
            counts["tensor columns"] += 1
        sine2 = Q(9, 25)
        full2 = 1-(1-sine2)**k
        assert (full2 == sine2**k) == (k == 1)
        for l in range(1, 9):
            assert 1-(1-(sine2**k)**l) == sine2**(k*l)
    for p, k in product((2, 3), (1, 2, 3)):
        mod = p**k
        graphs = set()
        for u in range(mod):
            graph = frozenset((i, -u*i % mod) for i in range(mod))
            if gcd(p, u) == 1:
                assert len({b for a, b in graph}) == mod
                graphs.add(graph)
            else:
                assert (mod//p, 0) in graph
        assert len(graphs) == mod-mod//p
        if mod == 9:
            for graph in graphs:
                assert {(16*a % mod, b) for a, b in graph} != graph
    for p in (2, 3, 5):
        for b in range(5):
            for d in (1, 2, 3, 5):
                for M in ([(1, p), (0, p)], [(p, 1), (1, p+1)],
                          [(p, p), (1, 1)], [(p*p, p), (0, 0)]):
                    def raw(depth, shift):
                        # Separate source coordinates, including a nonprimitive
                        # restriction. Enumerate images without saturation.
                        n = p**depth
                        columns = [tuple(p**shift*x % n for x in col) for col in M]
                        img = {(0, 0)}
                        for x, y in columns:
                            order = n//gcd(n, x, y)
                            img = {((r+i*x) % n, (s+i*y) % n)
                                   for r, s in img for i in range(order)}
                        return img
                    shifted = raw(b, d)
                    assert shifted == {(r*p**d, s*p**d)
                                       for r, s in raw(max(b-d, 0), 0)}
                    counts["ambient image identities"] += 1
        for b in range(1, 4):
            kernel = {i for i in range(p**b) if p*i % (p**b) == 0}
            after = {i % (p**b) for i in range(p**(b+1))
                     if p*i % (p**(b+1)) == 0}
            assert after == {0} < kernel


def rational():
    for c in range(2, 81):
        for b in range(6*c+1):
            if gcd(b, c) != 1:
                continue
            t = Q(b, c)
            B = (1/abs(t-2)+1/abs(t+2))/2
            assert B/c <= Q(4, 7) and 3*B**2 < c**2
            y = t**3-3*t
            assert y.denominator == c**3
            # Factor T^3-3T-Y, including the leading content test.
            assert gcd(c*c, b*c, b*b-3*c*c) == 1
            for T in (Q(2), Q(-2)):
                assert T**3-3*T-y == (T-t)*(T*T+t*T+t*t-3)
                assert T*T+t*T+t*t-3 == (t+T/2)**2
            counts["rational trace checks"] += 1
    for j in range(1000):
        v = 7+48*j
        y = 2-Q(4, v+1)
        assert y.denominator == 2+12*j
        assert isqrt(v)**2 != v and (v-1) % 3 == 0
        assert 3*(4*v)**2 < (8*(v+1))**2
    for v in range(1, 151):
        for u in range(-150, 151):
            if not u or v == u or gcd(u, v) != 1:
                continue
            assert gcd(v-u, 2*(v+u)) == gcd(4, v-u)
            Y = Q(2*(v+u), v-u)
            assert abs(Y**2-4) == Q(16*abs(u)*v, (v-u)**2)
            counts["cubic content checks"] += 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    assert enumerate_traces() == small_search()
    candidate()
    rational()
    local()
    flags_and_indices()
    for name in sorted(counts):
        print(name, counts[name])
