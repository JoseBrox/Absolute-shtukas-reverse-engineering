#!/usr/bin/env python3
"""FK: exact projective-cycle optimization and literal p^2 witness, stdlib."""
from collections import Counter, defaultdict
from contextlib import redirect_stdout
from functools import lru_cache
import hashlib
import io
from itertools import product
import json
from math import prod
from pathlib import Path
import sys

repo = sys.argv[1]
if sys.argv[2:] == ['-']:
    fi, fh = (s.encode() for s in json.load(sys.stdin))
else:
    fi, fh = (Path(s).read_bytes() for s in sys.argv[2:])
assert len(fi) == 9777 and hashlib.sha256(fi).hexdigest() == (
    '15a7533b7d1574c03470d1667cb9849caf6befde8dc1e5f58c633cb4f0be51de')
assert len(fh) == 9778 and hashlib.sha256(fh).hexdigest() == (
    'a399561f4cf00ad62f21b5220ac24661d52c98c09b8ef228be5f6332e0bac381')
scope = {}
argv, src = sys.argv, sys.stdin
sys.argv = ['accepted-fi-verify.py', repo, '-']
sys.stdin = io.TextIOWrapper(io.BytesIO(fh))
try:
    with redirect_stdout(io.StringIO()) as original:
        exec(compile(fi, 'accepted-fi-verify.py', 'exec'), scope)
finally:
    sys.argv, sys.stdin = argv, src
data = original.getvalue().encode()
assert len(data) == 548 and hashlib.sha256(data).hexdigest() == (
    '356a5317589874d1abcb601c107606ee39eb7a7b028e35a0e81455a6f80bb1cf')

old_blocks = scope['all_coeff'][0]
block = (1, 2)
old = old_blocks[block]
digits, types, grade, ambient, mult = (
    scope[s] for s in ('digits','types','grade','ambient','mult'))
rank, read_matrix, schur_profile = (
    scope[s] for s in ('rank','read_matrix','schur_profile'))
q, p = 14, 2221
fix = {422:(0,1),436:(1,0),439:(8,7),446:(7,8)}
assert all(old[i] == v for i,v in fix.items())
assert len(old)==128 and sum(grade[i] for i in old)==384
assert sorted(i for D in old_blocks.values() for i in D) == list(range(512))

residues = ((0,0,2,2,1,1,3,3),(0,1,0,1,3,2,3,2))
partners = []
for r in residues:
    groups = defaultdict(list)
    for i in old:
        groups[sum(r[j]*4**k for k,j in enumerate(digits[i]))].append(i)
    assert len(groups) == 64 and all(len(v) == 2 for v in groups.values())
    partners.append({a:b for u,v in groups.values() for a,b in ((u,v),(v,u))})
cycles, unseen = [], set(old)
while unseen:
    first = i = min(unseen)
    c = []
    while i not in c:
        c.append(i)
        i = partners[(len(c)-1) % 2][i]
    assert i==first and len(c)%2==0 and set(c)<=unseen
    unseen.difference_update(c)
    cycles.append(c)
assert Counter(map(len,cycles))=={4:8,8:12}

def state(a,b):
    s = []
    for t in (2,7):
        if a % t: s.append(b*pow(a,-1,t)%t)
        elif b % t: s.append(t)
        else: return None
    return tuple(s)

def mode(a,b):
    return int(bool(a))+2*int(bool(b))

def cost(a,b):
    return a*a+b*b

def update(D,k,v):
    D[k]=min(D.get(k,v),v)

delta=(((1,1),(0,0)),((0,0),(-1,1)),((0,0),(1,-1)),((-1,-1),(0,0)),
       ((1,-1),(0,0)),((0,0),(-1,-1)),((0,0),(1,1)),((-1,1),(0,0)))
zero={}
for i in old:
    for s in block:
        ds=tuple(sum(delta[j][s>>k&1][l] for k,j in enumerate(digits[i])) for l in (0,1))
        assert mult[i,s] == 2**max(0,-ds[0])*7**max(0,-ds[1])
        zero[i,s] = ds == (0,0)

