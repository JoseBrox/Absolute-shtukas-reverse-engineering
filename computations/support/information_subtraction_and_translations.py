"""Finite checks for AP-007.34x8j39. Run with Python 3.10 or later.

Counts, permutations, rank and entropy identities below are exact. Entropies
are stored as rational linear combinations of logarithms of primes. The last
test is a finite linear model of the metric calculation. No finite computation
checks the infinite cone or the arithmetic full norm hypotheses.
"""
from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import lcm


def log_vector(n):
    """Prime exponents of n, indexed by primes."""
    assert n > 0
    answer = Counter()
    p = 2
    while p * p <= n:
        while n % p == 0:
            answer[p] += 1
            n //= p
        p += 1
    if n > 1:
        answer[n] += 1
    return answer


def add(*terms):
    out = Counter()
    for c, x in terms:
        for p, k in x.items():
            out[p] += c * k
    return {p: k for p, k in out.items() if k}


def entropy(samples):
    count = Counter(samples)
    n = count.total()
    return add((1, log_vector(n)),
               *((-Fraction(m, n), log_vector(m)) for m in count.values()))


def mixed_prefix():
    # Lemma 5. Check every longer word, including its endpoint cases.
    count = 0
    for sizes in [(1,), (2, 1), (2, 3, 1), (3, 2, 2), (4, 2, 1)]:
        base = max(2, lcm(*sizes))
        for k in range(1, 4):
            observed = Counter()
            for v, m in enumerate(sizes):
                for j, t in product(range(m), range(base ** (k + 1))):
                    z = j * base ** (k + 1) + t
                    u = z // m
                    assert u // base == (z // base) // m
                    assert m * u // base == j * base**k + t // base
                    observed[v, u] += 1
                    count += 1
            assert len(observed) == len(sizes) * base ** (k + 1)
            assert all(m == sizes[v] for (v, _), m in observed.items())
    return count


