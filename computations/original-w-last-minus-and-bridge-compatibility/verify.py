#!/usr/bin/env python3
"""FX exact quotient controls, not finite realizations of physical W."""
from fractions import Fraction as Q
from itertools import product

SIGN = (
    (1, 2, 0), (1, 0, 0), (1, 1, 1),
    (0, 1, 0), (1, 0, 3), (0, 0, 1),
)
GEOMETRY = [
    ((1,0,0),(0,1,1)),  # bridge can have a paid digit
    ((0,0,0),(0,1,1)),  # hostile neutral kills entire collar class
    ((1,1,1),(0,1,1)),  # a nonzero T' correction preserves overlap
    ((1,2,-1),(2,0,0)), # nontrivial K' and non-3 arithmetic
]

def run(q, graph, bridge):
    def v(terms):
        return tuple(terms.get(i,0)%q for i in range(8))
    def add(u,w): return tuple((a+b)%q for a,b in zip(u,w))
    def mul(c,u): return tuple(c*a%q for a in u)
    def sub(u,w): return add(u,mul(-1,w))
    def read(w,S): return tuple(w[i] for i in S)
    def filt(w,S): return v({i:w[i] for i in S})
    zero=v({}); p=v({4:1}); w=v({7:1})
    A=(0,1); Ap=(1,) if bridge else (1,2)
    O=(1,); B=(0,); H=tuple(sorted(set(A+Ap)))
    xg=v({**dict(enumerate(graph[0])),5:1})
    yg=v({**dict(enumerate(graph[1])),6:1})
    T=[add(mul(a,xg),mul(b,yg)) for a,b in product(range(q),repeat=2)]
    Tp=[mul(b,yg) for b in range(q)]
    PT={mul(3,z) for z in T}; PTp={mul(3,z) for z in Tp}
    D={z for z in PT if read(z,O)==(0,)}
    K={z for z in PT if read(z,A)==(0,0)}
    Kp={z for z in PTp if read(z,Ap)==(0,)*len(Ap)}
    J=lambda z:z[5] # original terminal coefficient, preserved by graph change
    assert {z for z in D if read(z,B)==(0,)}==K
    if bridge:
        assert {z for z in D if J(z)==0}==Kp
    neutral={add(k,l) for k,l in product(K,Kp)}
    assert neutral<=D and len(D)%len(neutral)==0
    size=len(D)//len(neutral)
    DB={z[0] for z in D}; KB={z[0] for z in Kp}
    assert len(DB)==size*len(KB)
    if bridge:
        assert len({J(z) for z in D})==size*len({J(z) for z in K})
    def rep(z): return min(add(z,k) for k in neutral)
    def fibers(src,P):
        out={}
        for z in src:
            key=read(mul(3,z),P); F=sub(w,mul(3,z))
            out.setdefault(key,{})[F]=z
        return out
    FA=fibers(T,A); FB=fibers(Tp,Ap); FS=fibers(Tp,H)
    def check_tuple(x,z,b,F):
        t=filt(sub(z,x),tuple(range(b)))
        aslots=(mul(3,t),sub(sub(x,z),filt(sub(x,z),tuple(range(b)))),
                mul(-6,t),p,add(z,mul(2,t)),F)
        rows=[zero,zero,zero]
        for c,amp in zip(SIGN,aslots):
            rows=[add(row,mul(ci,amp)) for row,ci in zip(rows,c)]
        assert tuple(rows)==(x,p,w)
    seen=set(); total=0
    for tup in product(range(q),repeat=len(H)):
        x=v(dict(zip(H,tup))); a=read(mul(3,x),A); b=read(mul(3,x),Ap)
        intersect=FA.get(a,{}).keys() & FB.get(b,{}).keys()
        assert intersect==FS.get(read(mul(3,x),H),{}).keys()
        if a not in FA or b not in FB: continue
        total+=1
        fa,za=min(FA[a].items()); fb,zb=min(FB[b].items())
        check_tuple(x,za,2,fa); check_tuple(x,zb,2 if bridge else 3,fb)
        d=sub(fa,fb); assert d in D
        cls=rep(d); assert (cls==rep(zero))==bool(intersect); seen.add(cls)
        # One arbitrary representative realizes the whole affine fibers.
        assert {sub(F,fa) for F in FA[a]}==K
        assert {sub(F,fb) for F in FB[b]}==Kp
    assert len(seen)==size
    if q==3: assert size==1
    return size,total

for bridge in (True,False):
    shapes=0; checked=0; totals=[]
    for q in ((2,3,4,5,7,9,27) if bridge else (2,3,4,5,7,9)):
        sizes=[]
        for graph in GEOMETRY:
            size,nt=run(q,graph,bridge); sizes.append(size); shapes+=1; checked+=nt
        if q==9: totals=sizes
    label="bridge" if bridge else "adjacent carrier"
    print(f'{label}: {shapes} shapes, {checked} pair-passing full faces; depth-two synthetic quotient sizes {totals}')

count=0
r=Q(1,192000000); drift=r/16; t0=Q(24,25); a0=Q(43,100)
for n in range(9,65):
    for i in range(n):
        for th in (-r/2**16, Q(0), r/2**16):
            s=i*drift/n; ns=(i+1)*drift/n
            a=a0-3*r/2+s-th; b=a0+3*r/2+s+th
            ap=a0-3*r/2+ns-th
            f=t0-r+s/16+th; fp=t0-r+ns/16+th; e=t0+r-s/16-th
            assert a<ap<b and f<fp<e
            assert ap-a==drift/n and fp-f==(ap-a)/16
            count+=1
print(f'{count} exact nested original endpoint controls; no native quotient rank simulated.')