opt = {}
for i in old:
    if i in fix:
        ab=fix[i]; opt[i]={(state(*ab), mode(*ab)): (cost(*ab),ab)}
        continue
    m,n=mult[i,1],mult[i,2]
    opt[i]={}
    # All shortest representatives, including a nonzero multiple of 14 when
    # a support bit is required but its residue is zero.
    for a,b in product(range(15), range(-14,15)):
        if not a and b<0: continue
        v=(a*m,b*n)
        u=state(*v); M=mode(*v)
        if u is None: continue
        if M in (1,2) and not zero[i,M]: continue
        value=cost(*v)
        key=(u,M)
        opt[i][key]=min(opt[i].get(key,(value,v)),(value,v))

inside={i for i in old if types[i] in (1,2)}
assert len(inside)==104
inside_pure=[
    [ambient[i,s] for i in sorted(inside) if any(M==s for _,M in opt[i])]
    for s in block
]
assert list(map(len,inside_pure)) == [65,65]
assert [rank(D,p) for D in inside_pure] == [36,36]
assert sorted(i for i in old if i not in inside and all(M==3 for _,M in opt[i])) == [
    209,280,472,494]

def solve_min(c):
    winners=[]; C=None
    for (f,m),(w,ab) in opt[c[0]].items():
        def get(start):
            @lru_cache(None)
            def rec(k,s):
                if k==len(c):
                    return (1,{()}) if s[(k-1)%2]!=start[(k-1)%2] else (0,set())
                best=0; out=set()
                for (u,n),(z,_) in opt[c[k]].items():
                    if s[(k-1)%2]==u[(k-1)%2]: continue
                    a,t=rec(k+1,u)
                    if a:
                        value=z*a
                        if not best or value<best:
                            best=value;out=set()
                        if value==best: out.update((n,)+v for v in t)
                return best,out
            return rec
        x,T=get(f)(1,f)
        if not x: continue
        price=w*x
        if C is None or price<C: C=price;winners=[]
        if C==price: winners.extend((m,)+t for t in T)
    assert C is not None
    return C,sorted(set(winners))

def solve_count(c):
    out={}
    for (f,m),(w,_) in opt[c[0]].items():
        u,v=(int(m==3 and c[0] in inside),int(m==3 and c[0] not in inside))
        T={(f,u,v):w}
        for j,i in enumerate(c[1:],1):
            N={}
            for (s,a,b),z in T.items():
                for (t,n),(d,_) in opt[i].items():
                    if s[(j-1)%2]==t[(j-1)%2]: continue
                    u,v=(int(n==3 and i in inside),int(n==3 and i not in inside))
                    update(N,(t,min(12,a+u),min(4,b+v)),z*d)
            T=N
        for (z,a,b),w in T.items():
            if z[(len(c)-1)%2]!=f[(len(c)-1)%2]: update(out,(a,b),w)
    return out

mins=[solve_min(c) for c in cycles]
M0=prod(w for w,_ in mins)
assert M0==342787017884704==4834*34*4804*12769*34
hist=Counter()
for selection in product(*(a for _,a in mins)):
    S=dict(zip((i for c in cycles for i in c),(x for m in selection for x in m)))
    total=sum(rank([ambient[i,s] for i in sorted(inside) if S[i]&s],p) for s in block)
    hist[total]+=1
assert sum(hist.values())==128 and max(hist)==73
print('FK twenty native alternating cycles: eight length 4, twelve length 8; exact unrestricted 2/7 product minimum',M0)
print('FK all 128 minimizing support patterns: native overloaded blocks project to total rank at most 73; global cap 97, not 108.')

A={(0,0):1}
for c in cycles:
    B={}
    table=solve_count(c)
    for (a,b),z in A.items():
        for (d,e),w in table.items():
            update(B,(min(12,a+d),min(4,b+e)),z*w)
    A=B
