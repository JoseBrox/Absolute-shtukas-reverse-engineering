"""Finite checks for AP-007.34x8j14, Degree and contact of Witt flags.

Python 3.10+ standard library. Run with assertions enabled.
The module counts use Z/p^n. One label check uses a root in W_2(F_4).
These checks concern the finite algebra, not the limiting HN arguments.
"""

from itertools import product
from math import comb
from random import Random


def valuation(x, p, n):
    if not x:
        return n
    j = 0
    while j < n and x % p == 0:
        j += 1
        x //= p
    return j


def length(rows, p, n):
    """Length of the row span. Clear one minimal-valuation pivot at a time."""
    mod = p**n
    a = [[x % mod for x in v] for v in rows]
    if not a:
        return 0
    assert len({len(v) for v in a}) == 1
    total = 0
    while a:
        best = n
        for i, row in enumerate(a):
            if best == 0:
                break
            for j, t in enumerate(row):
                if t and (v := valuation(t, p, n)) < best:
                    best, pos, col = v, i, j
                    if v == 0:
                        break
        if best == n:
            break
        u = a.pop(pos)
        prime_power = p**best
        inv = pow(u[col] // prime_power, -1, mod)
        active = [(i, (x * inv) % mod) for i, x in enumerate(u) if x]
        for row in a:
            if row[col]:
                c = row[col] // prime_power
                for j, b in active:
                    row[j] = (row[j] - c*b) % mod
        total += n-best
    return total


def span(rows, p, n, dim):
    """Enumeration for the smallest examples, independently of length()."""
    mod = p**n
    s = {(0,)*dim}
    for v in rows:
        s = {tuple((x+a*y) % mod for x, y in zip(w, v))
             for w in s for a in range(mod)}
    assert len(s) == p**length(rows, p, n)
    return s


def singular_point():
    # The first column (T,p) imposes T v_2 = p v_1. Enforce all
    # coefficients, including the term above the nominal degree bound.
    p, n = 2, 2
    for r in range(1, 5):
        sections = [(v, w) for v in product(range(4), repeat=r)
                    for w in product(range(4), repeat=r)
                    if (0,) + w == tuple(p*x % 4 for x in v)+(0,)]
        assert len(sections) == p**(2*r-1)
        if r >= 2:
            assert {(v[0], w[0]) for v, w in sections} == set(product((0, 2), repeat=2))
    assert len(span([(0, p)], p, n, 2)) == 2


def teich(x, p, n):
    return pow(x, p**(n-1), p**n)


def poly(f, t):
    return sum(c*t**j for j, c in enumerate(f))


def times(f, g):
    a = [0]*(len(f)+len(g)-1)
    for i, x in enumerate(f):
        for j, y in enumerate(g):
            a[i+j] += x*y
    return tuple(a)


# A frame consists of pairs (cyclic length, polynomial vector).
# Each vector consists of polynomials padded to one common degree.
def tensor(a, b, n):
    return [(i+j-n, [times(f, g) for f in v for g in w])
            for i, v in a for j, w in b if i+j > n]


def shorten(a, k):
    return [(i-k, v) for i, v in a if i > k]


def samples(a, p, n, r, fibre=None):
    """Recover a prefix by intersections in the Fourier evaluation space."""
    if not a:
        return 0
    m, N = len(a[0][1]), p-1
    assert 0 < r < N
    mod = p**n
    roots = [teich(x, p, n) for x in range(1, p)]
    assert len(set(roots)) == N and all(pow(t, N, mod) == 1 for t in roots)
    # Check unit Vandermonde and discrete Fourier inversion.
    for j in range(N):
        assert sum(pow(t, j, mod) for t in roots) % mod == (0 if j else N)
    rows = []
    ell = sum(i for i, _ in a)
    for k, t in enumerate(roots):
        block = [[p**(n-i)*poly(f, t) for f in v] for i, v in a]
        assert length(block, p, n) == ell
        rows.extend([0]*(k*m) + w + [0]*((N-k-1)*m) for w in block)
    for j in range(r):
        for l in range(m):
            rows.append([pow(t, j, mod) if l == i else 0
                         for t in roots for i in range(m)])
    actual = length(rows, p, n)
    if fibre is not None:
        # Project the solution space to its value at zero or infinity
        # and multiply that value by the requested p-power.
        z, exponent = fibre
        j = 0 if z == 0 else r-1
        lifted = [w + [p**exponent if i == len(a)*N+j*m+l else 0
                       for l in range(m)] for i, w in enumerate(rows)]
        return length(lifted, p, n)-actual
    h = N*ell + r*m*n - actual
    return r*ell-h


def row_defect(a, p, n, r, local=None):
    """Use global homogeneous rows, or the rows at one point modulo u^r."""
    if not a:
        return 0
    m = len(a[0][1])
    d = len(a[0][1][0])-1
    assert all(len(f) == d+1 for _, v in a for f in v)
    width = r+d if local is None else r
    rows = []
    for l in range(m):
        for j in range(r):
            w = []
            for i, v in a:
                f = v[l]
                if local == "infty":
                    f = f[::-1]
                elif local is not None:
                    f = tuple(sum(f[b]*comb(b, k)*local**(b-k) for b in range(k, d+1))
                              for k in range(d+1))
                # Embed R/(p^i) into R by multiplication by p^(n-i).
                w += ([0]*j + [p**(n-i)*x for x in f] + [0]*width)[:width]
            rows.append(w)
    defect = length(rows, p, n)-r*sum(i for i, _ in a)
    return defect if local is None else -defect


def tensor_checks():
    p = 17
    one, t, pt, zero = (1, 0), (0, 1), (0, p), (0, 0)
    line = [(2, [one, pt])]
    reverse = [(2, [t, (p, 0)])]
    singular = reverse
    coupled = [(2, [one, pt, zero]), (1, [zero, one, t])]
    mixed = [(4, [one, pt, zero]), (3, [zero, one, t])]
    other = [(3, [one, (0, p*p), t]), (2, [zero, one, t])]
    cases = [(2, line, line), (2, line, reverse), (2, coupled, coupled),
             (4, mixed, other), (4, mixed, mixed)]
    # The same loss must appear in both the section and the row calculus.
    for r in (2, 4, 7):
        assert samples(singular, p, 2, r) == 1
    for n, a, b in cases:
        c = tensor(a, b, n)
        reduced = ([shorten(a, n-j) for j, _ in b] +
                   [shorten(b, n-i) for i, _ in a])
        for frame in [a, b, c] + reduced:
            if not frame:
                continue
            d = row_defect(frame, p, n, 10)
            assert row_defect(frame, p, n, 11) == d
            assert samples(frame, p, n, 7) == d == samples(frame, p, n, 8)
            assert d == sum(i for i, _ in frame)*(len(frame[0][1][0])-1) - sum(
                row_defect(frame, p, n, 16, z) for z in (0, "infty"))
        e = row_defect(c, p, n, 10)
        separated = sum(row_defect(x, p, n, 10) for x in reduced)
        delta = [row_defect(c, p, n, 16, z)
                 - sum(row_defect(x, p, n, 16, z) for x in reduced)
                 for z in (0, "infty")]
        assert min(delta) >= 0 and separated-sum(delta) == e
        if n == 2:
            assert (e, separated) == ((3, 4) if a == coupled else
                                      (1, 2) if b == line else (2, 2))
        print(f"n={n} tensor lengths {[i for i, _ in c]}: "
              f"separated {separated}, collisions {delta}, degree {e}")


def line_tests():
    p = 17
    one, t, pt, zero = (1, 0), (0, 1), (0, p), (0, 0)
    count = positive = 0
    for n in (2, 3, 4):
        for a in [[(n, [one, pt])], [(n, [t, (p, 0)])],
                  [(n, [one, pt, zero]), (n-1, [zero, one, t])],
                  [(n-1, [one, (0, p*p), t]), (1, [zero, one, t])]]:
            for z in (0, "infty"):
                for h in range(1, n):
                    b = [(n, [t, (p**h, 0)] if z == 0 else [one, (0, p**h)])]
                    c = tensor(a, b, n)
                    loss = row_defect(c, p, n, 14, z)-row_defect(a, p, n, 14, z)
                    loss -= sum(row_defect(shorten(b, n-i), p, n, 14, z)
                                for i, _ in a)
                    generic = sum(max(i-h, 0) for i, _ in a)
                    for r in (7, 8):
                        assert loss == generic-samples(a, p, n, r, (z, h))
                    assert loss >= 0
                    count += 1
                    positive += loss > 0
    assert 0 < positive < count
    print(f"line tests: {count}, of which {positive} detect a drop")


def jet_loss(base, targets, matrices, p, n):
    """Lost length on the initial coefficient, allowing all higher lifts.

    The j-th matrix is diagonal. Targets[j] is the allowed coefficient
    submodule at order j. Compute a rank difference after adjoining all
    higher lift variables and all allowed target vectors.
    """
    m = len(matrices[0])
    h = len(targets)
    rows = []
    for j, target in enumerate(targets):
        rows.extend([0]*(j*m) + v + [0]*((h-j-1)*m) for v in target)

    def lifts(i):
        for v in base:
            yield [0]*(i*m) + [a*b for j in range(h-i)
                               for a, b in zip(matrices[j], v)]

    for i in range(1, h):
        rows.extend(lifts(i))
    initial = length(rows, p, n)
    return length(rows+list(lifts(0)), p, n)-initial


def grades_check():
    p, n, L = 2, 2, 2
    mats = [[comb(g, j) % 4 for g in (0, 2, 4)] for j in range(5)]
    assert mats[2] == [0, 1, 2]
    # All levels in ticks of size 1/L. Test the example and random flags.
    flag = [(4, [1, 1, 1]), (2, [0, 1, 2]), (3, [0, 2, 0])]
    assert [0, 1, 0] not in [list(v) for v in span([v for _, v in flag], p, n, 3)]
    rng = Random(5401)
    yes = no = comparisons = 0
    for case in range(161):
        if case:
            flag = [(rng.randint(1, 5), [rng.randrange(4) for _ in range(3)])
                    for _ in range(rng.randint(1, 6))]
        end = max(a for a, _ in flag)
        steps = {a: [v for i, v in flag if i >= a] for a in range(1, end+1)}
        direct = formal = True
        for a, b in steps.items():
            for j in range(1, a):
                lower = steps[a-j]
                images = [[x*y for x, y in zip(v, mats[j])] for v in b]
                direct &= length(lower+images, p, n) == length(lower, p, n)
            for s in steps:
                loss = jet_loss(b, [steps[s-j] for j in range(s)], mats, p, n)
                automatic = length(b, p, n)-length(steps[max(a, s)], p, n)
                assert automatic <= loss
                formal &= loss == automatic
                comparisons += 1
        assert formal == direct and (case != 0 or formal)
        if formal:
            yes += 1
        else:
            no += 1
    assert min(yes, no) > 20
    print(f"graded flags: {yes} pass, {no} fail, {comparisons} jet tests")


def pencils():
    rng = Random(20261231)
    count = 0
    for p, n in [(2, 2), (2, 4), (3, 3), (5, 2)]:
        mod = p**n

        def profile():
            a = sorted((rng.randrange(7) for _ in range(n)), reverse=True)
            c = sorted((rng.randint(0, x) for x in a), reverse=True)
            return a, c

        def ideal(x, level):
            d = sum(b >= level for b in x)
            return range(0, mod, p**(n-d))

        for v in range(n+1):
            slope = p**v
            for _ in range(12):
                a, c = profile()
                b, w = profile()
                shift = rng.randint(1, 3)
                for cost in (0, shift):
                    total = 0
                    for t in range(1, 7):
                        first = set(ideal(a, t))
                        second = set(ideal(c, t))
                        for s in range(1, 7):
                            common = first.intersection(ideal(b, s))
                            available = second.union(ideal(w, s-cost))
                            lift = {x for x in common if slope*x % mod in available}
                            loss = valuation(len(common), p, n)-valuation(len(lift), p, n)
                            assert len(lift)*p**loss == len(common)
                            total += loss
                    assert total == sum(max(a[i]-c[i-v], 0)*max(b[i]-w[i-v]-cost, 0)
                                        for i in range(v, n))
                    count += 1
    print(f"pencil contact and intersection tests: {count}")


def frobenius_labels():
    # A Teichmueller unit t of exact order 3 in W_2(F_4) has t^2+t+1=0.
    # Work in exponents modulo 3. Here n=d=a=2 and c=2.
    p, n, d, a = 2, 2, 2, 2
    grade = p**a
    c = p**(a-d+1)
    s = p**(n-1)
    desired = p**(a+n-1) % 3
    assert (s*grade) % 3 == (s*c*(grade//c)) % 3 == desired
    assert s*(grade//c) % 3 != desired
    print("non-prime-field label distinguishes the Frobenius substitution")


def thresholds():
    count = 0
    for p, n in [(2, 5), (3, 4), (5, 3), (7, 2)]:
        a = n
        # L=1 and vertical grade p^a. List all positive coefficients,
        # without reducing to the last surviving digit in advance.
        orders = [(j, valuation(comb(p**a, j), p, n)) for j in range(1, p**a+1)]
        for d in range(1, n+1):
            for v in range(d):
                first = min(j for j, depth in orders if v+depth < d)
                assert first == p**(a-d+v+1)
                if v == 0:
                    assert p**a // first == p**(d-1)
                count += 1
    print(f"sharp orbit thresholds: {count}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    singular_point()
    tensor_checks()
    line_tests()
    grades_check()
    pencils()
    thresholds()
    frobenius_labels()
    print("All checks passed.")
