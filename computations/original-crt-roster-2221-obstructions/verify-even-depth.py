#!/usr/bin/env python3
"""FI: exact original cylinder and literal p^2 certificate (no solver)."""
import ast
from collections import Counter
import hashlib
from itertools import combinations, permutations, product
from math import gcd, isqrt, prod
import subprocess
import sys

ROOT, input_path = sys.argv[1:]
base = 'd743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e'
sources = {
    'computations/three-original-pattern-blocks/verify.js':
        '80571d6e80b3860f414114492dea08ca07c07ae821c02c2e1538416a657351e6',
    'research/foundations-rebuild/an-all-prime-section-and-a-source-projection-obstruction.md':
        '18b1994bdd73220165fe038d89a4390abdc1b79059c92211805da83d5b58c161',
    'research/foundations-rebuild/three-whole-original-pattern-blocks.md':
        '3c76522754431442d45fed5b0937ba412162f45f846f043147c81313af548839',
    'research/foundations-rebuild/a-score-cut-and-marked-row-after-a-paid-section.md':
        '56964895c6504bea39cff02b38e5bfb0de6dec5cec95cdd0a207eabba6cb0fee',
}
for path, digest in sources.items():
    data = subprocess.check_output(['git', '-C', ROOT, 'show', base+':'+path])
    assert hashlib.sha256(data).hexdigest() == digest
if input_path == '-':
    stage = sys.stdin.buffer.read()
else:
    with open(input_path, 'rb') as f:
        stage = f.read()
assert len(stage) == 9778 and hashlib.sha256(stage).hexdigest() == (
    'a399561f4cf00ad62f21b5220ac24661d52c98c09b8ef228be5f6332e0bac381')
roles = {}
for node in ast.parse(stage).body:
    if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
        tag = node.targets[0].id
        if tag in ('ROSTER0', 'ROSTER1'):
            roles[tag] = tuple(tuple(map(int, x)) for x in ast.literal_eval(node.value))
assert len(roles) == 2

q, p = 14, 2221
assert all(p % k for k in range(2, 1+isqrt(p)))
assert -31087 == 7-q*p
Q = q*q
letters = {'L':(1,0), 'M':(0,1), 'H':(7,2), 'K':(2,7)}
rights = {**letters, 'K':(2,-31087)}
W = 'LL HL LK HK MH KH MM KM'.split()
A, B = (1,2,5,6), (0,3,4,7)
L = ((14,-4,-49,0),(0,-49,-4,14))
def tensor(a,b):
    return tuple(x*y for x in a for y in b)

def numerator(raw, band):
    """196 P_band^{-1} in the original, not residue-swapped, coordinates."""
    a,b,c,d = raw
    return ((14*a,14*b-4*d,14*c-7*d,14*d) if band == 0 else
            (a-28*b-14*c,98*b,28*c,14*d))

def det4(rows):
    return sum((-1)**sum(s[i]>s[j] for i,j in combinations(range(4),2)) *
               prod(rows[i][s[i]] for i in range(4))
               for s in permutations(range(4)))

for band, diag in enumerate(((14,14,14,196),(196,14,14,14))):
    old = [tuple(x*(i==j) for j in range(4)) for i,x in enumerate(diag)]
    old += [(14,4,49,14)]
    assert all(not x % Q for v in old for x in numerator(v,band))
    assert gcd(*(det4(m) for m in combinations(old,4))) == q**4
    # The proposed triangular P has that same index, hence the containing
    # basis is the actual original raw lattice (not a saturation).

common = [tensor(letters[w[0]],letters[w[1]]) for w in W]
table = [tuple(sum(a*b for a,b in zip(u,v)) for u in L) for v in common]
assert table == [(14,0),(0,-8),(0,-343),(-196,-2221),(-343,0),
                 (-2221,-196),(0,14),(-8,0)]
a,b = L
assert (a[0]*b[3]-a[3]*b[0]) % p

