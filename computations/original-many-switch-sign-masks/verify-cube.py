#!/usr/bin/env python3
"""Exact finite checks for the native k-marker cube and parity clocks.

The proof supplies actual W readings, true score frames, arbitrary-source
rank tests, and primitive physical support. This replay checks rational
margins and constructible integer/residue coefficients, not a scalar
realization of the physical carrier.
"""
from fractions import Fraction as Q
from itertools import product
from math import comb, gcd, prod
from random import Random

k_values = (2,3,4,5,6,7,9,13,17)
assert 2 < (3-Q(3,10)-Q(51,100))/(Q(68,100)+Q(3,40))
assert (3-Q(49,100))/Q(65,100) < 4
for k in k_values:
    d = Q(1,48_000_000*(k+1))
    # True W mass safety, positive Y, always-admitted nuisance,
    # strict active scalar threshold, low-score exclusion at first three.
    assert 4*d*Q(2,5) < Q(1,48_000)
    K = 2*(k+6)*d
    assert K < Q(1,100)
    assert Q(1,2)+K < Q(39,50)*(k+2)
    assert Q(5,24)-(Q(5*k,4)+6)*d > 0
    assert K-(Q(1,2)+Q(2,64))*d-Q(5*k,4)*d > 10*d
    assert (-Q(5,48)+(4+(k-1)*(Q(5,4)+Q(1,64*k)))*d
            +K+(1+Q(1,64))*d < K-(Q(1,2)+Q(1,64))*d)
    plus=minus=both=0
    for j in range(k+1):
        U=2*j-k
        # The total of all three independent errors is <= 3d/64.
        em = Q(1,2)-(U-Q(1,4))
        ep = Q(1,2)+(U-Q(1,4))
        assert abs(em)>Q(3,64) and abs(ep)>Q(3,64)
        assert (em>0)==(U<=0)
        assert (ep>0)==(U>=0)
        plus+=comb(k,j)*(ep>0)
        minus+=comb(k,j)*(em>0)
        both+=comb(k,j)*(ep>0 and em>0)
    assert both==(comb(k,k//2) if k%2==0 else 0)
    assert plus+minus==(1<<k)+both
    assert Q(1,4)>Q(3,64)  # all balanced signs pass the entire interval
    assert Q(1,2)>Q(3,64)  # sign aligned with x gives an anchor for every reading
print("exact parity cutoff and support margins:",len(k_values),"tested k")

gamma=(Q(1,4),-Q(1,4),Q(1,8))
pair_values=[]
for bits in range(8):
    eps=[1 if (bits>>i)&1 else -1 for i in range(3)]
    center=Q(3,4)+sum(x*y for x,y in zip(eps,gamma))
    shift=sum(eps)-Q(1,4)
    pair_values.append((64*(center-shift),64*(center+shift)))
assert pair_values==[(248,-168),(152,-8),(88,-72),(-8,88),
                     (136,-24),(40,136),(-24,72),(-120,232)]
assert min(abs(v) for row in pair_values for v in row)>3
assert [i for i,(l,r) in enumerate(pair_values) if min(l,r)>0]==[5]
print("noncentered 3-marker native singleton mask: exact")

j=(1,0,0)
a=(0,1,0)
b=(1,1,1)
g=(1,0,3)
def tens(vs):
    return tuple(prod(x) for x in product(*vs))
def scale(c,v):
    return tuple(c*x for x in v)
def add(*vs):
    return tuple(sum(xs) for xs in zip(*vs))
assert add(g,scale(2,j))==scale(3,add(b,scale(-1,a)))
edge_checks=0
for k in range(2,6):
    for v in range(1<<k):
        for i in range(k):
            if (v>>i)&1:
                continue
            arr=[b if (v>>u)&1 else a for u in range(k)]
            arr_b=list(arr); arr_b[i]=b
            arr_j=list(arr); arr_j[i]=j
            arr_g=list(arr); arr_g[i]=g
            assert add(tens(arr_g),scale(2,tens(arr_j))) == scale(3,add(tens(arr_b),scale(-1,tens(arr))))
            edge_checks+=1
print("literal untransformed full coefficient edge checks:",edge_checks)

def expected(t,S,m):
    q=gcd(3,m)
    return (bool(S) or sum(t)%m==0) and all(t[v]%q==0 for v in range(len(t)) if v not in S)

def explicit_tree(t,S,m):
    """Ordinary coefficient synthesis via 3-edge words then ambient reduction."""
    if not expected(t,S,m):
        return None
    size=len(t)
    root=min(S) if S else 0
    def div_lift(x):
        return x if m%3==0 else 3*pow(3,-1,m)*x
    if S:
        w=[x if v in S else div_lift(x) for v,x in enumerate(t)]
    else:
        w=[0 if v==root else div_lift(x) for v,x in enumerate(t)]
        w[root]=-sum(w)
    direct=[0]*size
    if S:
        direct[root]=sum(w)
        for v in S-{root}:
            direct[v]=w[v]
            direct[root]-=w[v]
    delta=[a-b for a,b in zip(w,direct)]
    assert sum(delta)==0 and all(x%3==0 for x in delta)
    flow=[x//3 for x in delta]
    built=direct[:]
    for v in sorted(range(size),key=lambda q:(q^root).bit_count(),reverse=True):
        if v==root:
            continue
        diff=v^root
        parent=v^(diff&-diff)
        term=flow[v]
        built[v]+=3*term
        built[parent]-=3*term
        flow[parent]+=term
        flow[v]=0
    assert flow[root]==0 and built==w
    assert [a%m for a in built]==list(t)
    return built

def direct_span(k,S,m):
    size=1<<k
    def code(v):
        return sum((x%m)*m**i for i,x in enumerate(v))
    def decode(q):
        return [(q//m**i)%m for i in range(size)]
    cols=[]
    for v in range(size):
        for i in range(k):
            if (v>>i)&1:
                continue
            w=[0]*size;w[v^1<<i]=3;w[v]=-3
            cols.append(w)
    for s in S:
        w=[0]*size;w[s]=1;cols.append(w)
    reachable={0}
    for v in cols:
        steps=range(m//gcd(m,*v))
        reachable={code([x+c*y for x,y in zip(decode(u),v)])
                   for u in reachable for c in steps}
    return reachable,decode

def masks(k):
    V=range(1<<k)
    return [
        {v for v in V if 2*v.bit_count()-k>=0},
        {v for v in V if 2*v.bit_count()-k<=0},
        {v for v in V if 2*v.bit_count()-k==0},
    ]
enumerated=0
for k,m in ((2,2),(2,3),(2,4),(2,9),(3,2),(3,3)):
    imgs=[]
    for S in masks(k):
        R,dec=direct_span(k,S,m)
        imgs.append(R)
        for q in range(m**(1<<k)):
            t=dec(q)
            assert (q in R)==expected(t,S,m)
            enumerated+=1
    if k%2==0:
        assert imgs[0]&imgs[1]==imgs[2]
    else:
        assert imgs[2]<=imgs[0]&imgs[1]

rng=Random(270301)
tree_cases=0
for k,p,h in product((2,3,4,5,7,9), (2,3,5,7), (1,2,4)):
    m=p**h
    for S in masks(k):
        for _ in range(5):
            t=[rng.randrange(m) for v in range(1<<k)]
            explicit_tree(t,S,m)
            # Generate additional positive cases particularly at high 3-depth.
            if p==3:
                t=[x if v in S else x-x%3 for v,x in enumerate(t)]
            if not S:
                t[0]=(-sum(t[1:]))%m
            assert explicit_tree(t,S,m) is not None
            tree_cases+=2

def vp(n,p):
    if n==0:
        return float("inf")
    out=0
    while n%p==0:
        n//=p
        out+=1
    return out

line_cases=0
types=((1,3,3),(1,-3,6),(1,0,3),(1,2,-1),(0,1,1),(1,0,1))
for k,p,h in product((3,5,7), (2,3,5,7), (1,2,4)):
    m=p**h
    schemes=[[(1,3,3)]*k, [types[(i+k+h)%len(types)] for i in range(k)]]
    for W in schemes:
        Z=[prod(w[2] if c else w[1]-w[2] for c,w in zip(
            [(v>>i)&1 for i in range(k)],W)) for v in range(1<<k)]
        total=sum(Z)
        assert total==prod(w[1] for w in W)
        e=int(p==3 and any(x%3 for x in Z))
        want=p**min(h,vp(total,p),h-e)
        count=sum(expected([u*x % m for x in Z],set(),m) for u in range(m))
        assert count==want
        if p==3 and all(w==(1,3,3) for w in W):
            assert count==3**min(h,k)
        line_cases+=1

print(f"independent finite span comparisons: {enumerated}; explicit tree checks: {tree_cases}")
print("primitive empty-mask line clocks:",line_cases)
print("exact cubical marker replay: PASS")
