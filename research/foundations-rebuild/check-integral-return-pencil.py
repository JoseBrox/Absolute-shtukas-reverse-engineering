"""Exact replay for AP-007.12b. Usage and source pin are in the companion note."""

import argparse
import hashlib
import itertools
import json
from pathlib import Path
import subprocess

from sympy import (
    Integer, Matrix, Rational, ZZ, diag, eye, gcdex, ones, zeros,
)
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp

SOURCE = "sixteen-letter-max11-k-prime-seven-four-copy-repair.js"
PIN = "984bad3db25c0fa9158bcd861f72a9f73ff74a09"
J = Matrix([[0, 1], [-1, 0]])


def replay(directory):
    data = (directory / SOURCE).read_bytes()
    blob = b"blob %d\0" % len(data) + data
    assert hashlib.sha1(blob).hexdigest() == PIN
    script = data.decode("utf-8")
    # Change only the final report. All the source checks run, including
    # the native checks of the other seven blobs before any evaluation.
    report = """return JSON.parse(JSON.stringify({
        D:stable.map(s=>s.D),old:stableForm,fix:Hfix,
        raw:rawA,obs:obs,z2:z2
    },(k,v)=>typeof v==="bigint"?String(v):v));"""
    for before, after in [
        ("return receipts;", report),
        ("JSON.stringify(got,null,2)", "JSON.stringify(got.markedProfiles)"),
    ]:
        assert script.count(before) == 1
        script = script.replace(before, after)
    result = subprocess.run(
        ["node", "-", str(directory.resolve())], input=script, text=True,
        stdout=subprocess.PIPE, check=True,
    )
    return json.loads(result.stdout)


def matrix(rows):
    return Matrix([[int(x) for x in row] for row in rows])


def factors(x):
    return [abs(v) for v in smith_normal_form(x, domain=ZZ).diagonal() if v]


def decomposition(x):
    d, p, q = smith_normal_decomp(DomainMatrix.from_Matrix(x).convert_to(ZZ))
    return d.to_Matrix(), p.to_Matrix(), q.to_Matrix()


def kernel(x):
    d, _, q = decomposition(x)
    return q[:, sum(1 for v in d.diagonal() if v):]


def saturate(x):
    assert factors(x) == [1] * 16 + [2, 14]
    for p in (2, 2, 7):
        # Track the combinations of columns during reduction modulo p.
        pivots = {}
        for i in range(x.cols):
            v = [int(a) % p for a in x[:, i]] + list(map(int, eye(x.cols)[:, i]))
            for j in sorted(pivots):
                if v[j]:
                    v = [(a - v[j] * b) % p for a, b in zip(v, pivots[j])]
            if not any(v[:x.rows]):
                x[:, i] = x * Matrix(v[x.rows:]) / p
                assert all(a.is_Integer for a in x)
                break
            j = next(j for j, a in enumerate(v) if a)
            pivots[j] = [(a * pow(v[j], -1, p)) % p for a in v]
        else:
            raise AssertionError("missing dependence")
    assert factors(x) == [1] * 18
    return hermite_normal_form(x)


def oriented_pair(k, form, scale):
    assert (k.T * form * k) in (scale * J, -scale * J)
    if (k.T * form * k)[0, 1] < 0:
        k = k[:, [1, 0]]
    return k


def split_infinity(k, a):
    """Split six unimodular planes off the alternating restriction."""
    planes = []
    for _ in range(6):
        h = k.T * a * k
        d, left, right = decomposition(h)
        assert abs(d[0, 0]) == 1
        pair = left.T[:, 0].row_join(right[:, 0] * d[0, 0])
        assert pair.T * h * pair == J
        planes.append(k * pair)
        k = hermite_normal_form(k * kernel(pair.T * h))
    return Matrix.hstack(*planes), oriented_pair(k, a, 7)


def lift(first, parity=None):
    """Lift a nonzero first column mod 7 and an optional full basis mod 2."""
    for x, y in itertools.product(range(-14, 15), repeat=2):
        if (Matrix([x, y]) - first) % 7 != zeros(2, 1):
            continue
        g, h, d = gcdex(x, y)
        if d != 1:
            continue
        for n in (0, 1):
            m = Matrix([[x, -h + n*x], [y, g + n*y]])
            if parity is None or m % 2 == parity:
                assert m.det() == 1
                return m
    raise AssertionError("no lift found")


def model(s, t):
    r = t - s
    m = Matrix([[8*t - 7*s, 14*r, 0], [2*r, 4*r, s], [14*r, 28*r, 0]])
    return diag(*([s * J] * 6), zeros(3).row_join(m).col_join((-m.T).row_join(zeros(3))))


