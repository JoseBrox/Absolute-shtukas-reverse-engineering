#!/usr/bin/env python3
"""Exact controls for the augmented cubic norm on CP-368's marked sign charts."""

from itertools import product
from math import gcd

from check_physical_sign_swap_and_coefficient_norm import (
    physical_checks, norm_controls, count_controls,
)


def sub(r, a, b):
    return r.add(a, r.scale(-1, b))


def deck(r, u):
    return r.evaluate(u, r.changes(xi=r.mul(r.zeta, r.xi)))


def inv(r, u):
    # Closed residue order divides 63. Nilpotent units have 2-power order.
    exponent = 63
    for _ in range(12):
        if r.power(u, exponent) == r.one:
            return r.power(u, exponent - 1)
        exponent *= 2
    raise AssertionError("not a unit or insufficient exponent range")


def cocycle(r, u):
    return r.mul(deck(r, u), inv(r, u))


def trace(r, u):
    return r.add(r.add(u, deck(r, u)), deck(r, deck(r, u)))


def closed(common, u):
    return common.evaluate(
        u, common.changes(i=common.one, t=common.one, Y={}, Z={}, N={})
    )


def label(common, u):
    return common.power(closed(common, u), 7)


def field_elements(common):
    basis = [
        common.mul(common.power(common.zeta, j), common.power(common.xi, e))
        for j, e in product(range(2), range(3))
    ]
    out = []
    for bits in product(range(2), repeat=6):
        a = {}
        for bit, b in zip(bits, basis):
            a = common.add(a, common.scale(bit, b))
        out.append(a)
    return out


def key(a):
    return tuple(sorted(a.items()))


