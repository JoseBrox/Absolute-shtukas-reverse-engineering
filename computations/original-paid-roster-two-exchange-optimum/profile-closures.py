"""Solver-free native closing certificates for original pair budget 44.

Call verify(rows, profiles, N, compulsory, base, V, old) after the earlier
literal AP28F/FO source replay. V[(i,s)] is the original relative offer,
with only the literal choices at the three clipped names. No solver.
"""
from collections import Counter

def span(rows, p):
    piv = {}
    for raw in rows:
        a = [x % p for x in raw]
        for j, b in sorted(piv.items()):
            w = a[j]
            if w:
                a = [(x - w*y) % p for x,y in zip(a,b)]
        j = next((j for j,x in enumerate(a) if x),None)
        if j is not None:
            k = pow(a[j],-1,p)
            piv[j] = [k*x % p for x in a]
    return piv

def capacities(V, old, permitted, X, p):
    return tuple(len(span((V[i,s] for i in X if (i,s) in V
                           and (i in permitted or s in old[i])),p))
                 for s in (0,1))

def inverse(rows,p):
    A = [[v%p for v in x]+[int(i==j) for j in range(64)] for i,x in enumerate(rows)]
    assert len(A)==64
    for j in reversed(range(64)):
        k = next(i for i in range(j,-1,-1) if A[i][j])
        A[k],A[j] = A[j],A[k]
        r = [v*pow(A[j][j],-1,p)%p for v in A[j]]
        for k,b in enumerate(A):
            if k!=j and b[j]:
                A[k] = [(x-b[j]*y)%p for x,y in zip(b,r)]
        A[j] = r
    return tuple(zip(*(a[64:] for a in A)))

def verified_weighted_menu(p, N, compulsory, permitted, selector, dual, V, old, bound):
    v = dict(zip(N,dual,strict=True))
    pick = dict(zip(N,map(int,selector),strict=True))
    assert set(pick.items()) <= V.keys()
    assert all(i in permitted or s in old[i] for i,s in pick.items())
    cost = lambda i,s: int(i in compulsory or s not in old[i])
    w = {(i,s):cost(i,s)+v[i] for i,s in V
         if i in permitted or s in old[i]}
    a,b = min(w.values()), max(w.values())
    r = tuple(tuple(len(span((V[i,s] for i in N if (i,s) in w and w[i,s]<=t),p))
                    for t in range(a,b)) for s in (0,1))
    assert len(N)*b-sum(v.values())-sum(map(sum,r))==bound
    assert sum(cost(i,s) for i,s in pick.items())==bound
    selected={s:[i for i in N if pick[i]==s]for s in (0,1)}
    assert all(len(selected[s])==len(span((V[i,s]for i in selected[s]),p))==64 for s in (0,1))
    if bound > 44:
        return None
    assert bound == 44
    Inv={s:inverse([V[i,s] for i in selected[s]],p)for s in (0,1)}
    tight={}
    for i,s in w:
        coord=[sum(a*b for a,b in zip(V[i,s],row))%p for row in Inv[s]]
        targets=[j for j,c in zip(selected[s],coord,strict=True) if c]
        assert targets and all(w[i,s]>=w[j,s] for j in targets)
        tight[i,s]={j for j in targets if w[i,s]==w[j,s]}
    G={i:set().union(*(tight.get((i,s),set())for s in (0,1)))for i in N}
    reaches={}
    for i in N:
        reached={i}; todo=[i]
        while todo:
            for j in G[todo.pop()]-reached:
                reached.add(j);todo.append(j)
        reaches[i]=reached
    smaller=set(compulsory)
    for i in permitted-compulsory:
        if any(s not in old[i] and any(i in reaches[j] for j in tight.get((i,s),()))
               for s in (0,1)):
            smaller.add(i)
    return smaller

def decode(rows,N):
    assert len(N)==128 and tuple(sorted(N))==tuple(N)
    def names(s):
        b=int(s,16)
        assert 0<=b<2**128
        return [i for k,i in enumerate(N) if (b>>k)&1]
    for P,k,*args in rows:
        if k=="FORCE":
            p,d,X,prev,i=args
            yield [P,k,p,d,names(X),names(prev),i]
        elif k=="HALL":
            p,d,X,prev,M=args
            yield [P,k,p,d,names(X),names(prev),names(M)]
        else:
            assert k in ("WEIGHT","TIGHT")
            p,w,S,u,prev,M,*tail=args
            assert len(u)==128
            yield [P,k,p,w,format(int(S,16),"0128b"),[-int(x)for x in u],
                   names(prev),names(M),*[names(x)for x in tail]]

def verify(rows, profiles, N, compulsory, base, V, old):
    """Check selected closure profiles; additional rows may be supplied."""
    table = {}
    for P,k,*args in decode(rows,N):
        assert tuple(sorted(set(P)))==tuple(P)
        table.setdefault(tuple(P),[]).append((k,args))
    stats=Counter()
    for P in sorted(map(tuple,profiles)):
        assert P in table
        permitted=set(compulsory)|set(base)|set(P)
        hard=set(compulsory)
        ended=False
        for kind,args in table[P]:
            assert not ended
            stats[kind]+=1
            if kind=="FORCE":
                p,d,X,prev,i=args
                assert p in (3,11)
                assert permitted==set(prev) and i in permitted-hard
                assert len(X)==len(set(X)) and set(X)<=set(N)
                r=capacities(V,old,permitted-{i},X,p)
                assert 0<d==len(X)-sum(r)
                hard.add(i)
            elif kind in ("WEIGHT","TIGHT"):
                p,w,S,u,prev,M,*tail=args
                assert p==2221 and permitted==set(prev) and hard==set(M)
                c=verified_weighted_menu(p,N,hard,permitted,S,u,V,old,w)
                if kind=="WEIGHT":
                    assert w>=45 and c is None and not tail
                    ended=True
                else:
                    assert w==44 and len(tail)==1 and c==set(tail[0])<permitted
                    permitted=c
            else:
                assert kind=="HALL"
                p,d,X,prev,M=args
                assert p in (3,11)
                assert permitted==set(prev) and hard==set(M)
                assert len(X)==len(set(X)) and set(X)<=set(N)
                r=capacities(V,old,permitted,X,p)
                assert 0<d==len(X)-sum(r)
                ended=True
        assert ended
    return dict(sorted(stats.items()))