def common_letter():
    # Section 5. Complete all relabeled auxiliary letters with the SAME M.
    count = 0
    for sizes in [(2, 1), (1, 2, 3), (2, 2)]:
        l = lcm(*sizes)
        for j in (1, 2, 3):
            for m in sizes:
                n = m * j
                point = [k // (l // m) for k in range(l * j)]
                assert Counter(point) == {i: l // m for i in range(n)}
                # Affine permutations and all transpositions on the fibre.
                perms = {tuple((b + sign * i) % n for i in range(n))
                         for sign in (-1, 1) for b in range(n)}
                for s in range(n):
                    for t in range(s):
                        g = list(range(n))
                        g[s], g[t] = g[t], g[s]
                        perms.add(tuple(g))
                for g in perms:
                    seen = Counter()
                    output = []
                    for i in point:
                        z = g[i] % j
                        output.append((z, seen[z]))
                        seen[z] += 1
                    assert set(output) == set(product(range(j), range(l)))
                    count += 1
    return count


def tables():
    # The variable index matters. The relabeling must fix the shifted pair
    # as a partition, independently of v, and act on the desired entry.
    count = 0
    for q, size, labels in [(2, 3, (1, 0)), (3, 2, (0, 2, 1)),
                            (4, 2, (3, 1, 2)), (5, 2, (2, 4))]:
        alphabet = tuple(range(size))
        group = range(q)
        words = list(product(alphabet, repeat=q))
        for choices in product(permutations(alphabet), repeat=len(labels)):
            sigma = dict(zip(labels, choices))
            shifted = {}
            for v, f in enumerate(labels):
                original = set()
                for u, t in product(group, words):
                    z = (u - f) % q
                    new = tuple(sigma.get((c - z) % q, alphabet)[t[c]]
                                for c in group)
                    assert new[u] == choices[v][t[u]]
                    assert shifted.setdefault((z, t), (z, new)) == (z, new)
                    original.add((u, new))
                    count += 1
                assert len(original) == q * len(words)
            assert len(set(shifted.values())) == q * len(words)
    return count

def partitions(n):
    # All partitions of n points, named in order of first appearance.
    if n == 0:
        yield ()
        return
    for z in partitions(n - 1):
        for value in range(max(z, default=-1) + 2):
            yield z + (value,)


def conditional_slots():
    # Lemma 11. V is any coarsening of W, with the original fibre sizes.
    count = 0
    for w in partitions(6):
        for mapping in partitions(max(w) + 1):
            v = tuple(mapping[i] for i in w)
            b = lcm(*Counter(v).values())
            slots = {}
            for x in set(v):
                first = 0
                for y in range(len(mapping)):
                    if mapping[y] == x:
                        length = b * w.count(y) // v.count(x)
                        slots[y] = range(first, first + length)
                        first += length
                assert first == b
            j = lcm(*(len(s) for s in slots.values()))
            vu, back = Counter(), {}
            for x, y in zip(v, w):
                for k in range(j):
                    u = slots[y][k % len(slots[y])]
                    assert back.setdefault((x, u), y) == y
                    vu[x, u] += 1
            assert len(vu) == b * len(set(v))
            assert all(b * m == v.count(x) * j for (x, _), m in vu.items())
            # H(V,U) = H(V) + H(U), in prime log coordinates.
            assert entropy(vu.elements()) == add((1, entropy(v)), (1, log_vector(b)))
            count += 1
    return count


def joint_minimum():
    # Theorem 12. Compute the norm from the full double pairing, the
    # successive entropy increments, and the layer sums independently.
    count = 0
    for observations in product(partitions(4), repeat=3):
        prefix = [()] + [tuple(zip(*observations[:i])) for i in (1, 2, 3)]
        ent = [{}] + [entropy(w) for w in prefix[1:]]
        for a in [(0, 3, 2, 1, 0), (0, 3, 3, 2, 0), (0, 2, 2, 2, 0)]:
            indices = range(1, 4)
            d = [a[i] - a[i + 1] for i in range(4)]
            direct = add(*((d[i] * d[j], ent[min(i, j)])
                           for i, j in product(indices, repeat=2)))
            increment = add(*((a[i]**2, add((1, ent[i]), (-1, ent[i-1])))
                              for i in indices))
            # At integral levels t the coefficient is 2t-1.
            layer = add(*((2*t-1, entropy(tuple(zip(
                *(obs for i, obs in enumerate(observations, 1) if a[i] >= t)))))
                          for t in range(1, max(a) + 1)))
            assert direct == increment == layer
            count += 1
    bit = (0, 0, 1, 1)
    other = (0, 1, 0, 1)
    parity = (0, 1, 1, 0)
    assert entropy(zip(bit, other)) == entropy(zip(bit, other, parity))
    assert entropy(zip(bit, parity)) == add((2, log_vector(2)))
    return count


def carries():
    count = 0
    # Signed coordinates, including negative values at the left endpoint.
    for q in (2, 3, 5):
        for k in range(1, 4):
            side = q**k
            for v in [(1, 0), (-1, 2), (3, -4), (0, 0)]:
                residues, overflow = set(), 0
                for u in product(range(side), repeat=2):
                    translated = tuple(x+y for x, y in zip(u, v))
                    carry = tuple(x // side for x in translated)
                    low = tuple(x % side for x in translated)
                    assert all(lo + side*z == x
                               for lo, z, x in zip(low, carry, translated))
                    overflow += any(carry)
                    residues.add(low)
                    count += 1
                assert len(residues) == side**2
                assert overflow <= side * sum(map(abs, v))
    return count

def rank(rows):
    basis = {}
    for value in rows:
        while value:
            high = value.bit_length()
            if high not in basis:
                basis[high] = value
                break
            value ^= basis[high]
    return len(basis)


def flag(weights, forms):
    return [tuple(x for x, b in zip(forms, weights) if b >= t)
            for t in range(1, max(weights) + 1)]


def pairing(f, g):
    # For integral nonnegative flags, sum all mixed step intersections.
    # Both lists of forms at any fixed step are independent.
    return sum(len(x) + len(y) - rank(x + y) for x in f for y in g)


def distance_squared(f, g):
    return pairing(f, f) + pairing(g, g) - 2*pairing(f, g)


def linear_flags():
    # Finite linear test in units of log 2. Translation by a linear map
    # sends the fresh forms to f_j + sum_i C_ji e_i, on the same array.
    good, bad = 0, 0
    for d in (1, 2, 3):
        data = tuple(1 << i for i in range(d))
        aux = tuple(1 << (d+i) for i in range(d))
        matrices = list(product(range(1 << d), repeat=d))
        for b in product(range(4), repeat=d):
            for a in range(1, 4):
                weights = b + (a,)*d
                w = flag(weights, data + aux)
                repaired = tuple(max(x, a) for x in b) + (a,)*d
                p = flag(repaired, data + aux)
                s2 = sum(max(a-x, 0)**2 for x in b)
                assert distance_squared(w, p) == s2
                for rows in matrices:
                    f = data + tuple(x ^ y for x, y in zip(aux, rows))
                    w1 = flag(weights, f)
                    trial = distance_squared(w, w1)
                    # Discretize 4 times the integral of (a-u)r(u).
                    total = 0
                    for t in range(1, a+1):
                        old = tuple(x for x, y in zip(data, b) if y >= t)
                        total += 2*(2*(a-t)+1)*(rank(old+rows)-len(old))
                    assert trial == total
                    if rank(rows) == d:
                        assert trial == 2*s2
                        good += 1
                    elif trial < 2*s2:
                        bad += 1
                    if a == 2 and b == tuple(range(d)):
                        assert distance_squared(p, flag(repaired, f)) == 0
                        assert distance_squared(p, w1) == s2
    # If the translation fails to distinguish values, it can miss a cost.
    assert bad > 0
    return good, bad

def main():
    print("mixed prefix words", mixed_prefix())
    print("conditional relabelings", common_letter())
    print("table substitutions", tables())
    print("conditional partitions", conditional_slots())
    print("weighted triples", joint_minimum())
    print("signed box points", carries())
    good, bad = linear_flags()
    print("injective linear translations", good)
    print("singular translations missing cost", bad)


if __name__ == "__main__":
    main()
