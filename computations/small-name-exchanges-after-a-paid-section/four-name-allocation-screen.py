#!/usr/bin/env python3
"""AP26J/AP26m.3b: exhaust the exact four-name exchange screen."""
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
    """Return the actual source output and integer relative raw generator."""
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



def key(old, new):
    return (tuple(sorted(old)), tuple(sorted(new)))

long = {key(a,b) for a,b in cycles(4)}
short = [(set(a), set(b)) for a,b in cycles(2)]
assert len({key(a,b) for a,b in short}) == len(short)
pair = set()
pair_shared_vertices = set()
for j, (a,b) in enumerate(short):
    for x,y in short[j+1:]:
        if a & x or b & y:
            continue
        z = key(a | x, b | y)
        pair.add(z)
        if {row2[i] for i in a} & {row2[i] for i in x} or {col7[i] for i in a} & {col7[i] for i in x}:
            pair_shared_vertices.add(z)

print('simple8', len(long), 'pair4', len(pair), 'pair4 (some decomposition shares vertices)', len(pair_shared_vertices), 'overlap', len(long & pair), 'union', len(long | pair), flush=True)
assert (len(long), len(pair), len(pair_shared_vertices), len(long & pair), len(long | pair)) == (21584,242178,12108,0,263762)
assert all(len(a)==len(b)==4 for a,b in long|pair)
stat = Counter()
row_candidates = []
for a,b in sorted(long|pair):
    stat['allocations'] += 1
    assert Counter(row2[i] for i in a) == Counter(row2[i] for i in b)
    assert Counter(col7[i] for i in a) == Counter(col7[i] for i in b)
    if sum(grade[i] for i in a) != sum(grade[i] for i in b):
        stat['charge fails'] += 1
        continue
    B = (T-set(a))|set(b)
    verdict = row_check(B)
    stat[verdict] += 1
    if verdict == 'survivor':
        row_candidates.append((a,b))
assert dict(stat) == {'allocations':263762, 'target rank <2':64, 'row fails at 2':260629,
                      'row fails at 7':2949, 'row fails at 4441':25, 'survivor':95}
print('row census', json.dumps(stat,sort_keys=True), flush=True)

stat_raw=Counter()
survivors=[]
for a,b in row_candidates:
    B = (T-set(a))|set(b)
    for p in (7,2):
        ranks = [rank([OFFERS[i,s][1] for i in B],p) for s in SHEETS]
        if ranks != [64,64]:
            stat_raw[f'uncut independently legal offers fail at {p}'] += 1
            break
    else:
        survivors.append((a,b))
        stat_raw['survivors'] += 1
assert dict(stat_raw) == {'uncut independently legal offers fail at 7':94,
                          'uncut independently legal offers fail at 2':1}
print('raw census', json.dumps(stat_raw,sort_keys=True), flush=True)
for a,b in survivors:
    B = (T-set(a))|set(b)
    categories = ('simple8' if (a,b) in long else '', 'pair4' if (a,b) in pair else '')
    vals = [(i,BASE[i]) for i in sorted(B & BASE.keys())]
    print('survivor',a,b,categories,vals,flush=True)

# Second pass: enumerate rectangles directly and 8-cycles with a distinct
# anchor (least residue row, not least removed address).
Rold={r:tuple(i for i in v if i in T) for r,v in R.items()}
Cnew={c:tuple(i for i in v if i not in T) for c,v in C.items()}
idx={(row2[i],col7[i]):i for i in name}
from itertools import combinations, product
rect=set()
for r0,r1 in combinations(sorted(R),2):
    for i,j in product(Rold[r0],Rold[r1]):
        c0,c1=col7[i],col7[j]
        if c0==c1:
            continue
        x,y=idx.get((r0,c1)),idx.get((r1,c0))
        if x is not None and y is not None and x not in T and y not in T:
            rect.add(key((i,j),(x,y)))
assert rect=={key(a,b) for a,b in short}

def check_long():
    found=set()
    for start in sorted(R):
        def visit(r, old, new, used_rows, used_cols):
            for i in Rold[r]:
                c=col7[i]
                if c in used_cols:
                    continue
                if len(old)==3:
                    x=idx.get((start,c))
                    if x is not None and x not in T:
                        found.add(key(old+[i],new+[x]))
                else:
                    for x in Cnew[c]:
                        u=row2[x]
                        if u>start and u not in used_rows:
                            visit(u,old+[i],new+[x],used_rows|{u},used_cols|{c})
        visit(start,[],[],{start},set())
    return found
assert check_long()==long
pair_manual=Counter()
rect=sorted(rect)
for (a,b),(x,y) in combinations(rect,2):
    if len(set(a+x))==4 and len(set(b+y))==4:
        pair_manual[key(a+x,b+y)]+=1
assert pair_manual.keys()==pair
print('independent enumeration agrees; pair decomposition multiplicities',json.dumps(Counter(pair_manual.values()),sort_keys=True),flush=True)


def first_form(vectors,p):
    pivots={}
    for v in vectors:
        x=[v_j % p for v_j in v]
        while any(x):
            j=next(j for j,t in enumerate(x) if t)
            if j not in pivots:
                inv=pow(x[j],-1,p)
                pivots[j]=[t*inv % p for t in x]
                break
            x=[(t-r*x[j])%p for t,r in zip(x,pivots[j])]
    if len(pivots)==64:
        return None
    t=next(j for j in range(64) if j not in pivots)
    form=[0]*64
    form[t]=1
    for j in sorted(pivots,reverse=True):
        form[j]=-sum(a*b for a,b in zip(form[j+1:],pivots[j][j+1:]))%p
    assert any(form) and all(sum(a*b for a,b in zip(form,v))%p==0 for v in vectors)
    return tuple((j,t) for j,t in enumerate(form) if t)

forms=Counter()
proofs=[]
for a,b in row_candidates:
    B=(T-set(a))|set(b)
    tested=False
    for p in (7,2):
        for s in SHEETS:
            vectors=[OFFERS[i,s][1] for i in sorted(B)]
            form=first_form(vectors,p)
            if form is not None:
                proofs.append({'out':a,'in':b,'p':p,'sheet':s,'form':form})
                forms[p,s,form]+=1
                tested=True
                break
        if tested:
            break
    assert tested, (a,b)
assert len(proofs)==95
assert len([v for v in proofs if v['p']==7])==94
exception,=[v for v in proofs if v['p']==2]
print('exceptional mod-2 certificate', json.dumps(exception,sort_keys=True),flush=True)
print('distinct sparse forms',len(forms),flush=True)
if len(sys.argv)>2:
    Path(sys.argv[2]).write_text(json.dumps(proofs,indent=2)+'\n')