def rank(rows,prime):
    piv = {}
    for row in rows:
        r = [z%prime for z in row]
        for j,t in enumerate(r):
            if not t:
                continue
            if j in piv:
                r[j:] = [(a-t*b)%prime for a,b in zip(r[j:],piv[j])]
            else:
                u = pow(t,-1,prime)
                piv[j] = [u*a%prime for a in r[j:]]
                break
    return len(piv)

assert [rank([common[i] for i in T],p) for T in (A,B)] == [3,3]
print('FI original p=2221 local A/B spans: 3,3; common intersection 2; signed dual table exact.')
data = {}
for band in (0,1):
    for j,w in enumerate(W):
        ab = w[::-1] if band else w
        v = tensor(letters[ab[0]],rights[ab[1]])
        vv = (v[0],v[2],v[1],v[3]) if band else v
        assert tuple((x-y)%p for x,y in zip(vv,common[j])) == (0,0,0,0)
        data[band,j] = (v,numerator(v,band))
digits = [tuple(i>>k&7 for k in (0,3,6)) for i in range(512)]
types = [sum((j in B)<<k for k,j in enumerate(t)) for t in digits]
grade = [sum(c in 'LM' for j in t for c in W[j]) for t in digits]
assert sum(grade) == 1536
ambient, rat, mult = {}, {}, {}
for i,t in enumerate(digits):
    for s in range(8):
        v,n = (1,),(1,)
        for k,j in enumerate(t):
            a,b = data[s>>k&1,j]
            v,n = tensor(v,a),tensor(n,b)
        div = q**(6-grade[i])
        m = div//gcd(div,*n)
        assert not m % 2 or not m % 7 or m==1
        assert m==1 or (div%m==0 and m%p!=0)
        assert all(not (x*m)%div for x in n)
        ambient[i,s], rat[i,s], mult[i,s] = tuple(x*q**grade[i] for x in v),(n,div),m

def dimension(E):
    return sum(2**T.count(-1) for T in product((-1,0,1),repeat=3)
               if any(all(t==-1 or t==((e>>j)&1) for j,t in enumerate(T)) for e in E))

