#!/usr/bin/env python3
"""FO: native compulsory moves, safe-span cuts and terminal named capacity."""
from collections import Counter, defaultdict
from contextlib import redirect_stdout
import hashlib
import io
import itertools
import json
from math import gcd,isqrt
from pathlib import Path
import sys
import subprocess

root=sys.argv[1]
if sys.argv[2:]==['-']:
    fl,fm=(t.encode()for t in json.load(sys.stdin))
else:
    fl,fm=(Path(x).read_bytes()for x in sys.argv[2:])
assert len(fl)==11567 and hashlib.sha256(fl).hexdigest()==(
    '17b3ff903571c1628cbb37b94a00a7a8f1ce4b5dd58f01ffe3f54b2cdb57db19')
assert len(fm)==15115 and hashlib.sha256(fm).hexdigest()==(
    'ef16d32ed4aff7b7bc73b7025740701ad1e3395364fa4f26c955ef629ab123c4')
arg, env = sys.argv, {}
sys.argv=['accepted-FL.py',root]
with redirect_stdout(io.StringIO()) as boot:
    exec(compile(fl,'accepted-FL.py','exec'),env)
sys.argv=arg
tr=boot.getvalue().encode()
assert len(tr)==2055 and hashlib.sha256(tr).hexdigest()==(
    '8ff16c993cd94160482bb78aac6c28eaaac9fab81e3422fbc8e29d00bbf4c2e4')
stock=env['stock']
assert hashlib.sha256(stock).hexdigest()==(
    '80571d6e80b3860f414114492dea08ca07c07ae821c02c2e1538416a657351e6')
raw=stock.decode().split('const P = ',1)[1]
OLD=json.JSONDecoder().raw_decode(raw)[0]
assert [tuple(o['B']) for o in OLD]==[(1,3),(2,5,6),(0,4,7)]
old, oldrows={}, {}
for o in OLD:
    B=tuple(o['B']); S=o['pay']
    assert len(S)==512 and set(S)<=set('.'+''.join(map(str,B)))
    N=[i for i,t in enumerate(S)if t!='.']
    assert len(N)==64*len(B)
    z=[tuple(map(int,x.split(',')))for x in o['fixed'].split(';')]
    z.insert(o['knob'],tuple(map(int,o['knobVector'])))
    assert len(z)==len(N)
    for i,c in zip(N,z):
        assert i not in old and gcd(*c)==1 and len(c)==len(B)
        old[i]=B;oldrows[i]=dict(zip(B,c))
assert sorted(old)==list(range(512))

cand={}
for r in fm.decode().splitlines():
    a,b=r.split(':');i=int(a);assert i==len(cand)
    z=tuple(map(int,b.split(',')));assert len(z)==8 and gcd(*z)==1
    cand[i]=z
assert len(cand)==512

IE,MARK,offer,pure,rank,grade,names,W=(env[k]for k in
       ('IE','MARK','offer','pure','rankmod','grade','name','W'))
assert sorted(i for I in IE.values()for i in I)==list(range(512))
assert tuple(IE)==((0,1),(2,3,4),(5,6,7))
p=2221
assert all(p%d for d in range(2,1+isqrt(p)))
assert all(cand[i]==tuple(int(s==d)for s in range(8))for i,d in MARK.items())
assert MARK=={436:1,438:0,439:1}
def sha(s):return hashlib.sha256(repr(s).encode()).hexdigest()
print('FO exact old pay-address roster SHA',sha(sorted(old.items())))
print('FO exact new roster SHA',sha(sorted((i,B)for B,I in IE.items()for i in I)))

def align(i,s):
    A=offer(i,s)[0]
    perm=(0,2,1,3)
    ix=[sum((perm[(r>>2*(2-j))&3]if (s>>j)&1 else (r>>2*(2-j))&3)
            <<2*(2-j) for j in range(3)) for r in range(64)]
    return [A[j]for j in ix]

for B,I in IE.items():
    for i in I:
        for s in B:
            u=align(i,s);v=offer(i,0)[0]
            assert all((a-b)%(2*7*p)==0 for a,b in zip(u,v))

def valuation(x,t):
    a,d=abs(x.numerator),x.denominator;k=0
    while a%t==0:a//=t;k+=1
    while d%t==0:d//=t;k-=1
    return k
def zero(i,s,t):
    return min(valuation(x,t)for x in offer(i,s)[1] if x)==0
def seat(i,t):
    return next(j for j,x in enumerate(offer(i,0)[0])if x%t)
def rank_or_zero(rows,t=p):
    return rank(rows,t) if rows else 0
def typ(i):
    return sum((w in ('LL','HK','MH','KM'))<<j for j,w in enumerate(names[i]))