assert min(A.values())==M0
assert A[12,4]==43876738289242112==128*M0
print('FK necessary native mixed quota 12 inside plus 4 outside; exact quota-cycle relaxation',A[12,4])

# Closed original coefficients: signed shortest allowed under old separate
# 2/7 roles, then these literal changed-role rows. No search in witness replay.
Y=dict(fix)
for i,(a,b) in old.items():
    if i in fix:continue
    M,N=mult[i,1],mult[i,2]
    keep=(a%2!=0,a%7!=0,b%2!=0,b%7!=0)
    candidates=[]
    for u,v in product(range(8),range(-7,8)):
        if not u and v<0:continue
        x,y=M*u,N*v
        if (x%2!=0,x%7!=0,y%2!=0,y%7!=0)==keep:
            candidates.append((x,y))
    Y[i]=min(candidates,key=lambda ab:(cost(*ab),ab))
assert prod(cost(*ab) for ab in Y.values())==113**2*53**29*65**13*2405**9*2417
patch=[
(31,1,0),(69,0,1),(75,1,0),(89,0,1),(94,0,1),(101,49,-1),
(104,0,1),(111,1,-4),(119,1,0),(122,1,0),(125,4,-1),(126,0,1),
(136,1,-1),(139,1,-4),(147,1,0),(151,0,1),(154,0,1),(158,1,0),
(168,1,-1),(179,1,-1),(183,1,0),(186,1,0),(189,4,-1),(192,1,-2),
(199,1,0),(224,0,1),(246,0,1),(280,49,-1),(315,1,-49),(319,1,-1),
(321,1,-1),(325,1,0),(331,1,0),(332,0,1),(339,1,-49),(343,0,1),
(345,0,1),(346,0,1),(350,1,0),(353,1,-1),(367,1,-4),(381,4,-1),
(396,1,-1),(407,1,-1),(417,1,0),(421,0,1),(424,0,1),(435,0,1),
(442,1,0),(466,1,-1),(472,4,-1),(484,1,0),(494,1,-4)]
assert len(patch)==53 and len({i for i,x,y in patch})==53
assert all(i in old and i not in fix for i,x,y in patch)
Y.update({i:(x,y) for i,x,y in patch})
Y=dict(sorted(Y.items()))
assert set(Y)==set(old)
assert all(Y[i]==v for i,v in fix.items())
for i,ab in Y.items():
    assert all(v%mult[i,s]==0 for s,v in zip(block,ab))
assert [sum(mode(*ab)==j for ab in Y.values()) for j in (1,2,3)]==[51,52,25]
for k,P in enumerate(partners):
    assert all(state(*Y[i])[k]!=state(*Y[j])[k] for i,j in P.items())
R=read_matrix(Y,block,True); U=read_matrix(Y,block,False)
assert [rank(R,t) for t in (2,7)]==[128,128]
assert schur_profile(R,p)==schur_profile(U,p)==(108,20)
for B,D in old_blocks.items():
    if B!=block:
        RR=read_matrix(D,B,True)
        assert [rank(RR,t) for t in (2,7)]==[192,192]
clip={i:tuple(c*ambient[i,s][-1]//q**5 for s,c in zip(block,ab))
       for i,ab in Y.items() if grade[i]>=5 and ambient[i,block[0]][-1]}
assert clip == {422:(0,2),436:(2,0),439:(-248696,49),446:(49,-248696)}
V=prod(cost(*ab) for ab in Y.values())
assert V==18346654646865335022705681456865280==2**9*17**8*2402**4*5*2417*113**2
Vold=prod(cost(*ab) for ab in old.values())
assert Vold==113**44*2465**10
assert 9*10**89*V<Vold<10**90*V
print('FK literal 53-row splice, 103 pure plus 25 mixed, both exact relative prime ranks and actual ambient/raw 2221^2 profile (108,20).')
print('FK unchanged 4 clipped rows, both untouched triple blocks, squared source-volume product',V)
print('FK entire 128-row original coefficient digest', hashlib.sha256(repr(list(Y.items())).encode()).hexdigest())
