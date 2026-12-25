#!/usr/bin/env python3
"""Exact finite controls for AP28I cap propagation; no claimed native Hilbert model."""
import hashlib
import itertools
import json
import random
import sys
from fractions import Fraction as F
from pathlib import Path

PINS = {
    "w": (23524, "23500ac643ad78f3c61a31a877abf1d0883812a22057a87634ac421b3f22a8b1"),
    "b": (13691, "616802c68ad15c2f4091ea829930055231bd1447c78c94a2ee015f3c8e4bbd49"),
    "h": (16632, "2e842d2565c04fe78bbd36e1189faf8e63e26b27bdc569e61d62fa02dd1a5d92"),
    "g": (21372, "7780174d3cc833a1b857f2eff226af66725b7a19c1353db21aecbd335aaccce2"),
}
if sys.argv[1:] == ["--stdin"]:
    src = {k: v.encode() for k, v in json.load(sys.stdin).items()}
elif len(sys.argv) == 5:
    src = {k: Path(p).read_bytes() for k, p in zip(PINS, sys.argv[1:])}
else:
    raise SystemExit("usage: verify.py ORIGINAL_W AP28B_COMPANION AP28H_PRIMARY GC | --stdin")
assert {k: (len(v), hashlib.sha256(v).hexdigest()) for k, v in src.items()} == PINS

def inertia_pos(a):
    """Positive eigenvalue count by exact symmetric congruence."""
    a = [[F(x) for x in row] for row in a]
    k = 0
    while a:
        n = len(a)
        piv = next((i for i in range(n) if a[i][i]), None)
        if piv is not None:
            v = a[piv][piv]
            k += int(v > 0)
            ix = [i for i in range(n) if i != piv]
            a = [[a[i][j]-a[i][piv]*a[piv][j]/v for j in ix] for i in ix]
            continue
        p = next(((i,j) for i in range(n) for j in range(i) if a[i][j]), None)
        if p is None:
            break
        i,j = p
        v = a[i][j]
        ix = [r for r in range(n) if r not in p]
        a = [[a[r][s]-(a[r][i]*a[j][s]+a[r][j]*a[i][s])/v for s in ix] for r in ix]
        k += 1
    return k

def rank(a, n):
    a = [[F(x) for x in row] for row in a]
    r = 0
    for j in range(n):
        p = next((i for i in range(r,len(a)) if a[i][j]), None)
        if p is not None:
            a[r],a[p] = a[p],a[r]
            for i in range(r+1,len(a)):
                c = a[i][j]/a[r][j]
                a[i] = [v-c*w for v,w in zip(a[i],a[r])]
            r += 1
    return r

rng = random.Random(28)
thresholds = (F(0),F(1,8),F(1,3),F(1,2),F(5,8),F(3,4),F(15,16),F(1))
spectral = bracket = 0
for _ in range(80):
    p,q = rng.randrange(2,7),rng.randrange(2,7)
    K = [[rng.randrange(-5,6) for _ in range(q)] for _ in range(p)]
    W = [[int(i==j) + sum(K[a][i]*K[a][j] for a in range(p)) for j in range(q)]
         for i in range(q)]
    zi,wi = tuple(range(p)),tuple(range(q))
    z0 = tuple(i for i in zi if rng.randrange(2))
    w0 = tuple(i for i in wi if rng.randrange(2))
    def n_at(z,w,t):
        return inertia_pos([[sum(K[a][i]*K[a][j] for a in z)-t*W[i][j]
                            for j in w] for i in w])
    for t in thresholds:
        hi,mid,lo = n_at(zi,wi,t), n_at(z0,wi,t), n_at(z0,w0,t)
        assert 0 <= hi-mid <= p-len(z0)
        assert 0 <= mid-lo <= q-len(w0)
        spectral += 1

    # Six earlier ordinary coordinate rows, with two disjoint nested corridor sets,
    # and a terminal interval represented by independent possibly oblique columns.
    l = 6
    cols = [[int(a==j) for j in range(l)] for a in range(l)]
    for _step in range(15):
        i,j = rng.sample(range(l),2)
        c = rng.choice((-2,-1,1,2))
        cols[i] = [x+c*y for x,y in zip(cols[i],cols[j])]
    perm = rng.sample(range(l),l)
    n = rng.randrange(l+1)
    Imin = perm[:n]
    q0l,q1l = rng.randrange(2),rng.randrange(1,4)
    q0r,q1r = rng.randrange(2),rng.randrange(1,4)
    cm, cp = list(range(q0l))+list(range(3,3+q0r)),list(range(q1l))+list(range(3,3+q1r))
    zplus = l-rank([cols[i] for i in cm],l)
    zminus = n-rank([[cols[i][j] for j in Imin] for i in cp],n)
    assert 0 <= zplus-zminus <= l-n+len(cp)-len(cm)
    bracket += 1

margins = rows = normalized = 0
for w,s,e,d in itertools.product((F(1,8),F(1,9),F(1,16)),
                                 (F(0),F(1,64),F(1,32)),
                                 (F(0),F(1,20000),F(1,16384)),
                                 (F(0),F(1,1024),F(1,64))):
    # Units of r, with independent origins a0,t0. Nearest retained AP28B bounds.
    assert 0 <= s <= w
    im,ip = -F(13,16)-d,-F(11,16)+d
    old_f_late,old_e_early = -1+w/16+e,1-w/16-e
    assert old_f_late < im < ip < old_e_early
    assert -F(3,2)+s+e+d < -F(1,8) < F(1,8) < F(3,2)-e-d
    # Rank-strip budget leaves more than 99% at the displayed small width.
    assert F(7967,8000)-F(2,5)*16/F(2000) > F(99,100)
    margins += 1
for u,x,v,p,w in itertools.product((-2,0,3),repeat=5):
    z=u+x+v
    a,b,c,d,e,f=-3*u,v,6*u,p,-z-2*u,4*z+w
    assert (a+b+c+e,2*a+c+d,c+3*e+f) == (-x,p,z+w)
    rows += 1
# Exact scalar propagation bound including unequal target dimensions and
# possible sign reversal after normalization.
for d in range(1,10):
    for k in range(8):
        for L in (F(1,3),F(1),F(7,4)):
            for a,b in itertools.product((F(0),F(1,2),F(1)),repeat=2):
                old,added=a*L*d,b*L*k
                assert abs((old+added)/(d+k)-old/d) <= L*k/(d+k)
                normalized += 1

print("pin W AP28B AP28H GC: exact bytes")
print(f"original protected endpoint margin controls: {margins}")
print(f"original six-column held-output controls: {rows}")
print(f"rank-strip kernel controls: {bracket}")
print(f"two-sided exact principal-angle threshold controls: {spectral}")
print(f"rank-normalization controls: {normalized}")
print("finite controls only; no native Hilbert form or uncapped tail inferred")
