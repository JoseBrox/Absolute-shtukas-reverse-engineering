"""CP-099. Rigorous integer interval tests and independent finite diagnostics.
Python 3.12 standard library only. Run without -O.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import comb
from itertools import product
import json

if not __debug__:
    raise RuntimeError("Run with Python assertions enabled")
P = 1 << 160
N = 60


def ceildiv(x, y):
    return -(-x // y)


def unitlog(a, b):
    """Bounds scaled by P for log(a/b) with 1 <= a/b <= 2."""
    assert b <= a <= 2*b
    z, t = a-b, a+b
    lo, hi = P*z//t, ceildiv(P*z, t)
    l = h = 0
    for j in range(N):
        l += 2*lo // (2*j+1)
        h += ceildiv(2*hi, 2*j+1)
        lo = lo*z*z//(t*t)
        hi = ceildiv(hi*z*z, t*t)
    # The uncounted tail is at most 2 z'^(2N+1)/(1-z'^2), z'=z/t<=1/3.
    return l, h+ceildiv(9*hi, 4)


L2, U2 = unitlog(2, 1)
L43, U43 = unitlog(4, 3)


@lru_cache(None)
def logint(a):
    assert a >= 1
    e = a.bit_length()-1
    l, h = unitlog(a, 1 << e)
    return l+e*L2, h+e*U2


def negmlog(x, d):
    if x == 0:
        return 0, 0
    a, b = logint(d)
    c, e = logint(x)
    return x*(a-e), x*(b-c)  # scaled by d*P


def envelope(b, k):
    d, a, s = 1 << b, 0, 0
    small = exact = 0
    first_bad = None
    # By symmetry only the knots at or below 1/2 are needed.
    for j in range((b+1)//2):
        c = comb(b, j)
        a += c
        s += c*(b-2*j)
        assert 2*a <= d and 0 < s <= b*a
        # Independently telescope the first binomial moment.
        assert s == b*comb(b-1, j)
        if a*(1 << 64) <= d:
            assert 4*64*L2 > k*b*U43
            small += 1
            continue
        x, y = negmlog(a, d)
        z, t = negmlog(d-a, d)
        lo = 4*(x+z)-k*s*U43
        hi = 4*(y+t)-k*s*L43
        assert lo > 0 or hi < 0
        if hi < 0 and first_bad is None:
            first_bad = j
        exact += 1
    return dict(blocks=b, multiplier=k, tiny=small, interval=exact,
                first_negative_knot=first_bad)


def atan_recip(q):
    # Alternating sums with even then odd term counts.
    a = sum((Q((-1)**n, (2*n+1)*q**(2*n+1)) for n in range(20)), Q())
    return a, a+Q(1, 41*q**41)


l, h = atan_recip(5)
s, t = atan_recip(239)
pi0, pi1 = 16*l-4*t, 16*h-4*s  # Machin's identity


def gaussian(b, e):
    m = b*e
    assert m > 1
    a = sum((Q(comb(2*n, n), (2*n+1)*(4*m)**n) for n in range(10)), Q())
    # sqrt(m) asin(1/sqrt(m)), with coefficients <= 1
    z = a+Q(1, (m-1)*m**9)
    # Square both positive sides to avoid numerical square roots.
    lo = (b*a*L43)**2 - m*(4*pi1*U2)**2
    hi = (b*z*U43)**2 - m*(4*pi0*L2)**2
    assert lo > 0 or hi < 0
    return dict(blocks=b, denominator_factor=e, exceeds=lo > 0)


def determinant(a):
    a = [list(row) for row in a]
    sign, den = 1, 1
    for i in range(len(a)-1):
        j = next((j for j in range(i, len(a)) if a[j][i]), None)
        if j is None:
            return 0
        if j != i:
            a[i], a[j] = a[j], a[i]
            sign *= -1
        for r in range(i+1, len(a)):
            for c in range(i+1, len(a)):
                p = a[r][c]*a[i][i]-a[r][i]*a[i][c]
                assert p % den == 0
                a[r][c] = p//den
        den = a[i][i]
    return sign*a[-1][-1] if a else 1


def test_layer_selection():
    """Meet over free letters, then join over prescribed ones."""
    counts = {}
    for b in range(1, 5):
        d = 1 << b
        full, universe = d-1, (1 << d)-1
        passed = 0
        for family in range(1 << d):
            if any((family >> x) & 1 and not ((family >> (x | (1 << j))) & 1)
                   for x in range(d) for j in range(b)):
                continue
            steps = [sum(1 << x for x in range(d)
                         if (family >> (full ^ (x ^ y))) & 1) for y in range(d)]
            count = 0
            for S in range(d):
                meets = {}
                for y, step in enumerate(steps):
                    meets[y & S] = meets.get(y & S, universe) & step
                mask = 0
                for term in meets.values():
                    mask |= term
                assert mask == (universe if (family >> S) & 1 else 0)
                count += int(bool(mask))
            assert count == family.bit_count()
            passed += 1
        counts[b] = passed
    assert list(counts.values()) == [3, 6, 20, 168]
    return counts


def test_selection():
    """V7, in units of log Nv. Include a negative value and a partial cap."""
    choices, saturated = 0, 0
    for e1, e2, f1, f2 in product(range(1, 4), repeat=4):
        n = (e1*f1, e2*f2)
        f = (f1, f2)
        for a1, a2 in product([-2, 0, 1, Q(3, 2), 2, 4], repeat=2):
            h = [a1*f1, a2*f2]
            # Compute the selected-place mean using the lower-field cap.
            mean = sum(Q(m, sum(n))*min(Q(x, m), 1) for m, x in zip(n, h))
            upper = sum(min(x, cap) for x, cap in zip(h, f))
            loss = mean*sum(n)-upper
            assert loss == sum(min(x, m)-min(x, cap)
                               for x, m, cap in zip(h, n, f))
            assert 0 <= loss <= sum(n)-sum(f)
            assert all(m*min(Q(x, m), 0) == min(x, 0) for m, x in zip(n, h))
            saturated += (loss == sum(n)-sum(f) and loss > 0)
            choices += 1
    assert saturated > 0
    return dict(local_cases=choices, positive_full_loss=saturated)


def diagnostic():
    # Three-block minor and exact trine Gram determinants on all distinct
    # threshold sets produced by integer gaps 0..3, including ties.
    minor = determinant([[int(i != j) for j in range(3)] for i in range(3)])
    assert abs(minor) == 2  # singleton rows vs complementary pair columns of zeta
    counts = {}
    for b in range(1, 5):
        sets = set()
        cube = list(product((0, 1), repeat=b))
        for gaps in product(range(4), repeat=b):
            score = [sum(x*y for x, y in zip(gaps, z)) for z in cube]
            for t in set(score) | {max(score)+1}:
                sets.add(tuple(z for z, k in zip(cube, score) if k >= t))
        for A in sets:
            gram = [[(-1)**(b-u)*2**u
                     for y in A for u in [sum(i == j for i, j in zip(x, y))]]
                    for x in A]
            # In G^tensor b the gram determinant is det(gram)/3^(b*|A|/2).
            drift = sum(2*sum(x)-b for x in A)
            assert drift >= 0
            assert determinant(gram)**2 * 3**drift == 3**(b*len(A))*4**drift
        counts[b] = len(sets)
    # Integer entropies for row and column aggregation in the proof.
    tested = 0
    for d in range(1, 22):
        for i in range(d+1):
            for j in range(d-i+1):
                row = [i, j, d-i-j]
                # H(row) >= sum h(1-w). All powers have integer exponents.
                assert d**d * i**i*j**j*(d-i-j)**(d-i-j) <= (
                    (d-i)**(d-i)*(d-j)**(d-j)*(i+j)**(i+j))
                assert (d-i)**(d-i)*(d-j)**(d-j) <= d**d*(d-i-j)**(d-i-j)
                tested += 1
    # CP098-W change of integral complement and CP098-M metric discrepancy.
    for p in (2, 3, 5, 7, 11, 13):
        assert determinant([[1+(-1)**p*p**(p-1), (-1)**p*p**(p-2)], [p, 1]]) == 1
    assert determinant([[2, -1], [-1, 2]]) == 3
    return dict(threshold_sets=counts, three_block_minor=minor,
                entropy_checks=tested, integral_complements=6)


def main():
    env = [envelope(b, k) for k, b in [(2,145),(2,146),(1,583),(1,584)]]
    assert [a['first_negative_knot'] for a in env] == [None,72,None,290]
    gauss = [gaussian(b,e) for e,b in [(1,916),(1,917),(2,1833),(2,1834)]]
    assert [a['exceeds'] for a in gauss] == [False,True,False,True]
    print(json.dumps(dict(envelopes=env, gaussian=gauss,
                          upper_sets=test_layer_selection(),
                          selection=test_selection(), **diagnostic()), indent=2))


if __name__ == '__main__':
    main()
