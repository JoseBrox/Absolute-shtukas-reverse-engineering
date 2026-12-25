#!/usr/bin/env python3
"""Exact DA algebra controls in split integral fixtures; not measurements of W."""
from itertools import product, combinations

n=7
e=lambda i:tuple(int(j==i) for j in range(n))
zero=e(-1)
add=lambda x,y:tuple(a+b for a,b in zip(x,y))
sub=lambda x,y:tuple(a-b for a,b in zip(x,y))
scale=lambda a,x:tuple(a*b for b in x)
P=lambda k,v:tuple(a if i<k else 0 for i,a in enumerate(v))
labels={0:(1,6),1:(2,5),2:(0,6)}
sets=tuple(frozenset(s) for i in range(1,4) for s in combinations(labels,i))
get=lambda L:(max(labels[i][0] for i in L),min(labels[i][1] for i in L))
def reduce(v,m):return tuple(x%m for x in v)
def cut(L,B,E,m):
    r,t=get(L)
    E1=add(P(t,E),P(r,B))
    return reduce(sub(add(B,E),E1),m),reduce(E1,m)
def H(L,w):
    r,t=get(L)
    return sub(P(t,w),P(r,w))
def rows(x):
    A,B,C,D,E,F=x
    return (add(add(A,B),add(C,E)),add(add(scale(2,A),C),D),add(add(C,scale(3,E)),F))
def rawrows(x,m):return tuple(reduce(v,m) for v in rows(x))

# Terminal true pair differs from earlier by eta=e5+e0+e4.
eta=add(add(e(5),e(0)),e(4))
def rho(k,v):
    # k in {5,6}; for 5 the late complement uses eta and e6.
    return sub(P(5,v),scale(v[5],add(e(0),e(4)))) if k==5 else P(6,v)
def forced(y,a,u,t,m):
    y1,y2,y3=y; W=rho(t,y3)
    A=P(a,add(add(scale(-3,y1),scale(2,y2)),W))
    C=sub(P(u,y2),scale(2,A));D=sub(y2,P(u,y2));F=sub(y3,W)
    pE=sub(W,C);pB=sub(scale(3,sub(sub(y1,A),C)),pE)
    return tuple(reduce(q,m) for q in (A,C,D,F,pB,pE))
def admits(x,a,u,t,m):
    A,B,C,D,E,F=x
    return all(not any(reduce(w,m)) for w in
        (sub(A,P(a,A)),P(a,B),sub(C,P(u,C)),P(u,D),sub(E,P(t,E)),rho(t,F)))

operations=6*4
composition=corridor=first3=later=0
for p,h in product((2,3,5,7),range(1,7)):
    m=p**h
    a0=tuple(i*i-2*i for i in range(n))
    b0=tuple(3*i*i-20 for i in range(n))
    d=scale(p**(h-1),tuple((-1)**i*(i+1) for i in range(n)))
    for L,M,N in product(sets,repeat=3):
        q0=(a0,b0); s1=cut(L,*cut(M,*cut(N,*q0,m),m),m)
        assert s1==cut(L|M|N,*q0,m)==cut(N,*cut(L,*cut(M,*q0,m),m),m)
        composition+=1
    for L,M in product(sets,repeat=2):
        s1=cut(L,a0,b0,m)
        s2=cut(L,sub(a0,d),add(b0,d),m)
        assert reduce(sub(s2[1],s1[1]),m)==reduce(H(L,d),m)
        assert reduce(H(L|M,H(L,d)),m)==reduce(H(L|M,d),m)
        corridor+=1
    q=p**(h-1)
    high=(zero,zero,zero,zero,scale(q,eta),zero)
    low=tuple(scale(q,v) for v in (scale(-3,e(0)),sub(eta,e(0)),scale(6,e(0)),zero,scale(-2,e(0)),scale(3,eta)))
    y=rawrows(high,m)
    assert rawrows(low,m)==y and admits(high,1,3,6,m) and admits(low,2,4,5,m)
    hi,lo=forced(y,1,3,6,m),forced(y,2,4,5,m)
    if p==3:
        assert hi==lo
        b1,e1=cut(frozenset([1]),high[1],high[4],m)
        repaired=(high[0],b1,high[2],high[3],e1,high[5])
        assert admits(repaired,1,3,6,m) and admits(repaired,2,4,5,m)
        assert admits(low,1,3,6,m) and rawrows(repaired,m)==y
        diff=reduce(sub(repaired[4],low[4]),m)
        assert diff==scale(q,e(4)) and any(diff)
        assert reduce(scale(3,diff),m)==zero
        assert reduce(diff,m//3)==zero
        first3+=1
    else:
        assert hi!=lo
        later+=1
print(f"{composition} exact paid-retraction order tests; {corridor} corridor/transition projections.")
print(f"{first3} admissible nonzero last-digit reference changes at 3; {later} detectable paid-output differences away from 3.")
print("Controls use exact integral coefficient and split-frame fixtures, not a reconstruction of actual W rank.")
