"""Reproduce the four-bit pure matrices and literal-support controls, using Python 3."""
from itertools import combinations
from math import comb

EDGES = list(combinations(range(4), 2))
MODULI = [(2, 1), (2, 2), (2, 3), (3, 2), (5, 1)]


def columns(G, S, middle=False):
    """Use literal upper graph columns, not a component prescription."""
    C = []
    for i, j in G:
        for x in S:
            a, b = (x >> i) & 1, (x >> j) & 1
            if a and b and not middle:
                C.append({x})
            if a and not b:
                C.append({x, x ^ (1 << i) ^ (1 << j)})
    return C


def length(C, S, p, h):
    """Physical image length over Z/p^h via minimal valuation pivots."""
    q = p**h
    rows = [[int(x in col) for col in C] for x in S]

    def vp(x):
        k = 0
        while k < h and x % p == 0:
            k += 1
            x //= p
        return k

    out = 0
    for s in range(min(len(C), len(S))):
        k, i, j = min((vp(rows[i][j]), i, j) for i in range(s,len(S))
                      for j in range(s,len(C)))
        if k == h:
            break
        rows[s],rows[i] = rows[i],rows[s]
        for row in rows:
            row[s],row[j] = row[j],row[s]
        pk = p**k
        u = pow(rows[s][s] // pk, -1, q)
        rows[s] = [u*a % q for a in rows[s]]
        for i in range(s+1,len(S)):
            t = rows[i][s] // pk
            rows[i] = [(a-t*b) % q for a,b in zip(rows[i],rows[s])]
        out += h-k
    return out


def site_components(G):
    unseen = set(range(4))
    ncomp = nbip = 0
    while unseen:
        root = unseen.pop()
        col, path, bip = {root: 0}, [root], True
        for i in path:
            for a,b in G:
                if i not in (a,b):
                    continue
                j = a+b-i
                if j in col:
                    bip = bip and col[j] != col[i]
                else:
                    unseen.remove(j)
                    path.append(j)
                    col[j] = 1-col[i]
        ncomp += 1
        nbip += bip
    return ncomp, nbip


def retained(q, e, top=False):
    return sum((q >> i) & 1 for i in e) >= (2 if top else 1)


def bits(S, D):
    return [s for i,s in enumerate(S) if D >> i & 1]


max_defect = [0]*5
joint_cases = strict_cases = 0
for mask in range(64):
    G = bits(EDGES, mask)
    n,b = site_components(G)
    for k in range(5):
        S = [x for x in range(16) if x.bit_count() == k]
        C = columns(G, S)
        r,t = comb(4,k)-comb(b,k), comb(n,k)-comb(b,k)
        for p,h in MODULI:
            assert length(C,S,p,h) == h*r-int(p==2)*t
        if n == 1 and k >= 2:
            for D in range(1 << len(S)):
                X = bits(S,D)
                CX = [col for col in C if col <= set(X)]
                d = len(X)-length(CX,X,3,1)
                assert len(X)*3-length(CX,X,2,3) == 3*d
                max_defect[k] = max(max_defect[k],d)
                strict_cases += 1
    for u,v in G:
        e = (u,v)
        for f in (f for f in G if u in f and f != e):
            for g in (g for g in G if v in g and g != e):
                S = list(range(16))
                U = {s for s in S if retained(s,e) and retained(s,f)}
                W = {s for s in S if retained(s,e) and retained(s,g)}
                F = columns([e],S)
                A = [col for col in F if col <= U|W]
                B = [col for col in F if col <= U or col <= W]
                rank = 2**(2-len((set(f)|set(g))-set(e)))
                for p,h in MODULI:
                    assert length(A,S,p,h)-length(B,S,p,h)==h*rank
                joint_cases += 1

def forest_basis(G, joints):
    """Build the squarefree triangular lift over Z and inspect the actual marks."""
    parent = {}
    reached = set()
    order = []
    degree = [sum(i in e for e in G) for i in range(4)]
    for root in sorted(range(4), key=lambda i: -degree[i]):
        if root in reached:
            continue
        queue = [root]
        reached.add(root)
        for v in queue:
            order.append(v)
            for e in G:
                if v not in e:
                    continue
                u = sum(e)-v
                if u not in reached:
                    reached.add(u)
                    parent[u] = v
                    queue.append(u)

    def key(x):
        return sum(((x >> i) & 1) << j for j,i in enumerate(order))

    for word in range(16):
        v = {0: 1}
        for j in order:
            if word & (1 << j):
                z = [1 << j] + ([1 << parent[j]] if j in parent else [])
                new = {}
                for t,a in v.items():
                    for u in z:
                        if not t & u:
                            new[t|u] = new.get(t|u,0)+a
                v = new
        assert v[word] == 1 and all(x==word or key(x)<key(word) for x in v)
        for j,i in parent.items():
            e = (i,j)
            if word & (1 << j):
                assert all(retained(x,e) for x in v)
                for x in range(16):
                    if ((x >> i) ^ (x >> j)) & 1:
                        assert v.get(x,0)==v.get(x^(1<<i)^(1<<j),0)
            if joints:
                for top in (False,True):
                    if retained(word,e,top):
                        assert all(retained(x,e,top) for x in v)


forest_count = star_count = 0
for mask in range(64):
    G = bits(EDGES, mask)
    n,b = site_components(G)
    if len(G) != 4-n:
        continue
    joints = not any(all(sum(i in f for f in G)>1 for i in e) for e in G)
    forest_basis(G,joints)
    forest_count += 1
    star_count += joints
assert (forest_count,star_count)==(38,26)

assert max_defect == [0,0,3,1,0] and joint_cases == 192
S2 = [s for s in range(16) if s.bit_count() == 2]
G = [(0,1),(0,2),(1,2),(0,3)]
for p,h in MODULI:
    assert length(columns(G,S2),S2,p,h)==6*h
    assert length(columns(G,S2,middle=True),S2,p,h)==6*h-int(p==2)
    assert length([{10,12},{10}], [10,12], p,h)==2*h
    # In the old triangle+isolated component the retained tie is primitive
    # locally, but the raw restriction permits any even coordinate total.
    assert sum(1 for a in range(p**h) for b in range(p**h)
               if (a+b) % (2 if p==2 else 1)==0) == p**(2*h-int(p==2))
print(f"320 four-bit Smith cases, {strict_cases} bulk restrictions, {joint_cases} joint obstructions; 38 forest and 26 joint bases.")
