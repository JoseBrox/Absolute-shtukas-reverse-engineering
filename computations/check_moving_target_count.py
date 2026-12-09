"""Exact test of a genus-zero, moving-target instance of the inequality K7,
drafted for checkpoints/F0-5c-C-milnor-wood-template.md (not yet inserted there).

Setting. Over the t-line B = P^1 consider the family of five-pointed projective
lines (P^1; 0, 1, infinity, t, f(t)), where f is a rational function of degree d
with f(t) != t and f not constant equal to 0, 1 or infinity. The classifying
curve is the strict transform of the graph of f in the blow-up of P^1 x P^1 at
(0,0), (1,1), (inf,inf), which is the moduli space of stable five-pointed lines.
With psi the cotangent class at the fifth point one computes

    deg psi = 2d + 1 - m,   m = [f(0)=0] + [f(1)=1] + [f(inf)=inf].

The fibre is singular exactly over

    S(f) = {0, 1, inf}  u  f^{-1}{0, 1, inf}  u  {t : f(t) = t}.

The marked-point version of K7 (base genus 0) predicts deg psi <= #S(f) - 2, i.e.

    #S(f) >= 2d + 3 - m.                                              (*)

For constant targets this would be Riemann-Hurwitz. With the moving target t it
is a second main theorem with one moving target, truncation one and no epsilon.
The marked-point version of K7 is NOT proved in the note. This script only tests
(*) exactly, for every f = P/Q with small integer coefficients, and reports how
often equality holds.

    python3 computations/check_moving_target_count.py

Standard library only; exact rational arithmetic; no floating point. Exit status
0 iff no counterexample is found. A pass is evidence, not a proof.
"""

import itertools
import sys
from fractions import Fraction


def trim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


def deg(p):
    return len(p) - 1          # deg(0) = -1


def add(p, q):
    n = max(len(p), len(q))
    return trim([(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)])


def sub(p, q):
    return add(p, [-c for c in q])


def mul(p, q):
    if not p or not q:
        return []
    r = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                r[i + j] += a * b
    return trim(r)


def rem(p, q):
    p = list(p)
    dq, lq = deg(q), q[-1]
    while deg(p) >= dq:
        c = p[-1] / lq
        s = deg(p) - dq
        for i, b in enumerate(q):
            p[i + s] -= c * b
        p = trim(p)
    return p


def gcd(p, q):
    while q:
        p, q = q, rem(p, q)
    return p


def derivative(p):
    return trim([i * c for i, c in enumerate(p)][1:])


def distinct_roots(p):
    """Number of distinct complex roots of a non-zero polynomial over Q."""
    if deg(p) <= 0:
        return 0
    return deg(p) - deg(gcd(p, derivative(p)))


def value(p, x):
    acc = Fraction(0)
    for c in reversed(p):
        acc = acc * x + c
    return acc


T = [Fraction(0), Fraction(1)]            # the polynomial t
T_MINUS_1 = [Fraction(-1), Fraction(1)]   # t - 1


def check(P, Q):
    """Return (d, m, n) for f = P/Q, or None if f is excluded."""
    if not Q:
        return None                        # f = infinity
    if not P:
        return None                        # f = 0
    if deg(gcd(P, Q)) > 0:
        return None                        # not in lowest terms: skipped (its reduced form may fall outside the ranges)
    if not sub(P, Q):
        return None                        # f = 1
    fixed = sub(P, mul(T, Q))              # zeros: finite fixed points of f
    if not fixed:
        return None                        # f = t
    d = max(deg(P), deg(Q))
    m = 0
    if value(P, 0) == 0:
        m += 1                             # f(0) = 0   (then Q(0) != 0, lowest terms)
    if value(Q, 1) != 0 and value(P, 1) == value(Q, 1):
        m += 1                             # f(1) = 1
    if deg(P) > deg(Q):
        m += 1                             # f(inf) = inf
    product = T
    for factor in (T_MINUS_1, P, sub(P, Q), Q, fixed):
        product = mul(product, factor)
    n = 1 + distinct_roots(product)        # the point t = infinity is always in S(f)
    return d, m, n


def polys(max_deg, coeffs):
    for c in itertools.product(coeffs, repeat=max_deg + 1):
        yield trim([Fraction(x) for x in c])


def run(max_deg, coeffs):
    tested = equal = 0
    worst = None
    for P in polys(max_deg, coeffs):
        for Q in polys(max_deg, coeffs):
            if Q and Q[-1] < 0:
                continue                   # P/Q = (-P)/(-Q): keep one representative
            r = check(P, Q)
            if r is None:
                continue
            d, m, n = r
            tested += 1
            slack = n - (2 * d + 3 - m)
            if slack == 0:
                equal += 1
            if slack < 0:
                print("COUNTEREXAMPLE  P=%s  Q=%s  d=%d m=%d #S=%d" % (
                    [str(c) for c in P], [str(c) for c in Q], d, m, n))
                worst = slack if worst is None else min(worst, slack)
    return tested, equal, worst


def main():
    ok = True
    plan = [(1, range(-4, 5)), (2, range(-2, 3)), (3, range(-1, 2)), (4, range(-1, 2))]
    total = 0
    for max_deg, coeffs in plan:
        tested, equal, worst = run(max_deg, coeffs)
        total += tested
        print("degree <= %d, coefficients in [%d, %d]: %d pairs (P, Q), %d with equality, %s" % (
            max_deg, min(coeffs), max(coeffs), tested, equal,
            "no counterexample" if worst is None else "COUNTEREXAMPLE (slack %d)" % worst))
        ok = ok and worst is None
    print("%d pairs (P, Q) tested (multiples and overlapping ranges counted again), %s" % (total, "0 counterexamples" if ok else "FAILED"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
