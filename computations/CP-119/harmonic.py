"""Direct deterministic harmonic check. CP-119. Python 3.12.16 standard library."""
from fractions import Fraction as Q
from math import isqrt
from heapq import heappush, heappop
from collections import Counter


def incidence(n):
    H = sum(Q(1, j) for j in range(1, n+1))
    scale = 10**14
    w = [isqrt((scale*scale*H.denominator)//(H.numerator*j)) for j in range(1, n+1)]
    S = [0]
    for v in w:
        S = [x+v for x in S]+[x-v for x in S]
    lo, hi = 43072729929000, 43072729930000
    assert all(abs(x) < lo-n or abs(x) > hi+n for x in S)
    D = {i for i, x in enumerate(S) if x > hi}
    rows = []
    for i, x in enumerate(S):
        if abs(x) < lo:
            j, row = i, {}
            while True:
                if j in D:
                    row[j] = 1
                if j == 0:
                    break
                j = (j-1)&i
            rows.append(row)
    return len(D), rows


def eliminate(A):
    B = {}
    queue = []
    def add(i):
        if A[i]:
            heappush(queue, (len(A[i]), i))
            for j in A[i]:
                B.setdefault(j, set()).add(i)

    for i in range(len(A)):
        add(i)
    count = 0
    while queue:
        size, i = heappop(queue)
        if len(A[i]) != size:
            continue
        row = A[i]
        j = min((j for j, a in row.items() if abs(a)==1),
                key=lambda j: (len(B[j]), j), default=None)
        if j is None:
            continue
        for k in row:
            B[k].remove(i)
        A[i] = {}
        for l in sorted(B[j]):
            u = A[l]
            c = u[j]*row[j]
            for k, a in row.items():
                z = u.get(k, 0)-c*a
                if z:
                    u[k] = z
                else:
                    del u[k]
                    B[k].remove(l)
            add(l)
        count += 1
    return count, [u for u in A if u]


def residual(A):
    J = sorted(set().union(*A))
    M = [[r.get(j, 0) for j in J] for r in A]
    factors = []
    while M:
        # Euclidean integer row and column operations on a dense remainder.
        z, i, j = min(((abs(x), i, j) for i, row in enumerate(M)
                       for j, x in enumerate(row) if x), default=(0, 0, 0))
        if z == 0:
            break
        r = M.pop(i)
        if r[j] < 0:
            r = [-x for x in r]
        for i, row in enumerate(M):
            a = (row[j]+z//2)//z
            if a:
                M[i] = [x-a*y for x, y in zip(row, r)]
        if any(row[j] for row in M):
            M.append(r)
        elif any(x % z for x in r):
            # Clear row to centered remainders by subtracting pivot columns.
            r = [(x+z//2)%z-z//2 for x in r]
            r[j] = z
            M.append(r)
        else:
            factors.append(z)
            for row in M:
                row.pop(j)
    return factors


def binary(rows):
    pivots = {}
    for row in rows:
        mask = sum(1 << j for j in row)
        while mask:
            i = mask.bit_length()
            if i not in pivots:
                pivots[i] = mask
                break
            mask ^= pivots[i]
    return len(pivots)


if __name__ == "__main__":
    assert __debug__
    print("n input excess rational binary nonunit diagonal with multiplicities")
    for n in range(4, 13):
        d, rows = incidence(n)
        r2 = d-binary(rows)
        k, A = eliminate(rows)
        D = residual(A)
        assert r2 == d-k-sum(x%2 for x in D)
        print(n, d, max(0, 3*d-2**n), d-k-len(D), r2,
              sorted(Counter(x for x in D if x>1).items()), flush=True)
