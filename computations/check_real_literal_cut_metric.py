"""Reproduce CP380's declared metric on actual placed words, with exact coefficients."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import lcm

from check_literal_bit_pasting import E, P, V, W6, bit, word


def mono(k, c=1):
    q, r = divmod(k, 7)
    return tuple(Q(c) * 6**q if j == r else Q(0) for j in range(7))


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def scale(a, n):
    return tuple(n*x for x in a)


def sub(a, b):
    return add(a, scale(b, -1))


def mul(a, b):
    out = mono(0, 0)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            if x and y:
                out = add(out, mono(i+j, x*y))
    return out


zero, one, u2 = mono(0, 0), mono(0), mono(2)
d = add(one, u2)
d_inv = tuple(sum((mono(2*j, (-1)**j)[i] for j in range(7)), Q(0))/37
              for i in range(7))
assert mul(d, d_inv) == one
assert (pow(-6, 7, 37), pow(-6, 2, 37)) == (6, 36)

rho = (0, 1, 3, 2)
actual = Counter((k, w) for p in V for (_, k), pair in P[p].items() for w in pair)
assert set(actual.values()) == {8} and len(actual) == 12
for p in V:
    pp = tuple(rho[j] for j in p)
    assert {(k, tuple(word(rho, w) for w in pair))
            for (_, k), pair in P[p].items()} == {
                (k, pair) for (_, k), pair in P[pp].items()}

sq = lambda x: mul(x, x)
bits = [(k, j) for k in (4, 5) for j in range(3)]
wgt = {4: u2, 5: one}                # multiply full squared norm by u^10
counts = Counter()
for mask in product((-1, 0, 1), repeat=4):
    if mask == (-1,)*4:
        continue
    selected = {w for w in W6 if all(e < 0 or bit(w, j) == e
                                   for j, e in enumerate(mask))}
    if not selected:
        continue
    assert all(len(selected & pair) <= 1 for pair in E)
    m = len(selected)
    counts[m] += 1
    kept = {(k, j): next(iter(E[j] & selected)) for k, j in bits if E[j] & selected}
    x = {key: mono(key[0]+w%4, (-1)**w) for key, w in kept.items()}
    linear, fixed = zero, zero
    for (k, j), v in x.items():
        linear = add(linear, mul(wgt[k], v))
        fixed = add(fixed, mul(wgt[k], sq(v)))
    bopt = scale(mul(linear, d_inv), Q(2, 3+m))
    cs = scale(d, Q(3+m, 2))
    q2 = sub(scale(fixed, 2), mul(cs, sq(bopt)))
    for b in (zero, bopt, mono(7), mono(10, -3)):
        full = zero
        for k, j in bits:
            s = (add(sq(x[k, j]), sq(sub(b, x[k, j]))) if (k, j) in x
                 else scale(sq(b), Q(1, 2)))
            full = add(full, mul(wgt[k], s))
        assert full == add(q2, mul(cs, sq(sub(b, bopt))))
assert sum(counts.values()) == 62 and set(counts) == {1, 2, 3}

# Uniform integer clearers, independently from the coefficient denominators
# for all monic basis inputs. The required quotient is B/U^7 and, for
# untouched pairs, t/U^5; regularity of U permits computation in Q[U].
uinv2 = mono(5, Q(1, 6))
multipliers = []
for m in (1, 2, 3):
    all_denoms = []
    for j in range(7):
        r = scale(mul(mono(j), d_inv), Q(1, 3+m))
        all_denoms.extend(c.denominator for c in scale(mul(r, uinv2), 2))
        if m < 3:
            all_denoms.extend(c.denominator for c in r)
    multipliers.append(lcm(*all_denoms))
assert multipliers == [444, 555, 666]

# Site 0+ intersect site 3+, with d the actual retained word.
only_d = {w for w in W6 if bit(w, 0) and bit(w, 3)}
assert only_d == {9}
a4, a5 = add(one, mono(3, 2)), add(mono(1, -1), mono(2, 2))
physical = [mul(mono(4), a4), mul(mono(5), a5)]
rhs = add(mul(u2, physical[0]), physical[1])
assert rhs == scale(d, 12) and mul(scale(d, 4), mono(0, 3)) == rhs
assert all(any(c % 2 for c in v) for v in physical)
assert all(c % 4 == 0 for c in rhs)
assert any(c % 8 for c in rhs)
assert all((4*mul(d, mono(5+i))[0]) % 8 == 0 for i in range(7))

print(f"{sum(counts.values())} actual mask energies; typed returns and chart multiplicities agree.")
print("Sharp integral clearers:", multipliers, "; balanced dyadic first failure at depth 3.")
