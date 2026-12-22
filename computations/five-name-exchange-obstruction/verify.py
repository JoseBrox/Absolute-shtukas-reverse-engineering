#!/usr/bin/env python3
"""AP26J/AP26m.3b: exhaust the exact five-change obstruction."""
from collections import Counter, defaultdict
from math import gcd
from pathlib import Path
import json
import sys

if len(sys.argv) not in (2, 4) or (len(sys.argv) == 4 and sys.argv[2:] != ['long', 'pair']):
    raise SystemExit('usage: verify.py REPOSITORY_ROOT [long pair]')
ROOT = Path(sys.argv[1])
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




def key(a,b):return tuple(sorted(a)),tuple(sorted(b))
I={i:1<<j for j,i in enumerate(sorted(BASE))}
def pmask(a):return sum(I.get(i,0) for i in a)
MASK0=pmask(T)
assert all(gcd(*(OFFERS[i,s][2] for s in SHEETS))==1 for i in T)
possible={m for m in range(128) if row_check({i for i in I if m&I[i]})=='survivor'}
assert MASK0 not in possible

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


proofs=[]
primitive_failures={}

def sift(a,b,phase):
    z=key(a,b)
    if z in seen:
        return
    seen.add(z)
    stat[phase+' row candidates']+=1
    assert Counter(row2[i] for i in a)==Counter(row2[i] for i in b)
    assert Counter(col7[i] for i in a)==Counter(col7[i] for i in b)
    if sum(grade[i] for i in a)!=sum(grade[i] for i in b):
        stat['charge fails']+=1
        return
    B=(T-set(a))|set(b)
    assert row_check(B)=='survivor'
    for i in sorted(b):
        multipliers=tuple(OFFERS[i,s][2] for s in SHEETS)
        if gcd(*multipliers)>1:
            stat['incoming nonprimitive']+=1
            primitive_failures[z]=(i,multipliers)
            return
    for p in (7,2,2221,4409,4441,4801):
        rr=tuple(rank([OFFERS[i,s][1] for i in B],p) for s in SHEETS)
        if rr!=(64,64):
            stat[f'raw fails at {p}']+=1
            s=next(s for s,r in zip(SHEETS,rr) if r<64)
            form=first_form([OFFERS[i,s][1] for i in sorted(B)],p)
            assert form is not None
            proofs.append({'out':z[0],'in':z[1],'p':p,'sheet':s,'ranks':rr,'form':form})
            return
    print('credible survivor',z,'type',phase,'row',[(i,BASE[i]) for i in sorted(B & BASE.keys())],flush=True)
    return True

stat=Counter();seen=set()
PHASES=('long','pair')
if 'long' in PHASES:
    for a,b in cycles(5):
        stat['long enumerated']+=1
        if (MASK0^pmask(a)^pmask(b)) in possible and sift(a,b,'long'):
            print('partial census',json.dumps(stat,sort_keys=True),flush=True)
            raise AssertionError('unexpected uncut survivor; obstruction not verified')
    print('long complete',json.dumps(stat,sort_keys=True),flush=True)
if 'pair' in PHASES:
    four=defaultdict(list);six=defaultdict(list)
    for d,groups in ((2,four),(3,six)):
        for a,b in cycles(d):
            groups[pmask(a)^pmask(b)].append((a,b,set(a),set(b)))
    for m, A in four.items():
        for n, B in six.items():
            if (MASK0^m^n) not in possible: continue
            for a,b,aa,bb in A:
                for x,y,xx,yy in B:
                    stat['pair projected mask enumerated']+=1
                    if aa & xx or bb & yy:
                        continue
                    if sift(a+x,b+y,'pair'):
                        print('partial census',json.dumps(stat,sort_keys=True),flush=True)
                        raise AssertionError('unexpected uncut survivor; obstruction not verified')
    print('pair complete',json.dumps(stat,sort_keys=True),flush=True)

if {'long','pair'}<=set(PHASES):
    assert len(seen)==3549 and len(primitive_failures)==3545 and len(proofs)==4
    print('primitive obstruction gcds',dict(sorted(Counter(gcd(*a) for i,a in primitive_failures.values()).items())))
    for pr in proofs:print('raw annihilator',json.dumps(pr,sort_keys=True))

# Second pass: use the least residue row, rather than the least old address,
# to anchor each directed cycle. Let all potential shapes share vertices.
by_old_row={r:tuple(i for i in v if i in T) for r,v in R.items()}
by_new_col={c:tuple(i for i in v if i not in T) for c,v in C.items()}
address={(row2[i],col7[i]):i for i in name}
def row_anchor_cycles(d):
    found=set()
    for start in sorted(R):
        def visit(r, old, new, used_rows, used_cols):
            for i in by_old_row[r]:
                c=col7[i]
                if c in used_cols:
                    continue
                if len(old)==d-1:
                    x=address.get((start,c))
                    if x is not None and x not in T:
                        found.add(key(old+[i],new+[x]))
                else:
                    for x in by_new_col[c]:
                        t=row2[x]
                        if t>start and t not in used_rows:
                            visit(t,old+[i],new+[x],used_rows|{t},used_cols|{c})
        visit(start,[],[],{start},set())
    return found

def row_anchor_screen():
    alt5=row_anchor_cycles(5)
    assert len(alt5)==76104
    passing={z for z in alt5 if row_check((T-set(z[0]))|set(z[1]))=='survivor'}
    assert len(passing)==361
    alt2,alt3=row_anchor_cycles(2),row_anchor_cycles(3)
    assert len(alt2)==708 and len(alt3)==4336
    small={p:[] for p in range(128)}
    for a,b in alt2:
        small[pmask(a)^pmask(b)].append((a,b))
    for x,y in alt3:
        m=MASK0^pmask(x)^pmask(y)
        for p in possible:
            for a,b in small[m^p]:
                if len(set(a+x))==5 and len(set(b+y))==5:
                    z=key(a+x,b+y)
                    assert row_check((T-set(z[0]))|set(z[1]))=='survivor'
                    passing.add(z)
    return passing

def normalized_matching_bad(B,p):
    f=row2 if p==2 else col7
    entries=defaultdict(list)
    for i in sorted(B):
        entries[f[i]].append(i)
    assert all(len(v)==2 for v in entries.values()) and len(entries)==64
    for key, names in sorted(entries.items()):
        a,b=names
        M=[[OFFERS[i,s][2]%p!=0 for s in SHEETS] for i in (a,b)]
        if not (M[0][0] and M[1][1] or M[0][1] and M[1][0]):
            return ''.join(str(int(v)) for v in key), names, M
    return None

if {'long','pair'}<=set(PHASES):
    assert row_anchor_screen()==seen
    print('independent row-anchored enumeration agrees on all',len(seen),'row-screen survivors')
    for pr in proofs:
        B=(T-set(pr['out']))|set(pr['in'])
        mb=normalized_matching_bad(B,7)
        assert mb is not None
        print('additional mod-7 matching certificate',pr['out'],pr['in'],mb)
