"""AP-007.12i. Check all 256 representatives in the eight-letter word module."""

from itertools import combinations, product

N = 8
WORDS = list(product(range(N), repeat=4))
A, B, C = [(0, 1), (2, 3)], [(0, 2), (1, 3)], [(0, 3), (1, 2)]


def bit(x, i):
    return (x & i).bit_count() % 2


def low(edge, x):
    u, v = edge
    return sum(1 << j for j, w in enumerate(WORDS) if bit(x, w[u]) or bit(x, w[v]))


def indices(a):
    while a:
        s = a & -a
        yield s.bit_length() - 1
        a -= s


def rank(columns):
    pivots = {}
    for c in columns:
        while c:
            j = c.bit_length()
            if j not in pivots:
                pivots[j] = c
                break
            c ^= pivots[j]
    return len(pivots)


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    planes = sorted({tuple(sorted((i, j, i ^ j))) for i, j in combinations(range(1, N), 2)})
    assert len(planes) == 7
    low_sets = {(e, x): low(e, x) for e in A+B+C for x in range(1, N)}
    pair_spaces = []
    functionals = []
    square_words = []
    for p in planes:
        spaces = []
        for m in (A, B, C):
            s = (1 << len(WORDS)) - 1
            for x in range(1, N):
                if any(bit(x, i) for i in p):
                    for e in m:
                        s &= low_sets[e, x]
            assert s.bit_count() == 36
            spaces.append(s)
        a, b, c = spaces
        assert (a & b).bit_count() == 18 and not (a & b & c)
        pair_spaces.append((a & b, c))
        f = sum(1 << j for j, w in enumerate(WORDS) if all(t in p for t in w))
        functionals.append(f)
        i, j = p[:2]
        witnesses = [(i, j, j, i), (i, j, i, j), (i, i, j, j)]
        ab, ac, bc = [1 << WORDS.index(w) for w in witnesses]
        assert ab & a & b and ac & a & c and bc & b & c
        square_words.append((ab, ac, bc))

    # Every plane functional kills all high-mark generators modulo two.
    for p in planes:
        assert all(sum(bit(x, i) for i in p) % 2 == 0 for x in range(N))
    for j, triad in enumerate(square_words):
        for w in triad:
            assert [i for i, f in enumerate(functionals) if f & w] == [j]

    # Store only the changed word columns of I+X_A. The other charts
    # are checked by the factorization (I+X_B)(I+X_C) = I+X_A.
    def operator(bits, k):
        out = {}
        for j in indices(bits):
            v = square_words[j]
            image = v[k] ^ v[(k+1) % 3]
            for i in indices(functionals[j]):
                out[i] = out.get(i, 0) ^ image
        return out

    def apply(extra, v):
        w = v
        for i in indices(v):
            w ^= extra.get(i, 0)
        return w

    def intersection(domain, target, alpha):
        # Kernel of the projection of alpha(domain) off target.
        return domain.bit_count() - rank(
            ((1 << j) ^ alpha.get(j, 0)) & ~target for j in indices(domain)
        )

    records = set()
    for bits in range(128):
        alpha, beta, gamma = (operator(bits, k) for k in (0, 2, 1))
        for j in alpha.keys() | beta.keys() | gamma.keys():
            w = 1 << j
            assert apply(alpha, w) == apply(beta, apply(gamma, w))
            for op in (alpha, beta, gamma):
                assert apply(op, apply(op, w)) == w
        tests = tuple(intersection(s, c, alpha) for s, c in pair_spaces)
        assert tests == tuple((bits >> i) & 1 for i in range(7))
        for k, expected in enumerate((2304, 2048)):
            for x in range(1, N):
                s = low_sets[A[0], x] & low_sets[B[0], x]
                assert intersection(s, low_sets[C[k], x], alpha) == expected
            records.add((expected, tests))
    assert len(records) == 256
    print("All 256 test vectors distinguished, each with seven matching star tests.")


if __name__ == "__main__":
    main()
