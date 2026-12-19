"""Unimodular checks for the CP-359 marked atlas, using physical equations."""
from itertools import combinations

N = 6
edges = list(combinations(range(4), 2))


def unit_reduce(rows, cols):
    rows = [list(row) for row in rows]
    rank, piv = 0, []
    for c in range(cols):
        i = next((i for i in range(rank, len(rows)) if abs(rows[i][c]) == 1), None)
        if i is None:
            assert all(row[c] == 0 for row in rows[rank:])
            continue
        rows[rank], rows[i] = rows[i], rows[rank]
        if rows[rank][c] == -1:
            rows[rank] = [-v for v in rows[rank]]
        for k in range(len(rows)):
            if k != rank:
                q = rows[k][c]
                rows[k] = [x-q*y for x, y in zip(rows[k], rows[rank])]
        rank += 1
        piv.append(c)
    assert all(not any(row) for row in rows[rank:])
    return rows[:rank], piv


def kernel(rows):
    echelon, piv = unit_reduce(rows, N)
    basis = []
    for f in range(N):
        if f not in piv:
            v = [int(i == f) for i in range(N)]
            for r, c in enumerate(piv):
                v[c] = -echelon[r][f]
            basis.append(v)
    return basis


def e(i):
    return [int(j == i) for j in range(N)]


def eq(i, j):
    return [x-y for x, y in zip(e(i), e(j))]


def main():
    checks = defect = 0
    for g in range(64):
        constraints = [eq(i, j) for b, (i, j) in enumerate(edges) if g >> b & 1]
        for s in range(64):
            rows = constraints + [e(i) for i in range(N) if not (s >> i & 1)]
            full = kernel(rows)
            for i, j in edges:
                charts = [kernel(rows+[e(i)]), kernel(rows+[e(j)]), kernel(rows+[eq(i,j)])]
                common = kernel(rows+[e(i), e(j)])
                union = [v for part in charts for v in part]
                rank = len(unit_reduce(union, N)[1])
                assert rank == len(full)
                excess = len(union)-2*len(common)-rank
                separate = any(v[i] and not v[j] for v in full) and any(v[j] and not v[i] for v in full)
                assert excess == int(separate)
                checks += 1
                defect += excess
    assert (checks, defect) == (24576, 624)
    print("24,576 integral graph/restriction/anchor tests; 624 primitive bridge relations.")


if __name__ == "__main__":
    main()
