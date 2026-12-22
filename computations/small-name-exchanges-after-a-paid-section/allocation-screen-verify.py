#!/usr/bin/env python3
"""AP26J/AP26m.3b: exhaust exact two/three-exchange necessary screens."""
from collections import Counter, defaultdict
from math import gcd
from pathlib import Path
import json
import sys

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else '.')
Q = 14
W = 'LL HL LK HK MH KH MM KM'.split()
SHEETS = (1, 3)
SOURCE = ROOT / 'computations/three-original-pattern-blocks/verify.js'
text = SOURCE.read_text()
records = json.loads(text.split('const P = ', 1)[1].split(';\n\nfunction', 1)[0])
record, = [r for r in records if r['B'] == list(SHEETS)]
mask = record['pay']
assert len(mask) == 512 and set(mask) == {'.', '1', '3'}
name = {i: ''.join(W[(i >> j) & 7] for j in (0, 3, 6)) for i in range(512)}
T = {i for i in name if mask[i] != '.'}
assert len(T) == 128
row2 = {i: tuple(x in 'MK' for x in word) for i, word in name.items()}
col7 = {i: tuple(x in 'MH' for x in word) for i, word in name.items()}
grade = {i: sum(x in 'ML' for x in word) for i, word in name.items()}
assert len({(row2[i], col7[i]) for i in name}) == 512
assert sum(grade[i] for i in T) == 384
R, C = defaultdict(list), defaultdict(list)
for i in name:
    R[row2[i]].append(i)
    C[col7[i]].append(i)
assert set(Counter(row2[i] for i in T).values()) == {2}
assert set(Counter(col7[i] for i in T).values()) == {2}
assert len({row2[i] for i in T}) == len({col7[i] for i in T}) == 64


def cycles(d):
    """One directed simple 2d-cycle; old R->C, new C->R."""
    def walk(old, new, used_rows, used_cols):
        for x in C[col7[old[-1]]]:
            if x in T:
                continue
            r = row2[x]
            if len(old) == d:
                if r == row2[old[0]]:
                    yield tuple(old), tuple(new + [x])
                continue
            if r in used_rows:
                continue
            for y in R[r]:
                c = col7[y]
                if y in T and y > old[0] and c not in used_cols:
                    yield from walk(old + [y], new + [x], used_rows | {r}, used_cols | {c})
    for y in sorted(T):
        yield from walk([y], [], {row2[y]}, {col7[y]})


def tp(a, b):
    return [x*y for x in a for y in b]


def local(w, b):
    def v(x, sheet):
        return {'L': (1, 0), 'M': (0, 1), 'H': (7, 2), 'K': (2, -31087 if sheet else 7)}[x]
    x, y = (w[::-1] if b else w)
    return tp(v(x, 0), v(y, 1))


def actual_offers(i, s):
    """Return the unscaled-coefficient source output and integer relative raw generator."""
    actual = num = [Q**grade[i]]
    for j in range(3):
        b = (s >> j) & 1
        v = local(name[i][2*j:2*j+2], b)
        a, c, d, e = v
        n = (a-28*c-14*d, 98*c, 28*d, 14*e) if b else (14*a, 14*c-4*e, 14*d-7*e, 14*e)
        actual, num = tp(actual, v), tp(num, n)
    g = gcd(Q**6, *num)
    return actual, [x//g for x in num], Q**6//g


OFFERS = {(i, s): actual_offers(i, s) for i in name for s in SHEETS}
BASE = {}
for i in name:
    if grade[i] < 5:
        continue
    row = []
    for s in SHEETS:
        v, _, mult = OFFERS[i, s]
        if v[63]:
            assert mult == 1 and v[63] % Q**5 == 0
        row.append(v[63]//Q**5)
    if any(row):
        BASE[i] = tuple(row)
assert BASE == {310: (2,2), 422: (2,2), 436: (2,2), 438: (14,14), 439: (-31087,-31087), 446: (7,-31087), 502: (7,7)}
assert all(all(p % d for d in range(2, int(p**.5)+1)) for p in (2, 7, 4441))


def row_check(B):
    rows = {i: BASE[i] for i in BASE.keys() & B}
    divs = tuple(gcd(*(v[j] for v in rows.values())) for j in range(2))
    if not all(divs):
        return 'target rank <2'
    for p in (2, 7, 4441):
        a, b = [{i for i, v in rows.items() if v[j]//divs[j] % p} for j in range(2)]
        if not (a and b and len(a | b) >= 2):
            return f'row fails at {p}'
    return 'survivor'


def rank(vectors, p):
    pivots = {}
    for v in vectors:
        x = [a % p for a in v]
        for i, t in enumerate(x):
            if not t:
                continue
            if i in pivots:
                x[i:] = [(a-t*b) % p for a, b in zip(x[i:], pivots[i])]
            else:
                pivots[i] = [(a*pow(t, -1, p)) % p for a in x[i:]]
                break
    return len(pivots)


cert_a = {30: 6, 31: 3, 61: 4, 62: 2, 63: 1}
cert_b = {54: 6, 55: 3, 61: 4, 62: 2, 63: 1}
CERTS = {
    ((316,436,447), (308,445,446)): (1, cert_a),
    ((375,420,439), (310,421,503)): (3, cert_b),
    ((383,420,439), (310,421,511)): (3, cert_b),
    ((420,430,447), (422,429,446)): (3, cert_b),
}
EXPECTED = {
    2: {'cycles': 708, 'grade-preserving': 708, 'row fails at 2': 704, 'row fails at 7': 4},
    3: {'cycles': 4336, 'grade-preserving': 4336, 'row fails at 2': 4289, 'row fails at 7': 42,
        'row fails at 4441': 1, 'survivor': 4},
}
replayed = set()
for d in (2, 3):
    seen, stat = set(), Counter()
    for old, new in cycles(d):
        key = (tuple(sorted(old)), tuple(sorted(new)))
        assert key not in seen and len(set(old)) == len(set(new)) == d
        seen.add(key)
        assert Counter(row2[i] for i in old) == Counter(row2[i] for i in new)
        assert Counter(col7[i] for i in old) == Counter(col7[i] for i in new)
        stat['cycles'] += 1
        if sum(grade[i] for i in old) != sum(grade[i] for i in new):
            continue
        stat['grade-preserving'] += 1
        B = (T - set(old)) | set(new)
        verdict = row_check(B)
        stat[verdict] += 1
        if verdict == 'survivor':
            s, form = CERTS[key]
            assert any(form.values())
            assert all(sum(x*OFFERS[i,s][1][j] for j,x in form.items()) % 7 == 0 for i in B)
            raw_ranks = tuple(rank([OFFERS[i,h][1] for i in sorted(B)], 7) for h in SHEETS)
            assert raw_ranks[SHEETS.index(s)] == 63 and sum(raw_ranks) == 127
            replayed.add(key)
            print('uncut mod-7 obstruction:', key, 'sheet', s, 'ranks', raw_ranks, 'form', form)
    assert dict(stat) == EXPECTED[d], (d, stat)
    print(d, 'name replacements:', json.dumps(stat, sort_keys=True))
assert replayed == set(CERTS)
