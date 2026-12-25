#!/usr/bin/env python3
"""Exact finite coefficient controls for the native CD anchored-section comparison."""
from collections import Counter, deque
from itertools import combinations, product

def words(k, alphabet):
    return ["".join(w) for w in product(alphabet, repeat=k)]

def plus(w):
    return w.count("b")

def tier(w):
    return 2 * plus(w) - len(w)

def signsum(w, coeff):
    return sum(c if x == "b" else -c for x, c in zip(w, coeff))

def flip(w, i):
    return w[:i] + ("a" if w[i] == "b" else "b") + w[i+1:]

def corr(w, c):
    return {x:v for x, v in zip("jab", {"j":(1,0,0), "a":(0,1,0),
                                      "b":(0,0,1), "g":(-2,-3,3)}[c]) if v}

def addto(row, word, coefficient):
    row[word] += coefficient
    if row[word] == 0:
        del row[word]

def synth(named):
    output = Counter()
    for word, coefficient in named.items():
        terms = {"":coefficient}
        for c in word:
            terms = {prefix+x:v*z for prefix,v in terms.items()
                     for x,z in corr(prefix,c).items()}
        for name,value in terms.items():
            addto(output,name,value)
    return dict(output)

def bareiss(a):
    sign, prior, n = 1, 1, len(a)
    for k in range(n-1):
        pivot_row = next((i for i in range(k,n) if a[i][k]), None)
        if pivot_row is None:
            return 0
        if pivot_row != k:
            a[k],a[pivot_row] = a[pivot_row],a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                z, r = divmod(pivot*a[i][j]-a[i][k]*a[k][j],prior)
                assert r == 0
                a[i][j] = z
            a[i][k] = 0
        prior = pivot
    return sign*a[-1][-1]

def forest(k, M, matched):
    vertices = set(words(k,"ab"))
    if matched is not None:
        P = {v:matched[v] for v in vertices-M}
        assert set(P.values()) <= M and len(set(P.values())) == len(P)
        return P,{v:(v not in M) for v in vertices}
    Q = deque(sorted(M))
    distance = {v:0 for v in M}
    P = {}
    while Q:
        u = Q.popleft()
        for i in range(k):
            v = flip(u,i)
            if v not in distance:
                P[v] = u
                distance[v] = distance[u]+1
                Q.append(v)
    assert set(distance) == vertices and set(P) == vertices-M
    return P,distance

def edge(u,v):
    I = [i for i,(l,r) in enumerate(zip(u,v)) if l!=r]
    assert len(I) == 1
    i, = I
    return (v[:i]+"g"+v[i+1:],v[:i]+"j"+v[i+1:],
            1 if v[i]=="b" else -1)

def section(k, M, matched=None):
    J = sorted(set(words(k,"jab"))-set(words(k,"ab")))
    P,distance = forest(k,M,matched)
    V = sorted(P,key=lambda v:(distance[v],v))
    target = J+sorted(M)+V
    source = J+sorted(M)+[edge(P[v],v)[0] for v in V]
    assert len(source)==len(set(source))==3**k
    where = {s:i for i,s in enumerate(source)}
    sections = {}
    for i,v in enumerate(target):
        x=v
        col=Counter()
        while x in P:
            g,j,sgn=edge(P[x],x)
            addto(col,g,sgn)
            addto(col,j,2*sgn)
            x=P[x]
        addto(col,x,3 if v in P else 1)
        assert synth(col)=={v:3 if v in P else 1}
        assert abs(col[source[i]])==1 and max(where[t] for t in col)==i
        sections[v]=dict(col)
    return source,target,sections

def integral_change(k,pair,full,matched):
    rows,basis,old=section(k,pair,matched)
    rows,basis,new=section(k,full,matched)
    lost=pair-full
    for v in basis:
        s=Counter(new[v])
        factor=3 if v in lost else 1
        for word,c in old[v].items():
            addto(s,word,-factor*c)
        assert synth(s)=={}
        if v not in lost:
            assert not s
            continue
        g,j,eps=edge(matched[v],v)
        assert s=={g:eps,j:2*eps,matched[v]:3,v:-3}
        assert all(s.get(other,0)==0 for other in lost if other!=v)
    return len(lost)

