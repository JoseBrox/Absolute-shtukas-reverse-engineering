"""Exact copy graphs and local/physical membership on the placed atlas."""
from collections import defaultdict
from itertools import permutations, product
from math import gcd

ID = tuple(range(4))
V = list(permutations(ID))
W6 = (3,5,6,9,10,12)
E = ({6,9},{3,12},{5,10})
M = ('01|23','02|13','03|12')
K = list(product((4,5), W6))
index = {v:i for i,v in enumerate(K)}
weights = (5,4,4,5)


def word(p,a):
    return sum(((a>>(3-j))&1)<<(3-p[j]) for j in ID)


def matching(p):
    return M.index('|'.join(sorted(''.join(map(str,sorted(q))) for q in (p[:2],p[2:]))))


W = {p:tuple(word(p,a) for a in (5,6,9,10)) for p in V}
edges = []
for p,a in product(V,repeat=2):
    j,q = matching(p),tuple(a[b] for b in p)
    if matching(q)!=(j+1)%3 or {word(a,b) for b in E[j]}!=E[j]:
        continue
    ix = tuple(i for i,b in enumerate(W[p]) if b in E[j])
    assert ix==tuple(i for i,b in enumerate(W[q]) if b in E[j]) and ix in ((0,3),(1,2))
    edges.append((p,q,a,j,weights[ix[0]],any(word(a,b)!=b for b in E[j])))
assert len(edges)==96 and sum(f for *_,f in edges)==48


def readkey(p,b,r):
    j = 2*(W[p].index(b)//2)+r
    return weights[j],W[p][j]


def eqs(r, ms=(4,5), mode='literal', arrows=edges):
    out = []
    for p,q,a,j,m,flip in arrows:
        if m not in ms or (mode=='pointwise' and flip):
            continue
        for b in E[j]:
            out.append((readkey(p,b,r),readkey(q,word(a,b) if mode=='transport' else b,r)))
    return out


def parts(ee):
    D = {k:k for k in K}
    def root(v):
        while D[v]!=v:
            v=D[v]
        return v
    for a,b in ee:
        D[root(a)]=root(b)
    P = defaultdict(set)
    for k in K:
        P[root(k)].add(k)
    return {frozenset(s) for s in P.values()}


C = {frozenset(K)}
twos = {frozenset((m,b) for b in W6) for m in (4,5)}
rev = [e for e in edges if e[0]==(0,1,2,3) and e[1]==(1,3,0,2)]
assert len(rev)==1 and rev[0][-1]
for r in (0,1):
    for m in (4,5):
        assert parts(eqs(r,[m]))==C
        expected={frozenset((9-m,b) for b in W6)}|{frozenset([(m,b)]) for b in W6}
        assert parts(eqs(r,[m],mode='pointwise'))==expected
    assert parts(eqs(r,mode='pointwise'))==twos
    assert parts(eqs(r,mode='transport'))==twos
    assert parts(eqs(r,mode='pointwise')+eqs(r,arrows=rev))==C


def masks(m,n):
    return [gcd(n,6**max(0,(m-j+6)//7)) for j in range(7)]


def length(cols,p,h):
    n=p**h
    A=[list(g) for g in cols]
    def val(x):
        if not x:
            return h
        i=0
        while x%p==0:
            x//=p
            i+=1
        return i
    out=0
    while A and A[0]:
        v,r,c=min((val(x),i,l) for i,col in enumerate(A) for l,x in enumerate(col))
        if v==h:
            break
        d=p**v
        u=pow(A[r][c]//d,-1,n)
        z=[u*x%n for x in A.pop(r)]
        A=[[(x-(col[c]//d)*y)%n for l,(x,y) in enumerate(zip(col,z)) if l!=c] for col in A]
        out+=h-v
    return out


def gen(pairs,n):
    d=dict(pairs)
    return tuple(d.get(k,0)%n for k in K)


def generators(I4,I5,I7,J4,J5,n,enlarge):
    cols=[gen([((m,a),I4 if m==4 else I5),((m,b),-(I4 if m==4 else I5))],n)
          for m,P in product((4,5),E) for a,b in [sorted(P)]]
    cols.append(gen([((m,max(P)),I7) for m,P in product((4,5),E)],n))
    if enlarge:
        cols.extend(gen([((m,max(P)),J4 if m==4 else J5)],n)
                    for m,P in product((4,5),E) if (m,P)!=(5,E[-1]))
    return cols


def local(col,I5,I7,n,r):
    out=[]
    for p in V:
        x,y=(col[index[(weights[j],W[p][j])]] for j in (r,2+r))
        short=y if r==0 else x
        out.extend(((n//I5)*short%n,(n//I7)*(x+y)%n))
    return out


for p,h in product((2,3,5,7),range(1,5)):
    n=p**h
    I={m:masks(m,n) for m in (4,5,7,8,10,11,12)}
    J={m:[gcd(n,gcd(2*x,y)) for x,y in zip(I[2*m],I[m+7])] for m in (4,5)}
    log=lambda x:next(e for e in range(h+1) if p**e==n//x)
    for j in range(7):
        a,b,c=(I[m][j] for m in (4,5,7))
        u,v=(J[m][j] for m in (4,5))
        D=gcd(c,3*b)
        for enlarge in (False,True):
            cols=generators(a,b,c,u,v,n,enlarge)
            source=length(cols,p,h)
            extra=(3*log(u)+2*log(v)) if enlarge else 0
            assert source==3*log(a)+3*log(b)+log(c)+extra
            for r in (0,1):
                local_image=length([local(col,b,c,n,r) for col in cols],p,h)
                assert source-local_image==log(D)+6*log(c)+extra
                for ms in ((4,),(5,),(4,5)):
                    ee=eqs(r,ms)
                    DD=[[(col[index[x]]-col[index[y]])%n for x,y in ee] for col in cols]
                    assert source-length(DD,p,h)==log(D)
print('96 actual overlaps, both read graphs and all 112 finite monic lanes checked')
