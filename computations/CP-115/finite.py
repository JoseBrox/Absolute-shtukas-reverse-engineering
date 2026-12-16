"""Direct small finite controls for CP115-D and CP115-A. Python 3.12.16 and SymPy 1.14.0."""
from collections import Counter
from functools import cache
from itertools import product
from math import gcd, prod
from pathlib import Path
from random import Random
from runpy import run_path

from sympy import Matrix, diag
from sympy.polys.matrices import DomainMatrix
from sympy import ZZ, GF


@cache
def columns(w, t, arm):
    n = len(w)
    words = range(1 << n)
    result = []
    for j in words:
        if sum(x*(1-2*((j >> i) & 1)) for i, x in enumerate(w)) < t:
            continue
        if arm == 0:
            result.append(tuple(int(i == j) for i in words))
        elif arm == 1:
            result.append(tuple(int(i+j == len(words)-1) for i in words))
        else:
            result.append(tuple(int(i & j == j) for i in words))
    return result


@cache
def kernel(w, a):
    C = sum((columns(w, t, i) for i, t in enumerate(a)), [])
    if not C:
        return (0, 0, 0, 0)
    B = DomainMatrix.from_Matrix(Matrix(C))
    return tuple(len(C)-B.convert_to(K).rank() for K in (ZZ, GF(2), GF(3), GF(5)))


def flag():
    total = strict = different = 0
    rng = Random(115)
    for i in range(65):
        if i == 0:
            w, a = (2, 1, 1, 1, 1), (1, 1, 1)
        else:
            B = rng.randrange(1, 5)
            w = (rng.randrange(B+1, 10), B) + tuple(rng.randrange(1, 5) for j in range(3))
            a = tuple(rng.randrange(-6, 9) for j in range(3))
        P, D = w[0]+w[1], w[0]-w[1]
        scores = [(P, -P, -P), (-P, P, -D), (-D, -D, P), (D, D, D)]
        left = kernel(w, a)
        pieces = [kernel(w[2:], tuple(x-y for x, y in zip(a, row))) for row in scores]
        different += int(left[0] != left[1])
        for r, v in zip(left, zip(*pieces)):
            assert r <= sum(v)
            total += 1
            strict += int(r < sum(v))
    assert different > 0
    print("direct graded bounds over Q and characteristics 2,3,5", total,
          "strict", strict, "inputs with rank change at 2", different)


def repeated():
    old = run_path(str(Path(__file__).resolve().parents[1] / "CP-113" / "indices.py"))
    count, reading, simple = (old[k] for k in ("count", "reading", "simple"))
    rng = Random(151)
    frequencies = Counter()
    moduli = [2, 3, 4, 6, 8, 12, 25, 210, 5040]
    for i in range(30):
        n = 3 + i % 3
        while True:
            B = Matrix(n, n, lambda x, y: rng.choice([-6, -2, 0, 0, 1, 3, 10]))
            if B.det():
                break
        colors = [0, 1, 2]+[rng.randrange(3) for _ in range(n-3)]
        low, split = simple(rng.choice([6, 18, 72, 2**15]))
        if i % 5 == 0:
            low2, split2 = simple(36)
            low = [diag(a, b) for a, b in zip(low, low2)]
            split = [diag(a, b) for a, b in zip(split, split2)]
        k = count(colors, B, False)
        orders, increments = reading(low, colors, B)
        base, dims = reading(split, colors, B)
        g = low[0].cols  # independent cyclic blocks, all orders divisible by 2
        assert dims == increments
        assert sum(max(d-g, 0) for d in dims) == (n+k)*g
        frequencies[k] += 1
        for M in moduli:
            assert prod(gcd(x, M) for x in orders) <= prod(base)*M**((n+k)*g)
    print("repeated low controls, by k", sorted(frequencies.items()), "moduli", len(moduli))


if __name__ == "__main__":
    assert __debug__
    flag()
    repeated()
