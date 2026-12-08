"""Independent exact checks of the finite cyclotomic gluing index.

Uses integer polynomial arithmetic and fraction-free elimination; no CAS.
Run: python3 computations/check_gluing.py
"""


def mul(f, g):
    out = [0] * (len(f) + len(g) - 1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            out[i + j] += a * b
    return out


def power(f, a):
    out = [1]
    for _ in range(a):
        out = mul(out, f)
    return out


def cyclotomic(p, r):
    if r == 0:
        return [-1, 1]
    step = p ** (r - 1)
    out = [0] * ((p - 1) * step + 1)
    for j in range(p):
        out[j * step] = 1
    return out


def times_q_mod(v, f):
    # v has length deg(f), f is monic, ascending coefficient order.
    shifted = [0] + v[:-1]
    return [x - v[-1] * y for x, y in zip(shifted, f[:-1])]


def determinant(matrix):
    a = [row[:] for row in matrix]
    n = len(a)
    if not n:
        return 1
    sign, prev = 1, 1
    for k in range(n - 1):
        pivot_row = next((i for i in range(k, n) if a[i][k]), None)
        if pivot_row is None:
            return 0
        if pivot_row != k:
            a[k], a[pivot_row] = a[pivot_row], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = pivot * a[i][j] - a[i][k] * a[k][j]
                assert numerator % prev == 0
                a[i][j] = numerator // prev
            a[i][k] = 0
        prev = pivot
    return sign * a[-1][-1]


def direct_index(p, layers):
    polys = [power(cyclotomic(p, r), a) for r, a in layers]
    n = sum(len(f) - 1 for f in polys)
    states = [[1] + [0] * (len(f) - 2) for f in polys]
    cols = []
    for _ in range(n):
        cols.append([x for v in states for x in v])
        states = [times_q_mod(v, f) for v, f in zip(states, polys)]
    return abs(determinant([list(row) for row in zip(*cols)]))


def expected_index(p, layers):
    def phi(r):
        return 1 if r == 0 else (p - 1) * p ** (r - 1)
    exponent = sum(a * b * phi(r) for i, (r, a) in enumerate(layers)
                   for s, b in layers[i + 1:] if r < s)
    return p ** exponent


def main():
    cases = 0
    for p in (2, 3, 5):
        for layers in ([(0, 1)], [(0, 1), (1, 1)], [(1, 2), (2, 1)],
                       [(0, 2), (1, 1), (2, 2)], [(0, 1), (2, 1)],
                       [(1, 1), (2, 1), (3, 1)]):
            if sum(a * (len(cyclotomic(p, r)) - 1) for r, a in layers) > 60:
                continue
            actual = direct_index(p, layers)
            predicted = expected_index(p, layers)
            assert actual == predicted, (p, layers, actual, predicted)
            cases += 1
    print(f"Verified {cases} exact cyclotomic gluing indices.")


if __name__ == "__main__":
    main()
