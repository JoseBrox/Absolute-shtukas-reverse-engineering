#!/usr/bin/env python3
"""Independent exact reconstruction of the uncut obstructions for 2–3 exchanges."""
from functools import lru_cache
import json
from math import lcm
from pathlib import Path
import sys

from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form

W = ('LL','HL','LK','HK','MH','KH','MM','KM')
Q = 14
SHEETS = (1, 3)


def load_original_mask(repo):
    source = Path(repo) / 'computations/three-original-pattern-blocks/verify.js'
    text = source.read_text(encoding='utf-8')
    data = json.JSONDecoder().raw_decode(text.split('const P = ', 1)[1])[0]
    rec, = [r for r in data if tuple(r['B']) == SHEETS]
    assert len(rec['pay']) == 512 and set(rec['pay']) == {'.', '1', '3'}
    names = {i for i, x in enumerate(rec['pay']) if x != '.'}
    assert len(names) == 128
    return names


def build_local_chart():
    u = Matrix([14, 4, 49, 14])
    e = Matrix.eye(4)
    # AP26B named generators, before choosing triangular coordinates.
    raw_generators = (
        Matrix.hstack(u, *[Q*e[:, i] for i in range(3)], Q**2*e[:, 3]),
        Matrix.hstack(u, Q**2*e[:, 0], *[Q*e[:, i] for i in range(1, 4)]),
    )
    triangular = (
        Matrix.hstack(*[Q*e[:, i] for i in range(3)], Matrix([0,4,7,14])),
        Matrix.hstack(Q**2*e[:, 0], Matrix([56,2,0,0]), Matrix([98,0,7,0]), Q*e[:, 3]),
    )
    for g, a in zip(raw_generators, triangular):
        assert hermite_normal_form(g) == hermite_normal_form(a)
    inverses = tuple(a.inv() for a in triangular)

    def letter(z, band):
        return {'L':(1,0), 'M':(0,1), 'H':(7,2), 'K':(2,-31087 if band else 7)}[z]

    local = {}
    for w in W:
        for band in (0, 1):
            a, b = w[::-1] if band else w
            physical = tensor(letter(a, 0), letter(b, 1))
            local[w, band] = tuple(inverses[band] * Matrix(physical))
    return local


def tensor(a, b):
    return tuple(x*y for x in a for y in b)


LOCAL = build_local_chart()


@lru_cache(None)
def raw_offer(name, sheet):
    word = tuple(W[(name // (8**j)) % 8] for j in range(3))
    k = sum(x in 'LM' for w in word for x in w)
    raw = (Q**k,)
    for j, w in enumerate(word):
        raw = tensor(raw, LOCAL[w, (sheet // (2**j)) % 2])
    multiplier = lcm(*(int(x.q) for x in raw))
    return tuple(int(multiplier*x) for x in raw)


def exchange(base, out, incoming):
    assert len(set(out)) == len(set(incoming)) == len(out) == len(incoming)
    assert set(out) <= base and not (set(incoming) & base)
    result = sorted((base - set(out)) | set(incoming))
    assert len(result) == 128
    return result


def check_form(names, prime, sheet, form):
    assert any(v % prime for v in form.values())
    for w in names:
        a = raw_offer(w, sheet)
        assert sum(v*a[j] for j, v in form.items()) % prime == 0


def rank_and_forms(rows, p):
    a = [[x % p for x in row] for row in rows]
    n = len(a[0]); pivots = []; r = 0
    for j in range(n):
        i = next((i for i in range(r, len(a)) if a[i][j]), None)
        if i is None:
            continue
        a[r], a[i] = a[i], a[r]
        v = pow(a[r][j], -1, p)
        a[r] = [v*x % p for x in a[r]]
        for i, row in enumerate(a):
            if i != r and row[j]:
                v = row[j]
                a[i] = [(x-v*y) % p for x, y in zip(row, a[r])]
        pivots.append(j); r += 1
    forms = []
    for free in range(n):
        if free in pivots:
            continue
        ell = {free: 1}
        ell.update({j:(-a[i][free]) % p for i, j in enumerate(pivots) if a[i][free]})
        forms.append(dict(sorted(ell.items())))
    return r, forms


def main(repo):
    base = load_original_mask(repo)
    form_a = {30:6, 31:3, 61:4, 62:2, 63:1}
    form_b = {54:6, 55:3, 61:4, 62:2, 63:1}
    for out, new, sheet, form in (
        ((316,436,447), (308,445,446), 1, form_a),
        ((375,420,439), (310,421,503), 3, form_b),
        ((383,420,439), (310,421,511), 3, form_b),
        ((420,430,447), (422,429,446), 3, form_b),
    ):
        names = exchange(base, out, new)
        check_form(names, 7, sheet, form)
        ranks = tuple(rank_and_forms([raw_offer(w, s) for w in names], 7)[0] for s in SHEETS)
        assert ranks[SHEETS.index(sheet)] == 63 and sum(ranks) == 127
        print(f'{out} -> {new}: p=7 raw ranks {ranks}; sheet {sheet} form {form}')


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('usage: independent-two-three-check.py REPOSITORY_ROOT')
    main(sys.argv[1])