def depth_controls(k,M):
    forbidden=2**k-len(M)
    count=0
    for p,h in product((2,3,5,7),range(1,6)):
        modulus=p**h
        explicit_paid = len({3*x % modulus for x in range(modulus)})
        ambient=modulus**(3**k-forbidden)*explicit_paid**forbidden
        expect = p**(h*3**k-(forbidden if p==3 else 0))
        assert ambient==expect
        if p==3 and forbidden:
            assert ambient<modulus**(3**k)
        count+=1
    return count

def mod3_unit_control(k,M):
    # Literal same-physical offered roster only. All-source necessity is CD.
    span=set(M)
    for w in words(k,"jabg"):
        if "j" in w or "g" in w:
            x=w.replace("g","j")
            assert "j" in x
            span.add(x)
    assert len(span)==3**k-2**k+len(M)
    assert all(v in M or v not in span for v in words(k,"ab"))

def centered_three():
    k=4
    vertices=words(k,"ab")
    E=[]
    for q in range(3):
        W={}
        for w in vertices:
            g=signsum(w,(1,1,-1,-1))
            s=[g-8*tier(w)+8,g-1,g+8*tier(w)+8][q]
            assert abs(s)>=1
            W[w]=s>0
        E.append({w for w in W if W[w]})
    assert [len(x) for x in E]==[11,5,11]
    assert [len(l&r) for l,r in combinations(E,2)]==[3,6,3]
    assert set.intersection(*E)=={"bbaa"}
    for i in range(3):
        assert set.intersection(*(m for j,m in enumerate(E) if j!=i))-E[i]
    return k,E,None

def growing(k):
    V=words(k,"ab")
    C=["b"*q+"a"*(k-q) for q in range(k+1)]
    E=[]
    for q in range(k+1):
        x=-(2*q-k)
        lam=2*q*(q-k)+x*(2*q-k)+1
        W={}
        for v in V:
            s=signsum(v,tuple(2*i-k-1 for i in range(1,k+1)))+x*tier(v)-lam
            assert abs(s)>=1 and 8*abs(s)>3  # units 1/(8k^2) vs 3/(64k^2)
            W[v]=s>0
        actual={v for v in V if W[v]}
        assert set(V)-actual=={C[q]}
        E.append(actual)
    match=None if k==2 else {v:flip(v,k-1 if q<=k-2 else 0) for q,v in enumerate(C)}
    if match is not None:
        assert len(set(match.values()))==k+1 and not (set(match.values())&set(C))
    return k,E,match

fixtures=[centered_three()]+[growing(k) for k in range(2,8)]
cases=cols=dets=counts=rank_changes=depth=hostile=0
for k,E,matching in fixtures:
    full=set.intersection(*E)
    pairs=[l&r for l,r in combinations(E,2)]
    assert set.intersection(*pairs)==full
    for M in E+pairs+[full]:
        source,target,cols_map=section(k,M,matching)
        cols+=len(target)
        cases+=1
        if k<=4:
            coeff=[[cols_map[v].get(w,0) for v in target] for w in source]
            assert abs(bareiss(coeff))==1
            dets+=1
        depth+=depth_controls(k,M)
        if k<=5:
            mod3_unit_control(k,M)
            hostile+=2**k-len(M)
    if matching is not None:
        for p in pairs:
            s=integral_change(k,p,full,matching)
            assert s==k-1
            assert (3**s)*(3**(2**k-len(p)))==3**(2**k-len(full))
            counts+=1
            rank_changes+=s
print(f"{len(fixtures)} actual mask fixtures and {cases} exact native coefficient sections passed")
print(f"{cols} ordinary basis lifts, {dets} independent Bareiss unit determinants")
print(f"{depth} absolute prime/depth caps and {hostile} literal forbidden-unit controls")
print(f"{counts} exact prescribed pair changes, {rank_changes} primitive changed source directions")