def change_of_basis(a, b):
    c = b - a
    k0 = oriented_pair(kernel(a), c, 4)
    k1 = oriented_pair(kernel(b), -a, 28)
    ki = kernel(c)
    assert factors(c) == [2] * 4
    assert factors(ki.T * a * ki) == [1] * 12 + [7] * 2
    assert factors(Matrix.hstack(k0, k1, ki)) == [1] * 16 + [2, 14]
    units, tail = split_infinity(ki, a)
    parity = next(
        m for m in (Matrix(2, 2, x) for x in itertools.product(range(2), repeat=4))
        if m.det() % 2 and (k0 + k1*m) % 2 == zeros(18, 2)
    )
    v = next(
        v for v in map(Matrix, itertools.product(range(7), repeat=4))
        if any(v[:2]) and any(v[2:]) and k1.row_join(tail)*v % 7 == zeros(18, 1)
    )
    k1 = k1 * lift(v[:2, :], parity)
    tail = tail * lift(v[2:, :])
    glued = Matrix.hstack(
        units, (k0[:, 0] + k1[:, 0])/2, (k1[:, 0] + tail[:, 0])/7, k1[:, 0],
        (k0[:, 1] + k1[:, 1])/2, k1[:, 1], tail[:, 1],
    )
    assert all(x.is_Integer for x in glued) and abs(glued.det()) == 1
    assert glued.T * a * glued == model(1, 0)
    assert glued.T * b * glued == model(1, 1)
    return glued


def pfaffian(m):
    assert m.rows % 2 == 0 and m == -m.T
    z = Integer(1)
    m = m.copy()
    for i in range(0, m.rows, 2):
        j = next((k for k in range(i+1, m.rows) if m[i, k]), None)
        if j is None:
            return Integer(0)
        if j != i+1:
            m.row_swap(i+1, j)
            m.col_swap(i+1, j)
            z = -z
        z *= m[i, i+1]
        if i+2 < m.rows:
            x, y = m[i, i+2:], m[i+1, i+2:]
            m[i+2:, i+2:] += (y.T*x - x.T*y) / m[i, i+1]
    return z


def second_section(gram):
    """Gram matrix on the three coefficients of the 16-form, after s^6."""
    sets, rows = [], []
    for subset in itertools.combinations(range(18), 16):
        a, b, c = [pfaffian(model(1, t)[subset, subset]) for t in (0, 1, -1)]
        if a or b or c:
            sets.append(subset)
            rows.append([a, (b-c)/2, (b+c)/2 - a])
    z = Matrix(rows)
    assert hermite_normal_form(z.T) == diag(7, 2, 4)
    h = Matrix([[gram[i, j].det(method="domain-ge") for j in sets] for i in sets])
    return z.T * h * z


def endpoint(m):
    i = list(m.rref()[1])
    assert len(i) == 16
    q = pfaffian(m[i, i])
    assert q*q == m[i, i].det() != 0
    return m[i, :], q


def verify(data):
    d0, d1, d2 = map(matrix, data["D"])
    assert d2 == eye(96)[[83, 67], :]
    k = diag(*([eye(4) + ones(4)] * 24))
    g0, g1, g2 = d0*d0.T, d1*d1.T, d2*k*d2.T
    assert (g0.det(), g1.det(), g2) == (377487360000, 136080, 2*eye(2))
    dual = diag(*([g0.inv()]*3 + [g1.inv()]*6 + [g2.inv()]*5))
    raw, obs, z2 = [matrix(data[key]) for key in ("raw", "obs", "z2")]
    assert factors(raw) == [1]*46 + [2, 2]
    assert raw*d1.T == zeros(113, 16) and factors(d1) == [1]*16
    assert hermite_normal_form(raw.T) == hermite_normal_form(raw.T.row_join(2*obs.T))
    assert obs*z2.T == -eye(2) and (raw*z2.T) % 2 == zeros(113, 2)

    old, new = matrix(data["old"]), matrix(data["fix"])
    assert old.shape == new.shape == (181, 181)
    assert old == -old.T and new == -new.T
    y = saturate(hermite_normal_form(old.row_join(new)))
    i = list(y.T.rref()[1])
    inv = y[i, :].inv()
    a, b = [inv*m[i, i]*inv.T for m in (old, new)]
    assert all(v.is_Integer for m in (a, b) for v in m)
    assert y*a*y.T == old and y*b*y.T == new
    p = change_of_basis(a, b)
    print("Verified raw readers, common support and constant integral normal form.")

    e = y*p.inv().T
    h = e.T*dual*e
    assert h.det() == Rational(4530953128474636923693703898096794471, 1099045937267578125)
    print("Dual support determinant", h.det())
    q = second_section(h)
    x, u = endpoint(old)
    z, v = endpoint(new)
    d = Matrix([[1, 1], [0, 1], [0, 1]])
    x0 = (x*dual*x.T).det() / (u*u)
    x1 = (z*dual*z.T).det() / (v*v)
    dot = (x*dual*z.T).det() / (u*v)
    assert d.T*q*d == Matrix([[x0, dot], [dot, x1]])
    assert x0 == Rational(22012530966304819016876084858598044, 12460838291015625)
    assert x1 == Rational(26373623048262805938817719764871942643467071173, 49457067177041015625)
    assert dot == Rational(104127923320775794471363443048708044, 4153612763671875)
    print("Gram of the three coefficients in order s^2, st, t^2")
    for row in q.tolist():
        print(*row)
    print("Endpoint squares and inner product", x0, x1, dot)
    print("All checks passed.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="directory with the eight pinned source files")
    verify(replay(parser.parse_args().directory))
