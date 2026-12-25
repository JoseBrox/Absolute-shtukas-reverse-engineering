#!/usr/bin/env python3
"""Read-only proof controls for the FJ structural companion, on the pinned stock."""
import hashlib
import itertools as it
import subprocess
import sys
from fractions import Fraction as F

ROOT = sys.argv[1]
BASE = "d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e"
P = 2221
q = 14
W = ("LL", "HL", "LK", "HK", "MH", "KH", "MM", "KM")
DOCS = (
    ("an-all-prime-section-and-a-source-projection-obstruction", "d3a3cbd4ea24442d41150b1c4bb25a86b048d51e"),
    ("three-whole-original-pattern-blocks", "fe1ed7439364d72ce999888a911966b888101cc3"),
    ("a-score-cut-and-marked-row-after-a-paid-section", "5f42256355311fb1d961c181117e733cfce37af9"),
    ("sparse-all-prime-projector", "4ace79d9ff505d81019972eee025b9f55f53b370"),
)
def git(*args):
    return subprocess.check_output(("git", "-C", ROOT, *args))
for title, sha in DOCS:
    assert git("rev-parse", f"{BASE}:research/foundations-rebuild/{title}.md").decode().strip() == sha
stock = git("show", f"{BASE}:computations/three-original-pattern-blocks/verify.js")
assert hashlib.sha256(stock).hexdigest() == "80571d6e80b3860f414114492dea08ca07c07ae821c02c2e1538416a657351e6"
assert b'["LL","HL","LK","HK","MH","KH","MM","KM"]' in stock

def tp(x, y):
    return tuple(a*b for a in x for b in y)
def eye(v):
    return tuple(reversed(v))
def letter(a, b):
    return {"L": (1, 0), "M": (0, 1), "H": (7, 2), "K": (2, -31087 if b else 7)}[a]
def loc(w,s):
    a,b = W[w]
    return tp(letter(b,0), letter(a,1)) if s else tp(letter(a,0), letter(b,1))
def inv(v,s):
    a,b,c,d = v
    if not s:
        return (F(a,14), F(b,14)-F(d,49), F(c,14)-F(d,28), F(d,14))
    return (F(a-28*b-14*c,196), F(b,2), F(c,7), F(d,14))
def val(x,p):
    def vp(n):
        k=0
        while n%p == 0:
            n//=p
            k+=1
        return k
    return vp(abs(x.numerator))-vp(x.denominator)
def rank(rows):
    basis={}
    for row in rows:
        v=[x%P for x in row]
        for j in range(len(v)):
            z=v[j]
            if z == 0:
                continue
            if j not in basis:
                basis[j]=[x*pow(z,-1,P)%P for x in v]
                break
            v=[(a-z*b)%P for a,b in zip(v,basis[j])]
    return len(basis)
def bit(a,j):
    return a>>j&1
def par(a):
    return a.bit_count()%2
def bits(v):
    return sum(a<<j for j,a in enumerate(v))
def tensor(v,w,u):
    return tp(tp(v,w),u)
r,c=[],[]
delta={}
low=[sum(z in "LM" for z in w) for w in W]
E=(1,0,0,1,1,0,0,1)
swap=(0,2,1,3)
for w in range(8):
    rs,cs=[],[]
    for s in range(2):
        v=loc(w,s)
        z=tuple(v[a] for a in swap) if s else v
        R=[j for j,u in enumerate(z) if u%2]
        C=[j for j,u in enumerate(z) if u%7]
        assert len(R)==len(C)==1
        rs.append(swap[R[0]]); cs.append(swap[C[0]])
        vp=inv(tuple(q**low[w]*x for x in v),s)
        assert all(t.denominator>0 and (q*q)%t.denominator==0 for t in vp)
        delta[w,s]=tuple(min(val(t,p) for t in vp if t) for p in (2,7))
    assert rs[0]==rs[1] and cs[0]==cs[1] and rs[0]%2==cs[0]//2
    r+=rs[:1]; c+=cs[:1]
assert r==[0,0,2,2,1,1,3,3] and c==[0,1,0,1,3,2,3,2]
for w,s in it.product(range(8),range(2)):
    x,y=r[w]>>1,c[w]&1
    assert E[w]==(1^x^y^(r[w]&1))
    assert delta[w,s]==((s-E[w])*(2*x-1),(s-E[w])*(2*y-1))
assert sum(low)==8

