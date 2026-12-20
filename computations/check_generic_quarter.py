"""Exact enumeration of the AP-006.10b observations and pair laws."""
from collections import Counter
from itertools import combinations_with_replacement, product
from math import asin, log2, pi, sqrt


OMEGA = list(product(range(2), repeat=4))
PAIRS = list(product(range(2), repeat=2))
PRIMES = (2, 3, 5, 7, 11, 13)
NAMES = ("0", "i", "k", "T", "U0", "U1", "C0", "C1", "D")


def canonical(words):
    cells = {}
    return tuple(cells.setdefault(w, len(cells)) for w in words)


def control(a, i, k):
    t = i ^ k
    if a.startswith("U"):
        return i == 1 and t == int(a[1])
    if a.startswith("C"):
        return t, (i if t == int(a[1]) else None)
    return {"0": 0, "i": i, "k": k, "T": t, "D": (i, k)}[a]


def alternatives():
    """Each mask is encoded on the four control letters."""
    for a in NAMES:
        cells = canonical(control(a, i, k) for i, k in PAIRS)
        masks = [sum(1 << x for x, u in enumerate(cells) if (s >> u) & 1)
                 for s in range(1 << len(set(cells)))]
        for mj, ml in product(masks, repeat=2):
            def reading(i, j, k, l):
                x = 2*i+k
                return (control(a, i, k), j if mj & (1 << x) else None,
                        l if ml & (1 << x) else None)
            yield (a, mj, ml), canonical(reading(*w) for w in OMEGA)


def entropy(counts):
    """16 times entropy in bits as an integer combination of log2(p)."""
    out = [64, 0, 0, 0, 0, 0]
    for size in counts:
        t = size
        for k, p in enumerate(PRIMES):
            while t % p == 0:
                t //= p
                out[k] -= size
        assert t == 1
    return tuple(out)


def form(a):
    # For 4F the first two affine functions of r are the coefficients
    # of D and of a direction of variance 2. Last two entries are
    # the sign of W and the index of the private Gaussian, if any.
    if a in ("i", "k", "T"):
        return (2, 0), (2, 0), a, 0, None
    if a.startswith("C"):
        return (3, 0), (1, 0), "T", (-1)**int(a[1]), None
    if a.startswith("U"):
        return (1, 2), (1, -2), "J", (-1)**int(a[1]), int(a[1])
    return ((4, 0) if a == "D" else (0, 0)), (0, 0), None, 0, None


def covariance(a, b):
    d, x, direction, w, u = form(a)
    h, y, other, l, v = form(b)
    coeff = [4*w*l, 0, 0]
    for p, q, factor in [(d, h, 2), (x, y, 2 if direction == other else -2)]:
        for i in range(2):
            for j in range(2):
                coeff[i+j] += factor*p[i]*q[j]
    if u is not None and v is not None:
        coeff[0] += 0 if u == v else -8
        coeff[1] += 16 if u == v else 32
        coeff[2] -= 16
    assert coeff[2] == 0 and coeff[1] % 4 == 0
    return coeff[0]+3*coeff[1]//2, -3*coeff[1]//4


def all_partitions(prefix=()):
    if len(prefix) == 4:
        yield prefix
        return
    for a in range(max(prefix, default=-1)+2):
        yield from all_partitions(prefix+(a,))


def chart(first, second):
    small = list(all_partitions())
    assert len(small) == 15
    def read(w, loc, p):
        return p[2*w[loc[0]]+w[loc[1]]]
    return {canonical((read(w, first, u), read(w, second, v)) for w in OMEGA)
            for u, v in product(small, repeat=2)}


def verify():
    table = dict(alternatives())
    labels = set(table.values())
    assert len(table) == len(labels) == 468
    charts = [chart((0,1), (2,3)), chart((0,2), (1,3)), chart((0,3), (1,2))]
    assert all(len(a) == 225 and len(a & labels) == 36 for a in charts)
    union = set.union(*charts)
    assert len(union) == 643 and len(union & labels) == 76
    print("468 observations, 36 per product chart, 76 in their union")

    c = {(a,b): covariance(a,b) for a,b in product(NAMES, repeat=2)}
    h = {a: entropy(Counter(v).values()) for a,v in table.items()}
    checks = 0
    for a, b in combinations_with_replacement(table, 2):
        joint = entropy(Counter(zip(table[a], table[b])).values())
        info = tuple(x+y-z for x,y,z in zip(h[a], h[b], joint))
        p, q = c[a[0], b[0]]
        mask = (a[1] & b[1]).bit_count() + (a[2] & b[2]).bit_count()
        assert info == (p+4*mask, q, 0, 0, 0, 0), (a, b, info)
        checks += 1
    print(checks, "symbolic covariance and entropy checks including the diagonal")

    # Diagnostic only. No rounded value enters a decision above.
    s = 2 - 0.75*log2(3)
    r = s-0.5
    gap = (asin(0.5/sqrt(s))-asin(r/sqrt(s)))/(2*pi)
    print("Zero-cut splitting deficit (approx.)", round(gap, 10))


if __name__ == "__main__":
    verify()