partitions = (((1,2),(0,3,4),(5,6,7)),((0,1),(2,3,4),(5,6,7)))
targets = ((1,1),(14,1))
all_coeff = []
for r, partition in enumerate(partitions):
    a,b = roles[f'ROSTER{r}']
    assert len(a) == len(b) == 512
    G = {}
    for block in partition:
        assigned = [i for i in range(512) if a[i] in block]
        assert assigned == [i for i in range(512) if b[i] in block]
        assert len(assigned)==64*len(block) and sum(grade[i] for i in assigned)==192*len(block)
        Z = {}
        for i in assigned:
            cs = []
            for s in block:
                role, m = (int(s==a[i]),int(s==b[i])), mult[i,s]
                cs.append(0 if role==(0,0) else
                          next(m*t for t in range(1,15) if (m*t%2,m*t%7)==role))
            if r==0 and block==(1,2) and i in (439,446):
                cs = (8,7) if i==439 else (7,8)
            assert all(c%mult[i,s]==0 and (c%2,c%7)==(s==a[i],s==b[i])
                       for s,c in zip(block,cs))
            Z[i] = tuple(cs)
        G[block] = Z
    g = hashlib.sha256(str(sorted((B,sorted(A.items()))for B,A in G.items())).encode()).hexdigest()
    assert g == (
      'c5a0fc5b1bccfcd6d0da1cc0f71fb23d1f0f14331d5c6ff1a0b44d97c90da1cf',
      'f52365317a36041e22895489327bcaf208e74395ed46e93e0bb02d226ceef37a')[r]
    all_coeff.append(G)
    block = partition[0]
    D = G[block]
    clip = {i:tuple(c*ambient[i,s][-1]//q**5 for s,c in zip(block,z))
            for i,z in D.items() if grade[i]>=5 and ambient[i,block[0]][-1]}
    assert clip == ({422:(0,2),436:(2,0),439:(-248696,49),446:(49,-248696)},
                    {436:(0,2),438:(14,0),439:(0,-31087)})[r]
    t = tuple(gcd(*(mult[i,s]*ambient[i,s][-1]//q**5 for i in clip)) for s in block)
    assert t == targets[r]
    assert gcd(*(a*d-b*c for (a,b),(c,d) in combinations(clip.values(),2))) == prod(t)
    h = tuple(Counter(types[i] for i in D)[k] for k in range(8))
    assert h == ((0,52,52,0,8,0,0,16),(48,40,8,6,8,6,4,8))[r]
    free = Counter(types[i] for i in D if i not in clip)
    assert (all(free[k]>=2 for k in range(8))) == bool(r)
    E = (1,2) if r==0 else (0,1)
    n = sum(h[e] for e in E)
    assert (dimension(E),n) == ((42,104),(36,88))[r]
    cap = 2*dimension(E)+128-n
    assert cap == (108,112)[r]
    print('FI literal observed block', block, 'type counts', h,
          'joint cylinder', n, 'capacity', 2*dimension(E), 'rank cap', cap)

def read_matrix(roster,block,relative):
    rows = []
    for i,cs in roster.items():
        row = []
        for s,c in zip(block,cs):
            if relative:
                num,div=rat[i,s]
                assert all(not (c*x)%div for x in num)
                row.extend(c*x//div for x in num)
            else:
                row.extend(c*x for x in ambient[i,s])
        rows.append(row)
    return rows

def first_pivots(rows,p):
    """Row order and selected target columns from elimination only mod p."""
    D=[list(map(lambda x:x%p,r))for r in rows]
    n=len(D); I=list(range(n)); J=[]; k=0
    for j in range(n):
        pos=next((i for i in range(k,n) if D[i][j]),None)
        if pos is None:
            continue
        D[pos],D[k]=D[k],D[pos]
        I[pos],I[k]=I[k],I[pos]
        u=pow(D[k][j],-1,p)
        for i in range(k+1,n):
            c=D[i][j]*u%p
            if c:
                D[i][j:]=[(x-c*y)%p for x,y in zip(D[i][j:],D[k][j:])]
        J.append(j); k+=1
    return I,J

def schur_profile(rows,p):
    """Lift only a chosen full first-prime pivot and compute its Schur floor."""
    n=len(rows); m=p*p; I,J=first_pivots(rows,p); k=len(J)
    perm=J+[j for j in range(n)if j not in set(J)]
    D=[[rows[i][j]%m for j in perm]for i in I[:k]]
    for j in range(k):
        a=next(a for a in range(j,k) if D[a][j]%p)
        D[a],D[j]=D[j],D[a]
        u=pow(D[j][j],-1,m)
        D[j]=[u*x%m for x in D[j]]
        for i in range(k):
            if i!=j and (t:=D[i][j]):
                D[i]=[(x-t*y)%m for x,y in zip(D[i],D[j])]
    C=D
    assert all(C[i][j]==(i==j)for i in range(k)for j in range(k))
    S = []
    for i in I[k:]:
        u=[rows[i][j]%m for j in J]
        z=[(rows[i][perm[j]]-sum(x*C[t][j] for t,x in enumerate(u)))%m for j in range(k,n)]
        assert all(not x%p for x in z)
        S.append([x//p for x in z])
    return k,rank(S,p)

even=all_coeff[0]
block=(1,2)
r0=read_matrix(even[block],block,False)
r1=read_matrix(even[block],block,True)
assert [rank(r1, t)for t in (2,7)]==[128,128]
assert schur_profile(r0,p)==schur_profile(r1,p)==(108,20)
print('FI original fixed-clipped even graph: ranks 128,128 at 2,7; ambient and true raw p^2 pivots 108 units, 20 exactly once.')
print('FI exact optimum on the even observed allocation at 2221: 20 ambient raw length units at every depth h>=1.')
