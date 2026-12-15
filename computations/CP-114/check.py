"""CP-114 exact checks. Python 3.12.16 and SymPy 1.14.0, assertions enabled."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, gcd, prod
from random import Random

from sympy import Matrix, ZZ, eye
from sympy.matrices.normalforms import smith_normal_form


def inv(A):
    if not A.rows or not A.cols:
        return []
    return [abs(int(x)) for x in smith_normal_form(A, domain=ZZ).diagonal() if x]


def marks():
    letters = list(product(range(2), repeat=4))

    def move(x, y, z, w):
        return (y, w if y else x, z ^ (x | y), x ^ w ^ (z if y else 0))

    def src(x, y, z, w):
        return (x | y, z), y, (y, x ^ z, w if not y else -1)

    def dst(x, y, z, w):
        return (x | y, z), x, (x, y ^ w, z if not x else -1)

    assert len({move(*a) for a in letters}) == 16
    for a, b in product(letters, repeat=2):
        for i in range(3):
            assert (src(*a)[i] == src(*b)[i]) == (dst(*move(*a))[i] == dst(*move(*b))[i])

    x, y, z, w = (eye(4)[:, i] for i in range(4))

    def diagram(t, m, target):
        a, b, _, _ = m
        if t == '+':
            U = [x, y]
        elif t == '-' or not (a or b):
            U = []
        else:
            U = [{(1, 0): y, (0, 1): x, (1, 1): x-y}[a, b]]
        J = x if target else y
        H = [J, y-w if target else x-z]
        if t == '+' or (t == '*' and (a if target else b)):
            H.append(z if target else w)
        V = [z]+U
        dims = []
        for g in [V, H, V+[J], V+H]:
            d = inv(Matrix.hstack(*g))
            assert prod(d) == 1
            dims.append(len(d))
        return dims

    for t, m in product('+-*', letters):
        a, b, c, d = m
        assert diagram(t, m, False) == diagram(t, (b, a, c, d), True)
    print("letter bijection and three partitions, 48 matched integral diagrams")


def graph():
    edges = list(combinations(range(4), 2))
    types = Counter()
    for bits in product(range(2), repeat=6):
        E = set(e for e, h in zip(edges, bits) if h)
        D = [sum(i in e for e in E) for i in range(4)]
        if 1 in D:
            continue
        masks = []
        for i in range(4):
            masks.append(set(range(1, 4)) if D[i] == 3 else
                         {a ^ b for a, b in set(edges)-E if i in (a, b)} if D[i] else set())
        avg = sum(min(2, len(masks[i] & masks[j])) for i, j in edges)*F(1, 6)
        square = sum((sum(int((i ^ j) in masks[a]) for a in (i, j))*F(1, 2))**2
                     for i, j in edges)*F(1, 6)
        assert (avg, square) == {0: (0, 0), 3: (0, F(1, 8)), 4: (1, F(1, 3)),
                                 5: (F(7, 6), F(1, 2)), 6: (2, 1)}[len(E)]
        types[len(E)] += 1
    print("graphs retained from all 64 choices", sorted(types.items()))


def words(weights):
    n = len(weights)
    return {i: sum(w for j, w in enumerate(weights) if i & (1 << j))
            for i in range(1 << n)}


def incidence(W, L, U, D):
    R = [i for i in W if L < W[i] < U]
    C = [i for i in W if W[i] <= D]
    A = Matrix(len(R), len(C), lambda i, j: int(R[int(i)] & C[int(j)] == C[int(j)]))
    return A, C


def flat():
    count = 0
    for n in range(1, 9):
        W = words([1]*n)
        for a, b, c in product(range(n), repeat=3):
            if a < b or b < c or a+b >= n:
                continue
            A, C = incidence(W, b, n-a, c)
            d = inv(A)
            expected = sum(comb(n, i) for i in range(a+b+c-n+2))
            assert prod(d) == 1 and len(C)-len(d) == expected
            count += 1
    print("flat low triples up to length eight, ordered by thresholds", count)


def boxes(weights, L, U, D):
    w, n = zip(*sorted(Counter(weights).items()))
    rank, orders = 0, []
    for s in product(*(range(k//2+1) for k in n)):
        mult = prod(comb(k, j)-(comb(k, j-1) if j else 0) for k, j in zip(n, s))
        grid = list(product(*(range(j, k-j+1) for k, j in zip(n, s))))
        def size(a):
            return sum(x*y for x, y in zip(w, a))
        R, C = [k for k in grid if L < size(k) < U], [k for k in grid if size(k) <= D]
        if not R or not C:
            continue
        B = Matrix([[prod(comb(x-j, y-j) for x, y, j in zip(k, l, s))
                     for l in C] for k in R])
        d = inv(B)
        rank += len(d)*mult
        orders.extend([x for x in d if x > 1]*mult)
    return rank, orders


def irregular():
    rng = Random(114)
    count = strict = torsion = reflected = 0
    moduli = [2, 3, 4, 6, 8, 12, 35, 210, 5040]
    examples = [([1, 1, 1, 1, 2], 1, 1, 1)]
    for _ in range(160):
        n = rng.randrange(4, 8)
        weights = [rng.randrange(1, 5) for i in range(n)]
        S = sum(weights)
        a, b, c = sorted(rng.choice(range(1+S % 2, S, 2)) for i in range(3))
        examples.append((weights, a, b, c))
    for weights, a, b, c in examples:
        S = sum(weights)
        delta = max(weights)
        L, U, D = F(S-b, 2), F(S+a, 2), F(S-c, 2)
        W = words(weights)
        A, C = incidence(W, L, U, D)
        orders = inv(A)
        r = len(C)-len(orders)
        g = sum(x > 1 for x in orders)
        tail = sum(S-2*x >= a+b+c-2*delta for x in W.values())
        assert g+r <= tail
        if U-L > delta:
            reflected += 1
            keep = []
            for j, J in enumerate(C):
                v = 0
                for i, w in enumerate(weights):
                    v += -w if J & (1 << i) else w
                    if v <= delta-(U-L):
                        break
                else:
                    keep.append(j)
            sub = inv(A[:, keep])
            assert len(sub) == len(keep) and prod(sub) == 1 and len(C)-len(keep) <= tail
        rank, upper = boxes(weights, L, U, D)
        assert len(orders) == rank and prod(upper) % prod(orders) == 0
        for M in moduli:
            assert prod(gcd(x, M) for x in upper) >= prod(gcd(x, M) for x in orders)
        torsion += g > 0
        strict += prod(upper) > prod(orders)
        count += 1
    print("unequal-weight tests", count, "barrier submatrices", reflected,
          "nontrivial groups", torsion, "strict box majorants", strict)


def analytic():
    # Integrate the exponential series, with the Taylor remainder of known sign.
    # Bound 1/sqrt(2*pi) using 3.14159 < pi < 3.14160, verified by Machin.
    def atan(q, n):
        return sum(F((-1)**i, (2*i+1)*q**(2*i+1)) for i in range(n+1))
    lo = 16*atan(5, 9)-4*atan(239, 4)
    hi = 16*atan(5, 10)-4*atan(239, 3)
    l, h = F(3989422, 10**7), F(3989424, 10**7)
    assert 2*hi*l*l < 1 < 2*lo*h*h
    def integral(x, n):
        return sum(F((-1)**i*x**(2*i+1), (2*i+1)*2**i*factorial(i))
                   for i in range(n+1))
    assert F(15, 100) < F(1, 2)-h*integral(1, 36)
    assert F(1, 2)-l*integral(3, 35) < F(14, 10000)
    def minuslog(x):
        z = (1-x)/(1+x)
        return 2*sum(z**(2*i+1)/(2*i+1) for i in range(15))
    p = F(15, 100)
    assert p*minuslog(p)+(1-p)*minuslog(1-p) > F(42, 100)
    print("F(1) > 0.15, H(F(1)) > 0.42, F(3) < 0.0014, proved by rational bounds")


if __name__ == '__main__':
    assert __debug__
    marks()
    graph()
    flat()
    irregular()
    analytic()
