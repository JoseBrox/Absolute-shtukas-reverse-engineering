"""CP-121. Python 3.12.16 standard library. Run with assertions enabled."""
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from functools import cache
from random import Random
from math import gcd


def frames():
    rng = Random(12107)
    def frame(d, n):
        if d == 1:
            return [[int(i == j) for i in range(n)] for j in range(n)]
        a, b = frame(d//2, n), frame(d//2, n)
        perm = [j+i for j in range(0, d*n//2, n) for i in rng.sample(range(n), n)]
        return [v+[v[i] for i in perm] for v in a]+[[0]*len(v)+v for v in b]
    def dot(v,w):
        return sum(a*b for a,b in zip(v,w))
    total = 0
    for m in range(6):
        d = 2**m
        for n in (1, 2, 3):
            M = frame(d, n)
            assert all(v[i] == 1 and not any(v[:i]) for i,v in enumerate(M))
            orth = []
            for j, v in enumerate(M):
                u = list(map(Q,v))
                for w,z in orth:
                    c = dot(v,w)/z
                    if c:
                        assert j//n > orth.index((w,z))//n
                        u = [x-c*y for x,y in zip(u,w)]
                z = dot(u,u)
                assert z == Q(2)**(m-2*(j//n).bit_count())
                orth.append((u,z))
                total += 1
    # In powers of 2 the half-entropy bound is an integer inequality.
    k = 0
    for m in range(10):
        d = 2**m
        u = 0
        for t in range(1, d+1):
            u += m-2*(t-1).bit_count()
            assert u >= 0 and 2**u*t**t*(d-t)**(d-t) <= d**d
            k += 1
    print("Exact residual squared lengths and dyadic prefix checks", total, k)


def wedges():
    # Test the leading exterior component after simultaneous substitutions.
    # A position labelled j may change by W_j and all earlier columns.
    def det(M):
        if not M:
            return 1
        return sum((-1)**i*M[0][i]*det([r[:i]+r[i+1:] for r in M[1:]])
                   for i in range(len(M)))
    def top(cols):
        terms = [(sum(I), I, det([[v[i] for i in I] for v in cols]))
                 for I in combinations(range(len(cols[0])), len(cols))]
        a = max(s for s,I,m in terms if m)
        return [(I,m) for s,I,m in terms if m and s == a]
    rng = Random(12108)
    count = 0
    for _ in range(500):
        n = 5
        cols, changed = [], []
        j = 0
        for _ in range(rng.randrange(1,5)):
            j += rng.randrange(2)
            v = [rng.randrange(-2,3) for _ in range(n)]
            test = [u[j:] for u in cols+[v]]
            def rank(A):
                for i in range(min(len(A),len(A[0])),0,-1):
                    if any(det([[r[b] for b in J] for r in I])
                           for I in combinations(A,i) for J in combinations(range(len(A[0])),i)):
                        return i
                return 0
            if len(test[0]) == 0:
                break
            if rank(test) == (rank(test[:-1]) if cols else 0):
                break
            c = [rng.randrange(-3,4) for u in cols]
            changed.append([v[i]+sum(a*w[i] for a,w in zip(c,cols))+
                            (rng.randrange(-3,4) if i<j else 0) for i in range(n)])
            cols.append(v)
        if cols:
            assert top(cols) == top(changed)
            count += 1
    print("Leading wedge tests",count)


def paths():
    # Rank on a two-dimensional scalar target. Direct minimization over
    # the zero space, each line and the full space. No selection algorithm.
    rng = Random(12109)
    total = drops = 0
    for p in (2,3,5):
        d = 4
        for _ in range(150):
            cols = [(c,rng.randrange(p+1)) for c in range(3) for _ in range(4)]
            cols += [(0,0),(0,1)]
            def rank():
                return min((2*d, sum(min(2,len(S)) for A in masks for S in A),
                            *(d+sum(int(bool(S-{l})) for A in masks for S in A)
                              for l in range(p+1))))
            masks = [[set() for _ in range(d)] for c in range(3)]
            moves = list(range(len(cols)))*d
            rng.shuffle(moves)
            pos = [0]*len(cols)
            gains = [[0]*d for col in cols]
            old = 0
            for i in moves:
                c,l = cols[i]
                masks[c][pos[i]].add(l)
                v = rank()
                gains[i][pos[i]] = v-old
                assert v-old in (0,1)
                pos[i] += 1
                old = v
            assert old == 2*d
            for c in range(3):
                g = [sum(a[t] for a,(j,l) in zip(gains,cols) if j==c) for t in range(d)]
                assert g == sorted(g,reverse=True)
            drops += sum(a != sorted(a,reverse=True) for a in gains)
            total += 1
    assert drops
    print("Aggregate decreasing paths and nonmonotone individual columns",total,drops)


def alphabet():
    # Test recovery of nonuniform diagrams by the rooted feature polynomial.
    # Normalize Laurent units by ratios to the lexicographically first point.
    P = tuple(range(4))
    def canon(x):
        return tuple(x.index(a) for a in x)
    A = sorted(set(canon(v) for v in product(P,repeat=4)))
    assert len(A)==15
    @cache
    def merge(a,b):
        x = list(P)
        for i,j in combinations(P,2):
            if a[i]==a[j] or b[i]==b[j]:
                t,u = x[i],x[j]
                x = [u if z==t else z for z in x]
        return canon(x)
    @cache
    def feat(a,b):
        return tuple(sum(b.count(b[j]) for j in P if a[i]==a[j]) for i in P)
    @cache
    def sizes(a):
        return tuple(a.count(a[i]) for i in P)
    perms = list(permutations(P))
    @cache
    def relabel(a,p):
        return canon(tuple(a[i] for i in p))
    seen = {}
    total = 0
    for tri in product(A, repeat=3):
        if all(len(set(sizes(a)))==1 for a in tri):
            continue
        row = list(tri)
        for a,b in combinations(tri,2):
            row.extend([canon(list(zip(a,b))),merge(a,b)])
        features = [sizes(a) for a in row]+[feat(a,b) for a in row for b in row]
        pts = sorted(zip(*features))
        key = tuple(tuple((a//gcd(a,b),b//gcd(a,b)) for a,b in zip(x,pts[0]))
                    for x in pts[1:])
        val = min(tuple(relabel(a,p) for a in tri) for p in perms)
        assert seen.setdefault(key,val) == val
        total += 1
    print("Nonuniform ordered four-letter triples and recovered orbits",total,len(seen))


def binary_products():
    # A and B label the smaller sides on each prime factor.
    # Include coincident binary partitions and powered ratios such as 4:1.
    from itertools import combinations_with_replacement
    choices = []
    for p in (3,5,7,11,13):
        for a,b in product(range(1,1+p//2),repeat=2):
            for both in range(min(a,b)+1):
                cells = ((a,b,both),(a,p-b,a-both),
                         (p-a,b,b-both),(p-a,p-b,p-a-b+both))
                assert both*p!=a*b
                choices.append(tuple(e for e in cells if e[2]))
    seen = set()
    for X,Y in combinations_with_replacement(choices,2):
        counts = {}
        for (u,v,m),(x,y,n) in product(X,Y):
            k = (u*x,v*y)
            counts[k] = counts.get(k,0)+m*n
        key = tuple(sorted(counts.items()))
        assert key not in seen
        seen.add(key)
    print("Prime binary diagrams, distinct two-factor size laws",len(choices),len(seen))


def walk(d,depth):
    # Unknowns: beta, <v,p v> for p modulo inversion excluding id, constant last
    P=list(permutations(range(d)))
    def relative(a,b):
        u=tuple(a.index(x) for x in b)
        return min(u,tuple(u.index(x) for x in range(d)))
    V=sorted(set(relative(P[0],x) for x in P))
    def entry(a,b):
        i=V.index(relative(a,b))
        return i if i else len(V)
    def insert(rows,z):
        z=list(map(Q,z))
        for i,v in rows:
            z=[a-z[i]*b for a,b in zip(z,v)]
        i=next((k for k,t in enumerate(z) if t),None)
        if i is None:
            return rows
        if i==len(V):
            return None
        return rows+[(i,[t/z[i] for t in z])]
    rows=[]
    if d==3: # sign sum of coordinate permutation matrices vanishes
        z=[0]*(len(V)+1)
        for g in P:
            z[entry(P[0],g)]+=(-1)**sum(a>b for i,a in enumerate(g) for b in g[i+1:])
        rows=insert(rows,z)
    def go(trace,R,depth):
        nonlocal checked
        if len(trace)==depth:
            return True
        for g in P:
            checked+=1
            z=[-len(trace)]+[0]*len(V)
            for x in trace:
                z[entry(x,g)]+=1
            S=insert(R,z)
            if S is None: continue
            if insert(S,[1]+[0]*(len(V)-1)+[-1])==S:
                continue
            Z=list(S)
            for i in range(1,len(V)):
                if insert(S,[int(j==i) for j in range(len(V))]+[-1])==S:
                    for h in P:
                        u=[0]*(len(V)+1)
                        u[entry(P[0],h)]+=1
                        u[entry(V[i],h)]-=1
                        Z=insert(Z,u)
                        if Z is None:break
                if Z is None:break
            if Z is None or insert(Z,[1]+[0]*(len(V)-1)+[-1])==Z:
                continue
            if go(trace+[g],Z,depth):return True
        return False
    checked=0
    assert not go([P[0]],rows,depth)
    print("Permutation walks, dimension, length and nodes checked", d,depth,checked)


if __name__ == "__main__":
    assert __debug__
    frames()
    wedges()
    paths()
    alphabet()
    binary_products()
    walk(2,3)
    walk(3,7)
