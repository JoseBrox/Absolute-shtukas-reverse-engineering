#!/usr/bin/env python3
"""Independent literal multiplier and raw certificate check for five changes."""
from collections import defaultdict
from functools import lru_cache
import json
from math import gcd, lcm, prod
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

# Local raw valuation pairs at p=2,7 from the literal AP26B bands.
GRADES = (
    {'LL':(1,1),'LK':(0,0),'MM':(0,0),'MH':(1,-1),'HL':(0,0),'HK':(-1,-1),'KM':(-1,1),'KH':(0,0)},
    {'LL':(0,0),'LK':(1,-1),'MM':(1,1),'MH':(0,0),'HL':(-1,1),'HK':(0,0),'KM':(0,0),'KH':(-1,-1)},
)


def literal_and_grade_multipliers(name, sheet):
    word = tuple(W[(name // (8**j)) % 8] for j in range(3))
    bands = tuple((sheet // (2**j)) % 2 for j in range(3))
    k = sum(x in 'LM' for w in word for x in w)
    raw = (Q**k,)
    for w, b in zip(word, bands):
        raw = tensor(raw, LOCAL[w, b])
    m_exact = lcm(*(int(x.q) for x in raw))
    delta = tuple(sum(GRADES[b][w][i] for w, b in zip(word, bands)) for i in range(2))
    m_grade = prod(p**max(0, -d) for p, d in zip((2,7), delta))
    return m_exact, m_grade


def matching_failure_at_seven(names, multipliers):
    groups = defaultdict(list)
    for address in names:
        word = ''.join(W[(address // (8**j)) % 8] for j in range(3))
        groups[tuple(a in 'MH' for a in word)].append(address)
    assert len(groups) == 64 and all(len(g) == 2 for g in groups.values())
    for bits, g in sorted(groups.items()):
        M = [[m % 7 != 0 for m in multipliers[w]] for w in g]
        if not (M[0][0] and M[1][1] or M[0][1] and M[1][0]):
            return ''.join(str(int(b)) for b in bits), g, M
    raise AssertionError('no normalized mod-7 matching obstruction')


def main(repo, primary_output):
    base = load_original_mask(repo)
    multipliers = {}
    for name in range(512):
        row = []
        for sheet in SHEETS:
            a, b = literal_and_grade_multipliers(name, sheet)
            assert a == b
            row.append(a)
        multipliers[name] = tuple(row)
    assert all(gcd(*multipliers[i]) == 1 for i in base)
    assert multipliers[421] == (49,14)
    print('Independent least multipliers: 1024 literal exact rational checks agree with the AP26B grade table.')
    print('Address 421:', multipliers[421], 'common divisor', gcd(*multipliers[421]))
    lines = Path(primary_output).read_text(encoding='utf-8').splitlines()
    forms = [json.loads(line.split('raw annihilator ', 1)[1]) for line in lines if line.startswith('raw annihilator ')]
    assert len(forms) == 4 and len({(tuple(f['out']), tuple(f['in'])) for f in forms}) == 4
    for f in forms:
        B = exchange(base, f['out'], f['in'])
        p, s = f['p'], f['sheet']
        assert p == 7 and all(gcd(*multipliers[i]) == 1 for i in B)
        check_form(B, p, s, dict(f['form']))
        rr = [rank_and_forms([raw_offer(i, ss) for i in B], p)[0] for ss in SHEETS]
        assert rr == f['ranks'] and rr[SHEETS.index(s)] == 63
        print(tuple(f['out']), '->', tuple(f['in']), 'p', p, 'sheet', s, 'ranks', rr, 'form', dict(f['form']))
        print(' normalized mod-7 matching obstruction', matching_failure_at_seven(B, multipliers))


if __name__ == '__main__':
    if len(sys.argv) != 3:
        raise SystemExit('usage: independent-check.py REPOSITORY_ROOT PRIMARY_OUTPUT')
    main(*sys.argv[1:])
