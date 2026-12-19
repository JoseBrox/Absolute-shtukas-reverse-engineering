"""Exact literal transport and marked return tests for the three matchings."""
from collections import Counter
from itertools import permutations, product

ID=tuple(range(4))
P=tuple(permutations(range(4)))
MATCH=[tuple(map(frozenset,m)) for m in (((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2)))]
BASE=(5,6,9,10)

def comp(a,b):
    return tuple(a[b[i]] for i in range(4))

def swap(i,j):
    return tuple(j if k==i else i if k==j else k for k in range(4))

def word(w,p):
    return sum(((w>>(3-i))&1)<<(3-p[i]) for i in range(4))

def move(m,p):
    return next(i for i,s in enumerate(MATCH)
                if set(s)=={frozenset(p[j] for j in c) for c in m})

def layout(p):return tuple(word(w,p) for w in BASE)
SUP=[set(layout(p)) for p in (ID,swap(1,2),comp(swap(2,3),swap(1,2)))]

def choices(i,j,pointwise):
    fixed=SUP[i]&SUP[j]
    return [p for p in P if move(MATCH[i],p)==j and
            {word(w,p) for w in fixed}==fixed and
            (not pointwise or all(word(w,p)==w for w in fixed))]

edges=((0,1),(1,2),(2,0))
single=[choices(i,j,True) for i,j in edges]
assert [len(x) for x in single]==[2]*3
standard=(swap(1,2),swap(2,3),swap(1,3))
power=[]
p=ID
for a in standard*2:
    q=comp(a,p)
    W=layout(p)
    pos=tuple(i for i,w in enumerate(W) if w in layout(q))
    assert pos in ((0,3),(1,2))
    power.append(5 if pos==(0,3) else 4)
    p=q
assert p==ID and power==[4,5,4,5,4,5]

def returns(pointwise):
    return Counter(comp(c,comp(b,a)) for a,b,c in product(*(choices(i,j,pointwise) for i,j in edges)))
R=returns(True)
assert len(R)==4 and set(R.values())=={2}
assert set(returns(False))==set(R) and set(returns(False).values())=={16}
assert sum(n for g,n in R.items() if comp(g,g)==ID)==4
for a,b,c in product(*single):
    g=comp(c,comp(b,a))
    t=(a!=standard[0])+(b!=standard[1])+(c!=standard[2])
    assert comp(g,g)==(comp(swap(0,1),swap(2,3)) if t%2 else ID)
    assert any(comp(h,g)==ID for h in R)

count=0
for p in P:
    i=move(MATCH[0],p)
    source=layout(p)
    for j in range(3):
        if i==j:continue
        for a in choices(i,j,False):
            dest=layout(comp(a,p))
            common=set(source)&set(dest)
            assert len(common)==2
            old=[(k,w) for k,w in enumerate(source) if w in common]
            new=[(k,w) for k,w in enumerate(dest) if w in common]
            assert [(k,word(w,a)) for k,w in old]==new
            assert tuple(k for k,w in old) in ((0,3),(1,2))
            count+=2 # both named read tags are retained under the same ordered map
assert count==384
assert len({layout(p) for p in P})==24
print("Six-step marked return; 8 pointwise and 64 setwise returns; 384 typed edge/tag controls.")