BS=tuple(IE)
OLD_BLOCKS=((1,3),(2,5,6),(0,4,7))
force_by_block={}; extra={}; safe_caps=[]
fmcounts=[]; emptycounts=[]
for B,I in IE.items():
    assert len(I)==64*len(B) and sum(grade[i]for i in I)==192*len(B)
    assert all(cand[i][s]==0 for i in I for s in range(8)if s not in B)
    assert all(cand[i][s]%offer(i,s)[2]==0 for i in I for s in B)
    N={i for i in I if not set(B)&set(old[i])}
    M={i for i in I if i in MARK and MARK[i] not in old[i]}
    fn={i for i in I if any(cand[i][s]and s not in old[i]for s in B)}
    assert N|M<=fn and not M-N
    fmcounts.append(len(fn));emptycounts.append(len(N))
    all_m=[]
    forced=(N|M).copy()
    f2=[]
    for t in (2,7):
        G=defaultdict(list)
        for i in I:
            v=offer(i,0)[0]
            assert sum(bool(x%t)for x in v)==1
            G[seat(i,t)].append(i)
        assert len(G)==64 and all(len(g)==len(B)for g in G.values())
        Ft=set()
        for ids in G.values():
            Ms=[ss for ss in itertools.permutations(B)
                  if all(zero(i,s,t)and(i not in MARK or MARK[i]==s)for i,s in zip(ids,ss))]
            assert Ms
            Ft.update(i for j,i in enumerate(ids)if all(S[j]not in old[i]for S in Ms))
            all_m.append([frozenset(i for i,s in zip(ids,S)if s not in old[i])for S in Ms])
        f2.append(len(Ft))
        forced.update(Ft)
    assert forced<=fn
    force_by_block[B]=forced
    clauses=[]
    for H in all_m:
        Q=set(V-forced for V in H)
        if frozenset() in Q:continue
        L={V for V in Q if not any(U<V for U in Q)}
        assert len(L)==2 and all(len(x)==1 for x in L)
        clauses.append(tuple(sorted(next(iter(x))for x in L)))
    ex=tuple(sorted(set(clauses)))
    extra[B]=ex
    ht_old=tuple(sum(old[i]==O for i in I)for O in OLD_BLOCKS)
    ht_forced=tuple(sum(old[i]==O for i in forced)for O in OLD_BLOCKS)
    sh=[]
    for s in B:
        J=[i for i in I if i not in forced and s in old[i] and (i not in MARK or MARK[i]==s)]
        a=rank_or_zero([pure(i,s)for i in J])
        b=rank_or_zero([offer(i,s)[0]for i in J])
        assert a==b
        sh.append(a)
    caps=min(sh[0],64)+sum(sh[1:])
    if B==(5,6,7):
        J=[i for i in I if i not in forced and old[i]==(2,5,6)]
        Z=[i for i in J if typ(i) in (5,6)]
        assert len(J)==102 and Counter(map(typ,Z))=={5:42,6:44}
        assert [rank_or_zero([pure(i,s)for i in Z])for s in (5,6)]==[42,42]
        iso="6666665555556565666655555556565556555555656666665556555555555556666665555555566666666666656555555655.."
        assert len(iso)==len(J) and set(iso)==set('.56')
        keep=[(i,int(s))for i,s in zip(J,iso)if s!='.']
        assert len(keep)==100 and all(s in old[i]for i,s in keep)
        assert [rank_or_zero([pure(i,s)for i,a in keep if a==s])for s in (5,6)]==[57,43]
        caps=2*42+(102-86)+sh[2]
        print('FO terminal exact named cylinder counts 42/44, ranks 42/42, safe bin cap 100; literal isolated 57+43 certificate.')
    safe_caps.append(caps)
    print('FO new block',B,'old bins',ht_old,'empty',len(N),'forced at 2/7',tuple(f2),
          'forced union in old bins',ht_forced,'safe raw ranks',tuple(sh),'safe cap',caps,
          'FM actual paid changes',len(fn))
assert emptycounts==[13,0,17] and fmcounts==[75,147,103]
assert [len(force_by_block[B])for B in BS]==[33,39,42]
assert safe_caps==[86,121,141]
assert all(old[i]==((0,4,7)if s==0 else (1,3))for i,s in MARK.items())
assert extra=={(0,1):(),(2,3,4):((3,17),(41,185),(42,98),(269,413),(295,302)),(5,6,7):()}
B=(2,3,4);I=IE[B]
P=extra[B];assert len(set(sum(P,())))==10
hist=Counter(); winner=[]
for z in itertools.product(*P):
    X=force_by_block[B]|set(z)
    total=sum(rank_or_zero([pure(i,s)for i in I if i not in X and s in old[i]])for s in B)
    hist[total]+=1
    if total==121:winner.append(tuple(sorted(z)))
assert hist=={116:1,117:5,118:10,119:10,120:5,121:1}
assert winner==[(17,41,42,269,302)]
print('FO middle five simultaneous two-prime pairs',P,'true 2221 safe-cap distribution',sorted(hist.items()),
      'equality five',winner[0])
print('FO exact support lower by new block 42,71,51; global 164. Actual paid FM graph upper 325.')