def test_residue(common):
    field = field_elements(common)
    units = [a for a in field if a]
    buckets = {}
    for a in units:
        c = cocycle(common, a)
        ell = label(common, a)
        assert c == common.power(a, 3)
        assert common.power(ell, 9) == common.one
        assert common.power(ell, 3) == common.power(c, 7)
        p = key(common.norm(a)), key(c)
        buckets.setdefault(p, []).append((key(a), key(ell)))
    assert len(buckets) == 21
    assert all(len(v) == 3 and len({l for _, l in v}) == 3 for v in buckets.values())
    assert len({key(label(common, a)) for a in units}) == 9
    for n in range(63):
        if common.power(common.zeta, n) != common.one:
            assert (63 // gcd(63, n)) % 9 == 0
    # Teich-normalized trace architecture cannot reuse just the ninth label.
    seven = next(a for a in units if a != common.one and common.power(a, 7) == common.one)
    assert common.norm(seven) == label(common, seven) == common.one
    assert cocycle(common, seven) != common.one
    return units


def test_concrete(plus, minus, common):
    for r in (plus, minus, common):
        Y2 = r.power(r.Y, 2)
        assert Y2 and not r.power(Y2, 2)
        # Exact closed labels and two raw weighted constant moments miss this.
        a, b = r.add(r.xi, Y2), r.xi
        assert r.norm(a) == r.norm(b) and closed(common, a) == closed(common, b)
        for j in (1, 2):
            weight = inv(r, r.power(r.xi, j))
            assert trace(r, r.mul(weight, a)) == trace(r, r.mul(weight, b))
        assert cocycle(r, a) != cocycle(r, b)
        # Norm, deck, and residual label are independently necessary.
        for m in (Y2, r.N):
            need_norm = r.add(r.one, m)
            need_deck = r.add(r.one, r.mul(r.xi, m))
            assert label(common, need_norm) == label(common, need_deck) == common.one
            assert cocycle(r, need_norm) == r.one and r.norm(need_norm) != r.one
            assert cocycle(r, need_deck) != r.one and r.norm(need_deck) == r.one
            # This label is residual: a raw seventh power is not an order-nine lift.
            assert r.power(r.power(need_norm, 7), 9) != r.one
        assert r.norm(r.zeta) == cocycle(r, r.zeta) == r.one
        assert label(common, r.zeta) == common.zeta != common.one
        A4 = r.changes(xi=r.power(r.xi, 4), N={})
        G1 = r.changes(N={})
        assert r.evaluate(r.N, A4) != r.N and r.evaluate(r.N, G1) != r.N
        assert deck(r, r.N) == r.N
        for direction in (r.mul(r.xi, r.N), r.mul(r.xi, Y2)):
            u = r.add(r.one, direction)
            for arrow in (A4, G1):
                v = r.evaluate(u, arrow)
                assert r.evaluate(cocycle(r, u), arrow) == cocycle(r, v)
                assert r.evaluate(r.norm(u), arrow) == r.norm(v)
                assert label(common, v) == label(common, u)

    j = plus.changes(t=plus.mul(plus.i, plus.t))
    for fn in (
        lambda r: r.mul(r.t, r.mul(r.xi, r.N)),
        lambda r: r.mul(r.t, r.mul(r.xi, r.power(r.Y, 2))),
    ):
        up, um = plus.add(plus.one, fn(plus)), minus.add(minus.one, fn(minus))
        assert common.evaluate(up) == common.evaluate(um)
        jp = plus.evaluate(um, j)
        assert plus.evaluate(cocycle(minus, um), j) == cocycle(plus, jp)
        assert plus.evaluate(minus.norm(um), j) == plus.norm(jp)
        assert label(common, um) == label(common, jp)
        # Same-hand transportation with both sides, using the actual other sign map.
        jm = minus.changes(t=minus.mul(minus.i, minus.t))
        assert common.evaluate(jp) == common.evaluate(minus.evaluate(up, jm))
        # One-sided physical mismatch tests actual powers in height two and height one.
        for n in (1, 2, 3, 4, 5):
            for r in (plus, common):
                x, y = r.power(r.evaluate(up), n), r.power(r.evaluate(jp), n)
                assert r.norm(x) == r.norm(y) == r.one
                assert label(common, x) == label(common, y) == common.one
                assert (x == y) == (n % r.m == 0)
                assert (cocycle(r, x) == cocycle(r, y)) == (x == y)
        A4 = common.changes(xi=common.power(common.xi, 4), N={})
        G1 = common.changes(N={})
        for arrow in (A4, G1):
            x, y = common.evaluate(up, arrow), common.evaluate(jp, arrow)
            has_tangent = any(e[-1] for e in fn(common))
            assert (x == y) == has_tangent
            assert (cocycle(common, x) == cocycle(common, y)) == has_tangent
    # Bare t shift is still a norm test, not a pure deck or closed-label test.
    after = plus.evaluate(minus.t, j)
    for r in (plus, common):
        x, y = r.evaluate(plus.t), r.evaluate(after)
        assert r.norm(x) != r.norm(y)
        assert cocycle(r, x) == cocycle(r, y) == r.one
        assert label(common, x) == label(common, y) == common.one


def kmul(a, b):
    a0, a1 = a & 1, a >> 1
    b0, b1 = b & 1, b >> 1
    return (a0*b0 ^ a1*b1) | ((a0*b1 ^ a1*b0 ^ a1*b1) << 1)


def test_all_two_moments(common, units):
    eps = common.one
    for x in (
        sub(common, common.i, common.one), sub(common, common.t, common.one),
        common.power(common.Y, 2), common.power(common.Z, 2),
    ):
        eps = common.mul(eps, x)
    assert eps and not common.power(eps, 2)
    for x in (sub(common,common.i,common.one), sub(common,common.t,common.one), common.Y, common.Z):
        assert not common.mul(eps, x)
    zinv = inv(common, common.xi)
    # Verify an adversarial transverse unit for every possible nonzero direction
    # in the joint residue kernel of the two proposed linear moments.
    for d in units:
        a = common.mul(d, zinv)
        change = common.mul(eps, d)
        assert change
        assert common.norm(common.add(a, change)) == common.norm(a)
        assert closed(common, common.add(a, change)) == closed(common, a)
    rows = tuple(product(range(4), repeat=3))
    vectors = rows[1:]
    masks = []
    for a, b, c in rows:
        mask = sum(
            1 << j for j, (u, v, w) in enumerate(vectors)
            if (kmul(a,u) ^ kmul(b,v) ^ kmul(c,w)) == 0
        )
        masks.append(mask)
    assert all(X & Y for X, Y in product(masks, repeat=2))
    print("All 4,096 residue pairs of fixed scalar-linear constant moments have a lost direction.")


if __name__ == "__main__":
    plus, minus, common = physical_checks()
    norm_controls(plus, minus, common)
    count_controls(common)
    units = test_residue(common)
    test_concrete(plus, minus, common)
    test_all_two_moments(common, units)
    print("Actual heights 1/2, same-hand/involution, pure deck, width deletion, and label controls passed.")

