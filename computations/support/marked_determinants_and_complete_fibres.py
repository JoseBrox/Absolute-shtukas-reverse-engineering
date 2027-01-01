#!/usr/bin/env python3
"""Finite checks for AP-007.34x8j28. Python 3.11+, mpmath for the final part.

python3 -B marked_determinants_and_complete_fibres.py
python3 -B marked_determinants_and_complete_fibres.py --exact

No random samples or external files. Run with assertions enabled.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial, gcd, inf
import sys


def order(a, p):
    if not a:
        return inf
    k = 0
    while a % p == 0:
        k += 1
        a //= p
    return k


def two_minors(rows):
    for (a, b), (c, d) in combinations(rows, 2):
        yield a*d - b*c


def graph_checks():
    # Use a primitive but noncoordinate rank-two restriction in three variables.
    # Allow a nonprimitive frame of this same subspace.
    n = 0
    for t, u in ((0, 0), (1, 1), (-1, 2)):
        for f, g in ((1, 1), (2, 7)):
            W = [(f, 0), (0, g), (t*f, u*g)]
            for a, b, d, e in ((2, 0, 0, 7), (0, 2, 7, 0),
                               (1, 0, 0, 14), (3, 5, 6, 10)):
                D = [(a, b, 1), (d, e, 2)]
                DW = [tuple(sum(row[j]*W[j][i] for j in range(3)) for i in range(2))
                      for row in D]
                # Real graph Gram in a diagonal metric. No independent maxima.
                weights = (2, 3, 5, 7, 11)
                rows = W + DW
                vol2 = sum(v*v*r*s for v, (r, s) in
                           zip(two_minors(rows), combinations(weights, 2)))
                h = [[sum(r[i]*r[j]*wt for r, wt in zip(rows, weights))
                      for j in range(2)] for i in range(2)]
                assert vol2 == h[0][0]*h[1][1] - h[0][1]**2
                for p, k in ((2, 1), (2, 3), (3, 2), (7, 1), (7, 2)):
                    q = p**k
                    # Clear denominator p^k of the full graph.
                    base = [(q*x, q*y) for x, y in W]
                    length = (min(order(v, p) for v in two_minors(base))
                              - min(order(v, p) for v in two_minors(base + DW)))
                    # Enumerate independently on S intersect Z^3, retaining labels.
                    images = {tuple((x*i + y*j + (t*i+u*j)*l) % q
                                    for x, y, l in D)
                              for i, j in product(range(q), repeat=2)}
                    assert p**length == len(images)
                    n += 1
    for D, val, cap in [([(2, 0), (0, 7)], 250, (0, 1)),
                        ([(0, 2), (7, 0)], 250, (1, 0)),
                        ([(1, 0), (0, 14)], 394, (1, 1))]:
        assert sum(v*v for v in two_minors([(1, 0), (0, 1)] + D)) == val
        assert gcd(*(a for row in D for a in row)) == 1
        assert abs(next(two_minors(D))) == 14
        assert tuple(int(any(row[0] % p for row in D)) for p in (2, 7)) == cap
    print(n, "graph restrictions and the three two-column controls")


def expand(ell, m, B, C, phase):
    """Expand F exactly in Z[zeta,i] in the original coordinates.

    phase = 0 for 1, 1 for i. Rows indexed by degree in Y.
    """
    coeff = [[0]*(2*ell) for _ in range(m*ell+1)]
    for j in range(m+1):
        a, b = ell*(m-j), ell*j
        i = phase*j % 4
        low = comb(m, j)*(B+C*(-1)**j)*((-1)**(i//2))
        if not low:
            continue
        qr = [comb(b, k) for k in range(b+1)]
        for t in range(a+1):
            c = comb(a, t)*low
            for k, w in enumerate(qr):
                coeff[t+k][(t-k) % ell+(i % 2)*ell] += c*w
    # Reduce 1 + zeta + ... + zeta^(ell-1) = 0.
    return [([row[j]-row[ell-1] for j in range(ell-1)],
             [row[j+ell]-row[-1] for j in range(ell-1)]) for row in coeff]


def binary_gcd(a, b):
    """GCD over F2, bit n the coefficient of X^n."""
    while b:
        while a.bit_length() >= b.bit_length():
            a ^= b << (a.bit_length()-b.bit_length())
        a, b = b, a
    return a


def coefficient_orders(ell, m, B, C, phase):
    # At 2 take i-1 as uniformizer and reduce in F2[X]/Phi_ell.
    # At ell use zeta-1 and reduce in F_ell[I]/(I^2+1).
    # In each case also verify the claimed minimum at EVERY residue component.
    data = expand(ell, m, B, C, phase)
    j2 = min(min(2*order(x+y, 2), 1+2*order(y, 2))
             for a, b in data for x, y in zip(a, b))
    divisor = (1 << ell) - 1
    for a, b in data:
        row = b if j2 % 2 else [x+y for x, y in zip(a, b)]
        bits = sum(((x >> (j2//2)) & 1) << j for j, x in enumerate(row))
        divisor = binary_gcd(divisor, bits)
    assert divisor == 1
    weight = ell-1
    items = [(j, sum(comb(t, j)*a[t] for t in range(j, weight)),
              sum(comb(t, j)*b[t] for t in range(j, weight)))
             for a, b in data for j in range(weight)]
    jl = min(j+weight*min(order(x, ell), order(y, ell)) for j, x, y in items)
    leading = [(x//ell**(jl//weight), y//ell**(jl//weight))
               for j, x, y in items if j == jl % weight]
    assert any(x % ell or y % ell for x, y in leading)
    for i in range(ell):
        if (1+i*i) % ell == 0:
            assert any((x+i*y) % ell for x, y in leading)
    return Q(j2, 2), Q(jl, weight)


def finite_tests():
    cases = [(7, 28, 5487, 1, 1)]
    for ell, m, phase in product((3, 5, 7), (2, 4, 6, 8), (0, 1)):
        for B, C in ((1, 1), (3, -7), (7, 2), (ell**5, 1),
                     (1-2**6*ell**2, -1), (-1, 2**6*ell**2+1),
                     (2**4*ell**3-(-1)**(m//2), 1)):
            assert B*C*(B+C) and gcd(B, C) == 1
            cases.append((ell, m, B, C, phase))
    for ell, m, B, C, phase in cases:
        cap = Q(ell, ell-1)
        p2 = min(order(B+C, 2), 1+order(m, 2))
        pl = (min(order(B+C*(-1)**(m//2), ell), order(m, ell)+cap)
              if phase else min(order(B, ell), m*cap))
        assert coefficient_orders(ell, m, B, C, phase) == (p2, pl)
    print(len(cases), "exact binary forms, tested at every component above 2 and ell")


def newton_counts(p):
    # Translate f=Z^28+5487 at 1 above 2 or -i above 7.
    # Both centres are units with 28th power one.
    hull = []
    for j in range(29):
        v = order(comb(28, j) if j else 5488, p)
        while len(hull) > 1:
            (a, u), (b, w) = hull[-2:]
            if (w-u)*(j-b) < (v-w)*(b-a):
                break
            hull.pop()
        hull.append((j, v))
    histogram = Counter()
    for (a, u), (b, w) in zip(hull, hull[1:]):
        histogram[min(Q(p, p-1) if p == 7 else 1, Q(u-w, b-a))/Q(7)] += 7*(b-a)
    expected = ({Q(1, 7): 14, Q(1, 14): 14, 0: 168} if p == 2
                else {Q(1, 6): 7, Q(1, 42): 42, 0: 147})
    assert histogram == expected
    assert sum(q*n for q, n in histogram.items()) == (3 if p == 2 else Q(13, 6))
    print("p =", p, hull, histogram)
    return histogram


def opposite_checks(two, seven):
    # For 7 take both a root with loss and its opposite, which has none.
    # For 2 their losses agree. A triple gives (# roots, b_z, e_z+e_-z).
    trials = {}
    trials[2] = [(n//7, h*7, 0) for h, n in two.items()]
    trials[7] = [(2*n//7, 0, h) for h, n in seven.items() if h]
    trials[7].append((28-sum(row[0] for row in trials[7]), 0, 0))
    for p in (3, 31, 59):
        trials[p] = [(28, 0, 0)]
    for p, cases in trials.items():
        d = Q(1, 6) if p == 7 else Q(0)
        counts = Counter()
        for roots, b, e in cases:
            s = 2*order(2, p)+Q(order(5487, p), 28)-2*b
            u = min(s/Q(7), d)
            counts[d-e+u] += 6*roots
            counts[d-e+s-6*u] += roots
        expected = ({Q(1, 28): 28, 0: 168} if p not in (2, 7) else
                    {2: 24, 1: 2, 0: 170} if p == 2 else
                    {Q(1, 6): 98, Q(1, 7): 84, 0: 14})
        assert counts == expected
        print("opposite indices at", p, counts)


def discriminant_check(ell, m, B, C, phase):
    # Independent check modulo several split primes. Use the original F(X,1).
    # If N=m*ell and leading coefficient L is nonzero, disc F is
    # (-1)^(N(N-1)/2) resultant(F,F') / L. Ignore the allowed root of unity.
    def resultant(f, g, p):
        while g and not g[-1]:
            g.pop()
        if not g:
            return 0
        n, k = len(f)-1, len(g)-1
        if k == 0:
            return pow(g[-1], n, p)
        r = f[:]
        while r and len(r) >= len(g):
            a = r[-1]*pow(g[-1], -1, p) % p
            for j in range(len(g)):
                r[-1-j] = (r[-1-j] - a*g[-1-j]) % p
            while r and not r[-1]:
                r.pop()
        if not r:
            return 0
        return ((-1)**(n*k)*pow(g[-1], n-len(r)+1, p)
                * resultant(g, r, p)) % p

    a, n = B+C, m*ell
    form = expand(ell, m, B, C, phase)
    for p in (421, 2521, 3361):
        assert all(p % j for j in range(2, int(p**.5)+1))
        assert (p-1) % (4*ell) == 0 and n*B*C*a % p
        i = next(x for x in range(2, p) if (x*x+1) % p == 0)
        z = next(x for x in range(2, p) if pow(x, ell, p) == 1)
        f = [sum((x+i*y)*pow(z, j, p) for j, (x, y) in enumerate(zip(r, s))) % p
             for r, s in reversed(form)]
        eps = i**phase
        lead = (C*(1-eps)**m+B*(1+eps)**m) % p
        assert f[-1] == lead != 0
        disc = resultant(f, [(j*f[j]) % p for j in range(1, n+1)], p)*pow(lead, -1, p)
        pred = (pow(pow(z, -1, p)-z, n*(n-1), p)*pow(n, n, p)*pow(2, n*(m-1), p)
                *pow(a, 2*(ell-1), p)*pow(B*C, ell*(m-1), p))
        assert (disc-pred) % p == 0 or (disc+pred) % p == 0



def exponential_lower(x):
    return sum(x**j/factorial(j) for j in range(33))


def cubic_bounds():
    for a, y, z, r in [(Q(1, 6), 3030, 1740, 277), (Q(455, 1000), 5916, 1855, 309),
                       (Q(1, 2), 6300, 1870, 313)]:
        y, z, r = Q(y, 10000), Q(z, 1000), Q(r, 1000)
        assert a**2 < y**3
        assert z**3 > 3*y*z+4-2*a
        assert z < exponential_lower(2*r)
    z = Q(2087, 1000)
    assert z**3-3*z > 0 and (z**3-3*z)**2 > 8
    assert z < exponential_lower(Q(736, 1000))
    radical = Q(4123106, 1000000)
    assert radical**2 > 17
    assert (107+51*radical)/4 < exponential_lower(12*Q(364458, 1000000))
    print("five rational archimedean bounds")


def real_check(ell, m, B, C):
    import mpmath as mp
    mp.mp.dps = 65
    beta = mp.mpf(1)/ell
    B, C = mp.mpc(B), mp.mpc(C)
    A = B+C
    M = max(abs(A), abs(B), abs(C))
    z = mp.root(-mp.mpc(B)/C, m)
    root = mp.root(1, m, 1)
    f = lambda y: abs(1+y)**(2*beta)+abs(1-y)**(2*beta)
    direct = mp.fsum(mp.log(f(z*root**j)) for j in range(m))/(2*m)
    direct += mp.log(mp.mpf(abs(C))/M)/(m*ell)
    a, b, c = (mp.mpf(abs(x))/M for x in (A, B, C))
    angle = mp.pi/ell
    P, d = mp.root(b*b, m)+mp.root(c*c, m), mp.root((b*c)**2, m)

    def integrand(x):
        # t=((1-sqrt(r))/(1+sqrt(r)))^(1/ell), so r(t) decreases from 1 to 0.
        weight = mp.sin(angle)/mp.pi/(1+2*x*mp.cos(angle)+x**2)
        r = ((1-x**ell)/(1+x**ell))**2
        y = (P+mp.sqrt(P**2-4*r*d))/2
        return weight*mp.log(y**m+(P-y)**m+r**(m//2)*(a*a-b*b-c*c))

    integral = mp.log(2)/2+mp.quad(integrand, [0, mp.mpf(1)/2, 1])/m
    assert abs(integral-direct) < mp.mpf("1e-54")
    total = direct+mp.log(M)/(m*ell)+mp.log(ell)/(2*(ell-1))
    print("ell, m =", ell, m, "R =", mp.nstr(direct, 34),
          "before deductions =", mp.nstr(total, 34))


if __name__ == "__main__":
    if not __debug__ or sys.argv[1:] not in ([], ["--exact"]):
        raise SystemExit("Run with assertions enabled and, optionally, --exact")
    graph_checks()
    finite_tests()
    opposite_checks(newton_counts(2), newton_counts(7))
    for params in [(3, 2, 1, 2, 0), (3, 4, 17, -5, 1), (5, 6, 8, 1, 1),
                   (7, 28, 5487, 1, 1)]:
        discriminant_check(*params)
    print('12 discriminant checks by resultants')
    cubic_bounds()
    if not sys.argv[1:]:
        real_check(7, 28, 5487, 1)
        real_check(3, 4, 19, -7)
        real_check(3, 2, 19, -7)
        real_check(3, 4, 1, 1)
        real_check(5, 6, 3+4j, -1+2j)
        real_check(11, 12, 1j, 1)
