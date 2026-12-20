"""Finite checks for AP-006.4a and AP-006.4b, using only the standard library."""

from functools import lru_cache
from itertools import permutations, product
from math import comb, sqrt
from random import Random


@lru_cache(maxsize=256)
def assignment(control):
    """Output positions of the source slots after retaining all child successes."""
    n = len(control)
    if n == 1:
        return (0,)
    half = n // 2
    left, right = assignment(control[:half]), assignment(control[half:])
    pos = list(left) + [half + j for j in right]
    wrong = [j for j in range(n) if control[j] != pos[j] % 2]
    targets = sorted(pos[j] for j in wrong)
    for j in wrong:
        good = next((v for v in targets if v % 2 == control[j]), None)
        if good is not None:
            pos[j] = good
            targets.remove(good)
        else:
            pos[j] = -1
    for j in wrong:
        if pos[j] == -1:
            pos[j] = targets.pop(0)
    assert sorted(pos) == list(range(n))
    if n >= 2:
        assert sum(control[j] != pos[j] % 2 for j in range(n)) == abs(sum(control) - half)
    return tuple(pos)


def move(control, response, inverse):
    order = assignment(control)
    if inverse:
        return tuple(response[j] for j in order)
    out = [None] * len(order)
    for j, dest in enumerate(order):
        out[dest] = response[j]
    return tuple(out)


def xor(x, y):
    return tuple(a ^ b for a, b in zip(x, y))


def chart(name, word, inverse=False):
    i, j, k, l = word
    if name == "A":
        return i, move(i, j, inverse), k, move(k, l, inverse)
    if name == "B":
        t = xor(i, k)
        u = move(t, i, inverse)
        return u, j, xor(t, u), l
    assert name == "C"
    return i, move(k, j, inverse), k, move(i, l, inverse)


def transport(target, source, word):
    return chart(target, chart(source, word, True))


def quarter(word):
    i, _, k, _ = word
    return tuple(a & b for a, b in zip(i, k))


def check_word(word):
    a, b, c = [chart(k, word) for k in "ABC"]
    assert transport("A", "B", b) == a
    assert transport("C", "A", a) == c
    assert transport("C", "B", transport("B", "A", a)) == c
    assert transport("A", "C", c) == a
    assert quarter(a) == quarter(c) == quarter(word)

    # Reconstruct the carried U in chart B from parity and even responses only.
    i, _, k, _ = word
    t = xor(i, k)
    assert t == xor(b[0], b[2])
    rec = tuple(b[0][q] if not t[j] and q % 2 == 0 else 0
                for j, q in enumerate(assignment(t)))
    err = sum(x != y for x, y in zip(quarter(word), rec))
    assert err <= abs(sum(t) - len(t) // 2)


def check_sorts():
    for m in (2, 4, 8, 16):
        count = 0
        for z in product(range(2), repeat=m):
            q = assignment(z)
            count += sum(z[j] != q[j] % 2 for j in range(m))
            for n in (2, 4, 8):
                if n >= m:
                    break
                for start in range(0, m, n):
                    for j, dest in enumerate(assignment(z[start:start + n])):
                        if z[start + j] == dest % 2:
                            assert q[start + j] == start + dest
        assert count == sum(comb(m, k) * abs(k - m // 2) for k in range(m + 1))
        assert count / (m * 2**m) <= 1 / (2 * sqrt(m))
    print("Retained all successful assignments through 16 slots.")

    for word in product(tuple(product(range(2), repeat=4)), repeat=4):
        check_word(word)
    rng = Random(64123)
    for _ in range(1000):
        m = 2 ** rng.randint(1, 7)
        check_word(tuple(tuple(rng.randrange(2) for _ in range(m)) for _ in range(4)))
    print("Three-chart identities and transported quarter checked on 66,536 words.")


def compose(a, b):
    return tuple(a[i] for i in b)


def check_regular():
    group = list(permutations(range(3)))
    index = {x: j for j, x in enumerate(group)}

    def right(g):
        return tuple(index[compose(x, g)] for x in group)

    def wire(g, vector):
        return tuple(vector[j] for j in right(g))

    for g, k in product(group, repeat=2):
        v = tuple(range(6))
        assert wire(g, wire(k, v)) == wire(compose(g, k), v)
        # Coordinate at u carries a mark indexed by u applied to its label.
        labels = tuple(u[1] for u in group)
        assert wire(g, labels) == tuple(u[g[1]] for u in group)

    involution = (1, 0, 2)
    for modulus in (2, 3, 5, 9):
        # The free isogeny 2I-W has inverse (2I+W)/3.
        # Its six rows split into three transposition pairs.
        seen = set()
        for x, y in product(range(modulus), repeat=2):
            seen.add(((2 * x - y) % modulus, (2 * y - x) % modulus))
        assert modulus**2 // len(seen) == (3 if modulus % 3 == 0 else 1)
        assert all(j != k for j, k in enumerate(right(involution)))
    print("Regular S3 wires and the order-three quotient in each two-row block verified.")


if __name__ == "__main__":
    check_sorts()
    check_regular()
