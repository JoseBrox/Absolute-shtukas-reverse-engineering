"""CP-117 bounds and finite tests. Python 3.12.16 and SymPy 1.14.0.
Run with assertions enabled. Normalization and Taylor routine from CP-115.
"""
from functools import cache
from fractions import Fraction as Q
from itertools import product
from math import factorial
from random import Random

from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form


zero, one, half = Q(0), Q(1), Q(1, 2)
lo = Q("0.39894228040")
hi = Q("0.39894228041")


def normalizer():
    def atan(q, n):
        return sum(Q((-1)**i, (2*i+1)*q**(2*i+1)) for i in range(n+1))
    # Machin's identity, alternating bounds
    pi0 = 16*atan(5, 11)-4*atan(239, 4)
    pi1 = 16*atan(5, 12)-4*atan(239, 3)
    assert 2*pi1*lo**2 < 1 < 2*pi0*hi**2


@cache
def gaussian(x):
    """Enclose the upper tail and density by Taylor's signed remainders."""
    assert isinstance(x, Q) and 0 <= x <= 4
    term = one
    integral = density = zero
    for i in range(55):
        integral += term*x/(2*i+1)
        density += term
        if i == 53:
            il, dl = integral, density
        term *= -x*x/(2*(i+1))
    assert 0 < dl <= density and 0 <= il <= integral
    return half-hi*integral, half-lo*il, lo*dl, hi*density


@cache
def tail(x):
    l, h = gaussian(min(x, Q(4)))[:2]
    d = 10**7
    return (Q(int(l*d), d) if x <= 4 else zero), Q(int(h*d)+1, d)


@cache
def nlog(x):
    # Lower bound by the expansion of 2 atanh((1-x)/(1+x)).
    assert 0 < x <= 1
    r = (1-x)/(1+x)
    s = r
    total = zero
    for j in range(22):
        total += s/(2*j+1)
        s *= r*r
    return Q(int(2*total*10**8), 10**8)


def H(x):
    return x*nlog(x)+(1-x)*nlog(1-x) if 0 < x < 1 else zero


@cache
def price(x):
    return 2*H(x)+2*nlog(half)+(1-x)*H(half/(1-x))


def interval(x, y):
    ul, uh = tail(y)[0], min(half, tail(x)[1])
    lower = min(price(ul), price(uh))
    g = min(half-ul, uh)
    if x >= Q(1, 10) and y <= 2:
        s = zero
        for j in range(2, 42, 2):
            s += 2*(tail(y*j)[0]-tail(x*(j+1))[1])
            g = min(g, uh-s)
            if j*x >= 4:
                break
    if lower >= 24*g:
        return 1
    assert y-x >= Q(1, 10**6), (x, y, float(lower), float(g))
    mid = (x+y)/2
    return interval(x, mid)+interval(mid, y)


def certify():
    normalizer()
    assert 24*tail(Q(2))[1] < 2*nlog(half)
    assert sum(Q(24**i, factorial(i)) for i in range(48)) > 26000000000
    total = interval(zero, Q(1, 10))+interval(Q(1, 10), Q(2))
    print("24 G <= C certified on", total, "rational intervals in [0,2] and the outer tail")


def score(w, i):
    return sum(a*(-1 if i >> j & 1 else 1) for j, a in enumerate(w))


def fourth(w, a):
    """Word matrix in diagonal coordinates with high axis rows retained."""
    b = 1 << len(w)
    source = [i for i in range(b) if score(w, i) > a]
    rows = [i for i in range(b) if score(w, i) < -a]
    assert len(rows) == len(source)
    if not source:
        return ()
    # Transform the indicator of the positive threshold to its Mobius differences.
    def entry(k, i):
        if i & k != i:
            return 0
        return sum((-1)**((k ^ h).bit_count()) for h in range(b)
                   if i & h == i and k & h == h and score(w, h) > 0)
    A = Matrix([[entry(k, i) for i in source] for k in rows])
    return tuple(abs(int(t)) for t in smith_normal_form(A, domain=ZZ).diagonal() if t)


def first_exit(w, a):
    val = 0
    for word in product((-1, 1), repeat=len(w)):
        s = [x*y for x, y in zip(word, w)]
        d = 0
        for j, x in enumerate(s):
            d += x
            if 2*abs(d) > a:
                val += sum(s[j+1:]) > a+abs(d)
                break
    return val


