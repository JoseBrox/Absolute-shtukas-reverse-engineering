#!/usr/bin/env python3
"""Independent finite flag, anchored floor, and carried credit controls."""
from fractions import Fraction as Q
from itertools import product


def add(A,B,q):
    return {tuple((x+y)%q for x,y in zip(a,b)) for a,b in product(A,B)}


def span(q, n, gens):
    S = {(0,)*n}
    for v in gens:
        S = add(S, {tuple(s*x%q for x in v) for s in range(q)}, q)
    return S


nz = ng = nr = nf = nn = 0
for q, seed in product((2,3,4,8,9),range(20)):
    B = set(product(range(q),repeat=3))
    P = [{v for v in B if not any(v[i:])} for i in range(4)]
    cols = [((seed+i*i)%q,(seed*i+2)%q,(seed+3*i)%q)
            for i in range(4)]
    N = [span(q,3,cols[i:]) for i in range(3)]
    direct = B.copy()
    for i in range(3):
        direct &= add(N[i],P[i],q)
    summands = [N[i]&P[i+1] for i in range(3)]
    running = {(0,0,0)}
    for i, S in enumerate(summands):
        after = add(running,S,q)
        assert running&S==N[i]&P[i]
        assert direct&P[i+1]==after
        assert len(after)*len(N[i]&P[i])==len(running)*len(S)
        assert len(S)//len(N[i]&P[i])==len({v[i] for v in S})
        running=after
        nz += 1
    assert running == direct

for n,t,theta in ((n,t,u) for n in range(9,34) for t in range(1,(n+1)//2)
                  for u in (-Q(1,65536),Q(0),Q(1,65536))):
    a=[-Q(3,2)+Q(i,10*n)-theta for i in range(n+1)]
    b=[Q(3,2)+Q(i,10*n)+theta for i in range(n+1)]
    k=n-t+1
    assert a[n]<b[n-t] and a[t]<b[0]
    for i in range(t):
        assert a[i]<a[i+1]<=a[t]<b[i]
    for i in range(k,n):
        assert a[k]<=a[i]<a[i+1]<=a[n]<b[n-t]<b[i]
    assert (a[k]==a[n]) == (t==1)
    ng += 1

for p,j,a,c,d,L,R,twist in product((2,3),(1,2),range(3),range(2),
                                   (2,3),range(3),range(3),(0,1)):
    # Exact periodic test of integer lifts, not cancellation in a raw kernel:
    # ordinary K=Z², b=p^a(s+twist*t), u=p^c(s+twist*t)+p^d*t.
    # Since p^L,p^R divide p^d, the true anchor neutral is admissible.
    m=p**3
    q=p**j
    records=[(p**a*(s+twist*t)%q,
              (p**c*(s+twist*t)+p**d*t)%m)
             for s,t in product(range(m),repeat=2)]
    old_b={b for b,u in records if u%p**L==0}
    cross_b={b for b,u in records if u%p**R==0}
    I={u for b,u in records}
    E={u for b,u in records if b==0}
    v={u for u in I if u%p**L==0}
    w={u for u in I if u%p**R==0}
    for A,B,X,Y in ((old_b,cross_b,v,w),(cross_b,old_b,w,v)):
        den=X&{(y+e)%m for y,e in product(Y,E)}
        assert len(A)*len(den)==len(A&B)*len(X)
        nr += 1

for p,j,d,a in product((2,3),(1,2),range(3),range(5)):
    q=p**j
    h=p**(j+d)
    U=span(h,2,[(1,p**a)])
    P={v for v in U if v[1]==0}
    low={(s%q,t%q) for s,t in U}
    lowP={(s%q,t%q) for s,t in P}
    low_inter={v for v in low if v[1]==0}
    floor={t for s,t in U if t%q==0}
    strict_floor={t for s,t in U if s%q==t%q==0}
    assert len(low_inter)*len(strict_floor)==len(lowP)*len(floor)
    nf += 1

for q,a,b,c,d in product((4,8,9),range(3),range(3),range(3),range(3)):
    p=3 if q==9 else 2
    V=span(q,2,[(p**a,0),(0,p**b)])
    W=span(q,2,[(p**c,0),(0,p**d)])
    Z=span(q,2,[(1,1)])
    U=add(V,W,q)
    for G in (V,W):
        assert len(add(U,Z,q))*len(G)*len(U&Z)==(
          len(add(G,Z,q))*len(U)*len(G&Z))
    nn += 1

print(f'Actual half-cut ordering controls: {ng}; independent finite two-flag prefix layers: {nz}.')
print(f'Anchor observation floors: {nr}; carried prefix floors: {nf}; coupled credits: {nn}.')
print('These controls do not evaluate native strip ranks or a uniform weighted EX price.')
