#!/usr/bin/env python3
"""AP27DO: finite algebra controls, not true W image computations."""
from itertools import product
from math import gcd


def add(a, b, q):
    return tuple((x + y) % q for x, y in zip(a, b))


def sub(a, b, q):
    return tuple((x - y) % q for x, y in zip(a, b))


def groups(q, columns, inds, n):
    for u in product(*[range(q) if i in inds else (0,) for i in range(n)]):
        yield u, tuple(sum(a * c[j] for a, c in zip(u, columns)) % q
                       for j in range(len(columns[0])))


def kernels(q, case, paid):
    columns, common = case
    n = len(columns)
    mids = {1} if common else set()
    left = {0} | mids
    right = {n - 1} | mids
    cols = [tuple(paid * a for a in c) for c in columns]
    zero = (0,) * len(cols[0])

    def fibers(inds):
        K, I = set(), set()
        for u, f in groups(q, cols, inds, n):
            I.add(f)
            if f == zero:
                K.add(u)
        return K, I

    K, Iall = fibers(set(range(n)))
    Km, Im = fibers(left)
    Kp, Ip = fibers(right)
    _, I = fibers(mids)
    decomposable = {add(km, kp, q) for km in Km for kp in Kp}
    assert decomposable <= K
    common_images = Im & Ip
    assert len(K) * len(I) == len(decomposable) * len(common_images)
    assert len(common_images) * len(Iall) == len(Im) * len(Ip)
    source_split = lambda k: tuple(k[i] if i in left else 0 for i in range(n))
    images = set()
    for k in K:
        km = source_split(k)
        f = tuple(sum(a * c[j] for a, c in zip(km, cols)) % q
                  for j in range(len(cols[0])))
        assert (f in I) == (k in decomposable)
        assert f in common_images
        images.add(f)
    assert {add(f, i, q) for f in images for i in I} == common_images
    return common_images, I


cases = [
    (((1,), (1,)), False),
    (((1, 0), (0, 1)), False),
    (((2, 0), (3, 0)), False),
    (((1, 0), (1, 3)), False),
    (((1, 0), (0, 2), (1, 0)), True),
    (((2, 2), (0, 6), (0, 2)), True),
    (((1, 1), (2, 3), (3, 2)), True),
    (((1, 0, 0), (0, 1, 0), (1, 1, 3)), True),
    (((0, 0), (3, 3), (1, 1)), True),
    (((1, 1), (1, 1), (1, 1)), True),
]
controls = 0
for q in (2, 3, 4, 5, 7, 9, 25, 27):
    for case in cases:
        paid_overlap, paid_base = kernels(q, case, 3)
        layer = q // gcd(3, q)
        low_overlap, low_base = kernels(layer, case, 1)
        inject = lambda v: tuple(3 * x % q for x in v)
        assert paid_overlap == {inject(v) for v in low_overlap}
        assert paid_base == {inject(v) for v in low_base}
        controls += 1
print(f"split kernels, one-band lift adjustment, and paid-depth shift: {controls} controls")

# Exact integral lattice models for (7).
# M_minus=(1,0)Z+(0,0,b)Z and
# M_plus=(1,d)Z+(0,0,b)Z in Z^3, d>0.
# The shared ordinary image is C=(0,0,b)Z. Distinct signed lifts with
# the same mod-q class require x=y mod q and d*y=0 mod q. The
# numerator in the new-congruence quotient has basis (q,0,0),
# (0,lcm(q,d),0),(0,0,lcm(q,b)).
# The denominator has the first and third generators unchanged
# and its second smallest positive coordinate is q*d, from
# the independent congruence-cleared lift in the plus input.
# This gives size gcd(q,d), also counted by raw fibers below.
controls = 0
strict = 0
for q, d, b in product((1, 2, 3, 4, 5, 7, 9, 25, 27),
                        (1, 2, 3, 4, 6, 9, 21), (1, 2, 3, 6)):
    A = {(i, 0, b*k % q) for i in range(q) for k in range(q)}
    B = {(i, d*i % q, b*k % q) for i in range(q) for k in range(q)}
    C = {(0, 0, b*k % q) for k in range(q)}
    z = q*d // gcd(q, d)
    index = (q*d) // z
    assert len(A & B) == index * len(C)
    # Explicit quotient coordinate of a difference of actual lifts.
    observed = set()
    for i, _, _ in A & B:
        assert (d*i) % z == 0
        observed.add((-d*i // z) % index)
    assert len(observed) == index
    controls += 1
    strict += index > 1
print(f"ordinary-to-fresh exact sequence: {controls} integral controls; "
      f"{strict} with fresh-only coincidences")
print("No W common-image computation or sharp four-way claim.")