def finite():
    rng = Random(117)
    cases = positive = torsion = singular = 0
    for n in range(2, 8):
        for j in range(24):
            w = ((1,)*n if j < 4 else tuple(rng.randint(1, 8) for _ in range(n)))
            a = (j+1 if j < 4 else rng.randrange(1, max(w)*2+1))
            ranks = fourth(w, a)
            low = first_exit(w, a)
            # Smith divisibility means the number of units is the least rank
            # over all fields. The inequality must hold for every order.
            assert low <= ranks.count(1)
            assert first_exit(w[::-1], a) <= ranks.count(1)
            positive += low > 0
            torsion += any(t > 1 for t in ranks)
            singular += len(ranks) < sum(score(w, i) > a for i in range(1 << n))
            cases += 1
    assert positive and torsion and singular
    print(cases, "Smith tests, each in two orders,", positive, "positive forward bounds,",
          torsion, "nontrivial torsion,", singular, "rationally singular")


def phases():
    from collections import Counter

    @cache
    def character(p, v):
        # Signed Weyl lengths, not the product used for the smoothing proof.
        high = 1
        shifts = [0]
        while v >= p*high:
            d = (v//high) % p
            if d:
                shifts = [a+s*d*high for a in shifts for s in (-1, 1)]
            high *= p
        lead = (v//high)*high
        return Counter(i for a in shifts for i in range(1-lead-a, lead+a, 2))

    total = 0
    for p in (2, 3, 5, 7):
        for L in (p, p*p):
            for v in range(1, 301):
                c = character(p, v)
                q = character(p, v//L) if v >= L else Counter()
                for m in range(1, v//L+3):
                    x = m*L
                    y = L*(2*c[x]+c[x-1]+c[x+1])
                    z = 2*q[m]+q[m-1]+q[m+1]
                    assert y*max(1, q.total()) == z*c.total()
                    total += 1
    print(total, "smoothed character identities at 2,3,5,7")


def scalar_changes():
    from math import prod
    from sympy import eye, kronecker_product as kron
    from sympy.polys.matrices.normalforms import smith_normal_decomp

    # L' is the inverse image of the line (1,1) modulo p in dimension two.
    # Primitive vectors use the corresponding line intersection in either lattice.
    # Start with overlapping cuts and then use whole columns until full.
    def check(A, vs, b):
        ambient = eye(2*b)
        charges = []
        for j, added in enumerate([A]+[kron(x, eye(b)) for x in vs]):
            M = ambient*added
            if not M.rows or not M.cols:
                charges.append((0, 1))
                continue
            D, S, T = smith_normal_decomp(M.to_DM().convert_to(ZZ))
            diag = [abs(int(x)) for x in D.to_Matrix().diagonal() if x]
            charges.append((len(diag), prod(diag)))
            ambient = S.to_Matrix()[len(diag):, :]*ambient
        assert not ambient.rows
        return charges

    count = 0
    for p in (2, 3, 5, 7):
        base = Matrix([[1, 0], [1, p]])
        vectors = [Matrix([1, 1]), Matrix([1, -1]), Matrix([0, 1])]
        for first in range(5):
            for second in range(5):
                # Packet rank four. Use a word frame on the first axis
                # and the integral subset-incidence basis on the diagonal.
                c1 = eye(4)[:, :first]
                c2 = kron(Matrix([[1, 0], [1, 1]]), Matrix([[1, 0], [1, 1]]))[:, :second]
                old = Matrix.diag(c1, c2)
                new = kron(base.inv()*p, eye(4))*old
                os = check(old, vectors, 4)
                ratios = [1 if (x[1]-x[0]) % p == 0 else p for x in vectors]
                ns = check(new, [base.inv()*m*x for x, m in zip(vectors, ratios)], 4)
                assert [r for r, _ in os] == [r for r, _ in ns]
                new_index = prod(t for r, t in ns)
                old_index = prod(t for r, t in os)
                scalar = prod(m**r for m, (r, _) in zip(ratios, os[1:]))
                assert old_index*p**(first+second)*scalar == new_index*p**4
                count += 1
    print(count, "exact scalar lattice changes with successive saturation")


if __name__ == "__main__":
    certify()
    finite()
    phases()
    scalar_changes()