names=[(i&7,(i>>3)&7,i>>6) for i in range(512)]
coded=[]
raw={}
for i,n in enumerate(names):
    g=bits([r[w]&1 for w in n])
    X=bits([r[w]>>1 for w in n])
    Y=bits([c[w]&1 for w in n])
    e=bits([E[w] for w in n])
    assert e==7^X^Y^g
    coded.append((g,X,Y,e))
    for s in range(8):
        D=tuple(sum(delta[w,bit(s,j)][z] for j,w in enumerate(n)) for z in (0,1))
        assert (D[0]==0)==((X^s).bit_count()==(X^e).bit_count())
        assert (D[1]==0)==((Y^s).bit_count()==(Y^e).bit_count())
        if not (D[0] and D[1]):
            assert par(s)==par(e)
        raw[i,s]=tensor(*(loc(w,bit(s,j)) for j,w in enumerate(n)))
assert len({(g,x,y) for g,x,y,e in coded})==512
print("Stock, 512 literal chambers, 8192 signed Hamming seat tests passed.")

A=[loc(w,0) for w in (1,2,5,6)]
B=[loc(w,0) for w in (0,3,4,7)]
la=(14,-4,-49,0)
lb=(0,-49,-4,14)
dot=lambda v,w: sum(a*b for a,b in zip(v,w))%P
assert rank(A)==rank(B)==3 and rank(A+B)==4
assert all(dot(la,v)==0 for v in A) and all(dot(lb,v)==0 for v in B)
b=[tuple(x*pow(dot(la,v),-1,P)%P for x in v) for v in B]
assert [dot(la,v) for v in B]==[14,2025,1878,2213]
assert all((a+c-d-e)%P==0 for a,c,d,e in zip(*b))
diff=[tuple((a-c)%P for a,c in zip(b[j],b[j+1])) for j in (0,2)]
assert rank(diff)==2
for s in range(8):
    exact=[i for i,(g,x,y,e) in enumerate(coded) if (x^s).bit_count()==(x^e).bit_count() and
                                                    (y^s).bit_count()==(y^e).bit_count()]
    assert len(exact)==112 and rank(raw[i,s] for i in exact)==51
    for eps in (0,1):
        pool=[i for i,(*_,e) in enumerate(coded) if par(e)==eps]
        assert len(pool)==256 and rank(raw[i,s] for i in pool)==60
def dim(S):
    return sum(2**(3-j.bit_count())*len({e&j for e in S}) for j in range(8))
for eps in (0,1):
    X=[e for e in range(8) if par(e)==eps]
    for j,k in enumerate((0,27,42,53,60)):
        for S in it.combinations(X,j):
            assert dim(S)==k
            assert rank(raw[i,0] for i,(*_,e) in enumerate(coded) if e in S)==k
print("Eight true sheets: 112 double-zero offers, rank 51; both parity spans rank 60.")
print("32 exact parity-subset cylinders: ranks 0,27,42,53,60; at least 13 mixed lines per direction.")

# In an opposite-parity pair, each preferred sheet has a wholly separate matching.
# Enumerate the genuine complete X->Y matchings for its own same-parity names.
for s in range(8):
    markmax={e:0 for e in range(8) if e!=s and par(e)==par(s)}
    maxchanges=0
    for g in range(8):
        adj=[[] for _ in range(8)]
        for gg,X,Y,e in coded:
            if gg==g and (X^s).bit_count()==(X^e).bit_count() and (Y^s).bit_count()==(Y^e).bit_count():
                adj[X].append((Y,e))
        def matching(x, used, cs):
            if x==8:
                yield cs
            else:
                for y,e in adj[x]:
                    if not bit(used,y):
                        yield from matching(x+1,used|(1<<y),cs+[e])
        M=list(matching(0,0,[]))
        uniform=(s^g) in (0,7)
        assert len(M)==(36 if uniform else 4)
        l=max(sum(e!=s for e in m) for m in M)
        assert l==(6 if uniform else 4)
        maxchanges+=l
        for e in markmax:
            markmax[e]+=max(m.count(e) for m in M)
    assert maxchanges==36 and set(markmax.values())=={16}
print("Odd-pair preferred margins per sheet: >=28 own-code, <=16 each other same-parity code.")

# Check the actual site generators of the uncut three-prime symmetry, not an all-M claim.
perm=(6,7,4,5,2,3,0,1)
assert all(low[w]==low[perm[w]] for w in range(8))
for s,w in it.product(range(2),range(8)):
    assert delta[perm[w],s^1]==delta[w,s]
    g,x,y,e=r[w]&1,r[w]>>1,c[w]&1,E[w]
    u=perm[w]
    assert (r[u]&1,r[u]>>1,c[u]&1,E[u])==(g^1,x^1,y^1,e^1)
    v=loc(w,s); target=loc(u,s^1)
    v=tuple(v[a] for a in swap) if s else v
    target=tuple(target[a] for a in swap) if s^1 else target
    assert all(tuple(x%p for x in eye(v))==tuple(x%p for x in target) for p in (2,7,P))
print("Actual letter and factor recoding checked only for uncut 2,7,2221.")
