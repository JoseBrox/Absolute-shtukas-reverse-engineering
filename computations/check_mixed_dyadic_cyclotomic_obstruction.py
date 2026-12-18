#!/usr/bin/env python3
"""Pure cyclotomic sign population, with genuinely mixed dyadic base constraints."""
from itertools import product
from collections import deque

def all_subspaces(n):
    seen={frozenset([0])}
    pending=deque(seen)
    while pending:
        K=pending.popleft()
        yield K
        for u in range(1<<n):
            if u not in K:
                L=K|frozenset(u^v for v in K)
                if L not in seen:
                    seen.add(L)
                    pending.append(L)

def odd_range(q,p):
    a,r=divmod(q,p-1)
    h=(p-1)//2
    return a*h+max(0,r-h),a*h+min(r,h)

def good_dyadic_targets(q,U):
    base=q//len(U); high=(q+len(U)-1)//len(U)
    opts=list(product(range(base,high+1),repeat=len(U)))
    parent=tuple(sorted(set(u%2 for u in U)))
    for opts0 in opts:
        if sum(opts0)!=q:
            continue
        vec=tuple(sum(c for c,u in zip(opts0,U) if u%2==x) for x in parent)
        if max(vec)-min(vec)<=1:
            yield opts0

def feasible(K,primes,q,m):
    odd_count=len(primes)
    U=tuple(sorted(set(v%4 for v in K)))
    targets=tuple(good_dyadic_targets(q,U))
    assert targets
    active=[j for j in range(odd_count) if any(v&(1<<(2+j)) for v in K)]
    low,high=zip(*(odd_range(q,primes[j]) for j in active)) if active else ((),())
    high=tuple(x+m-q for x in high)
    patterns=set(tuple((v>>(2+j))&1 for j in active)+
                 tuple(int(v%4==u) for u in U) for v in K)
    state={tuple(0 for _ in range(len(U)+len(active)))}
    for i in range(1,m+1):
        new=set()
        for old in state:
            for v in patterns:
                g=tuple(a+b for a,b in zip(old,v))
                if not all(l-(m-i)<=j<=h for l,j,h in zip(low,g,high)):
                    continue
                have=g[len(active):]
                if any(sum(max(0,n-b) for n,b in zip(need,have))<=m-i for need in targets):
                    new.add(g)
        state=new
    return len(state)>0

if __name__=="__main__":
    primes_all=(3,5,7,11)
    checks=0
    for q in range(1,6):
        primes=tuple(p for p in primes_all if p<=2*q-1)
        for K in all_subspaces(2+len(primes)):
            assert feasible(K,primes,q,q),(q,primes,K)
            checks+=1
    # base E=Q(sqrt(-6),sqrt(14)): s3=xi2, s7=xi1+xi2.
    K=frozenset(s+4*(s//2)+8*((s%2)^(s//2)) for s in range(4))
    assert not feasible(K,(3,7),6,6)
    assert feasible(K,(3,7),6,7)
    print(f"{checks} exhaustive configurations below six rows; sharp 6-to-7 obstruction verified")
