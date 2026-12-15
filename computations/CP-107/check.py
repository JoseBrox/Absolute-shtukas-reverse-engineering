"""Exact finite checks for CP107-P. Python 3.12, standard library only."""
import json
from itertools import combinations


def zero(n, m):
    return [[0] * m for _ in range(n)]


def transpose(a):
    return [list(row) for row in zip(*a)]


def echelon(a, prime):
    a = [[x % prime for x in row] for row in a]
    pivots = []
    for c in range(len(a[0]) if a else 0):
        pos = len(pivots)
        i = next((i for i in range(pos, len(a)) if a[i][c]), None)
        if i is None:
            continue
        a[pos], a[i] = a[i], a[pos]
        u = pow(a[pos][c], -1, prime)
        a[pos] = v = [(x*u) % prime for x in a[pos]]
        for j, row in enumerate(a):
            if j != pos and row[c]:
                a[j] = [(x-row[c]*y) % prime for x, y in zip(row, v)]
        pivots.append(c)
    return a, pivots


def kernel(a, n, prime):
    m, pivots = echelon(a, prime)
    answer = []
    for i in range(n):
        if i not in pivots:
            v = [0]*n
            v[i] = 1
            for j, c in enumerate(pivots):
                v[c] = -m[j][i] % prime
            answer.append(v)
    return answer


def small_graph(a, b, r):
    # Rows are the three short groups, then the three long groups.
    assert 0 <= r <= 3*a
    s, p = max(r-a, 0), max(r-2*a, 0)
    u = 3*s-3*p-min(3*s, r)
    out = zero(3*(a+b), r)
    off = [i*a for i in range(3)]
    j = 0
    for i in range(3):
        for t in range(p):
            out[off[i]][j] = 1
            off[i] += 1
            if t < b:
                out[3*a+b*i+t][j] = 1
            j += 1
    for i in range(3):
        for _ in range(s-2*p-u):
            for v in range(3):
                if v != i:
                    out[off[v]][j] = 1
                    off[v] += 1
            j += 1
    for _ in range(max(r-3*s, 0)):
        for i in range(3):
            out[off[i]][j] = 1
            off[i] += 1
        j += 1
    for _ in range(u):
        for i in range(3):
            out[off[i]][j:j+2] = [[1, 0], [0, 1], [1, 1]][i]
            off[i] += 1
        j += 2
    assert j == r and all(off[i] <= (i+1)*a for i in range(3))
    return out


def complement(rows, n):
    # Integral unit-pivot operations on a TU matrix.
    a = [row[:] for row in rows]
    pivots = []
    for c in range(n):
        j = len(pivots)
        i = next((i for i in range(j, len(a)) if a[i][c]), None)
        if i is None:
            continue
        a[j], a[i] = a[i], a[j]
        assert abs(a[j][c]) == 1
        a[j] = v = [x*a[j][c] for x in a[j]]
        for i, row in enumerate(a):
            if i != j:
                a[i] = [x-row[c]*y for x, y in zip(row, v)]
        pivots.append(c)
    assert len(pivots) == len(a)
    out = []
    for i in range(n):
        if i not in pivots:
            v = [0]*n
            v[i] = 1
            for j, c in enumerate(pivots):
                v[c] = -a[j][i]
            out.append(v)
    return transpose(out)


def model(d, k, l):
    assert k < l and k+l <= d
    t = max(3*k-d, 0)
    h = l-k
    q, b = divmod(k-t, h)
    a = h-b
    extra = d-2*t-3*(k-t)
    r = min(extra, 3*h)
    if r <= 3*a:
        c = small_graph(a, b, r)
    else:
        y = small_graph(b, a, 3*h-r)
        c = complement(transpose(y[3*b:] + y[:3*b]), 3*h)
    lows = [[] for _ in range(3)]
    quotients = [[] for _ in range(3)]
    for j in range(t):
        for i in range(3):
            v, w = [0]*d, [0]*d
            x, y = [(1, 0), (0, 1), (1, 1)][i]
            v[2*j:2*j+2], w[2*j:2*j+2] = [x, y], [-y, x]
            lows[i].append(v)
            quotients[i].append(w)
    col, root = 2*t, 0
    for length, number, shift in [(q, a, 0), (q+1, b, 1)]:
        for i in range(3):
            for _ in range(number):
                color = (i+shift) % 3
                row = [0]*d
                row[d-extra:d-extra+r] = c[root]
                root += 1
                for _ in range(length):
                    row[col] = 1
                    quotients[color].append(row)
                    row = [0]*d
                    row[col] = -1
                    edge = [0]*d
                    edge[col] = 1
                    lows[(color+2) % 3].append(edge)
                    color = (color+1) % 3
                    col += 1
                quotients[color].append(row)
    assert col == d-extra and root == 3*h
    assert all(len(x) == k for x in lows)
    assert all(len(x) == l for x in quotients)
    return lows, quotients


def generic(d, k, l, prime):
    lo, quot = model(d, k, l)
    eqs = []
    for x, y in zip(lo, quot):
        assert len(echelon(x, prime)[1]) == k
        assert len(echelon(y, prime)[1]) == l
        assert all(sum(a*b for a, b in zip(u, v)) == 0 for u in x for v in y)
        # Stabilizer equations w T v = 0 for v in the step, w in its annihilator.
        for vectors, forms in [(x, kernel(x, d, prime)), (kernel(y, d, prime), y)]:
            for v in vectors:
                for w in forms:
                    eqs.append([a*b for a in w for b in v])
    rank = len(echelon(eqs, prime)[1])
    assert rank == 3*(k*(d-k) + (d-l-k)*l), (d, k, l, prime, rank)


def six_rows(d, k, l):
    low, high = model(d, k, l)
    u = sum(low, [])
    v = sum(high, [])
    boundary = [[sum(x*y for x, y in zip(q, w)) for w in u] for q in v]
    if not k:
        return
    for matrix, size, codim in [(boundary, k, l), (transpose(boundary), l, k)]:
        for i in range(3):
            for j in range(3):
                if i == j:
                    continue
                doubled = [[z*(1+(a//codim == i and b//size == j))
                            for b, z in enumerate(row)] for a, row in enumerate(matrix)]
                for prime in (2, 3, 5):
                    assert len(echelon(doubled, prime)[1]) == 3*k


def det(a):
    if not a:
        return 1
    return sum((-1)**i*x*det([row[:i]+row[i+1:] for row in a[1:]])
               for i, x in enumerate(a[0]) if x)


def tu_test(d, k, l):
    count = 0
    for rows in model(d, k, l)[1]:
        for n in range(1, l+1):
            for sub in combinations(rows, n):
                for cols in combinations(range(d), n):
                    assert abs(det([[r[c] for c in cols] for r in sub])) <= 1
                    count += 1
    return count


def main():
    triples = minors = 0
    for d in range(1, 13):
        for k in range((d+1)//2):
            for l in range(k+1, d-k+1):
                for prime in (2, 5):
                    generic(d, k, l, prime)
                six_rows(d, k, l)
                if d <= 8:
                    minors += tu_test(d, k, l)
                triples += 1
    print(json.dumps(dict(triples=triples, primes=[2, 5], quotient_minors=minors, doubled_primes=[2, 3, 5]),
                     sort_keys=True))


if __name__ == "__main__":
    main()
