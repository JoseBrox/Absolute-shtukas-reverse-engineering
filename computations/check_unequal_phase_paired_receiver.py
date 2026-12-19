"""Exact monic paired-kernel, typed total and phase comparison controls."""
from functools import lru_cache
from itertools import product

I_B = lambda k: {3*k+3*i+7*j for i in range(24) for j in range(12)
                 if 3*k+3*i+7*j < 90}
I_T = lambda k: set(range(3*k, 90))
C_B, K_B = I_B(7)-I_B(10), I_B(8)-I_B(10)
C_T, K_T = I_T(7)-I_T(10), I_T(8)-I_T(10)
sets={'B':(C_B,K_B), 'T':(C_T,K_T), 'H':(C_B&C_T,K_B&K_T)}
assert [sorted(C-K) for C,K in sets.values()]==[[21,28,35],[21,22,23],[21,28]]

@lru_cache(None)
def kernel(c,d,r,s):
    n=3**c
    return {(a,b) for a,b in product(range(n),repeat=2)
            if a%3**r==b%3**s==(b-a)%3**d==0}
@lru_cache(None)
def generators(c,d,r,s):
    n=3**c
    return ((3**max(r,s)%n,)*2,(3**max(r,d)%n,0),(0,3**max(s,d)%n))
def span(c,gs):
    n=3**c
    S={(0,0)}
    for a,b in gs:
        if (a,b) not in S:
            S={((x+a*t)%n,(y+b*t)%n) for x,y in S for t in range(n)}
    return S

# Independent finite enumeration on each cyclic monic coefficient lane:
# c = length of C, d = length of D, r/s = retained prefix lengths.
tested=0
for c,d in ((1,0),(1,1),(2,0),(2,1),(2,2),(3,0),(3,1),(3,2),(3,3)):
    for r,s in product(range(c+1),repeat=2):
        H=kernel(c,d,r,s)
        assert H==span(c,generators(c,d,r,s))
        # Relative difference S-L of equal-read pairs.
        ambiguities={(b-a)%3**c for a,b in H}
        assert ambiguities==set(range(0,3**c,3**max(d,min(r,s))))
        for r2,s2 in product(range(c+1),repeat=2):
            meet=kernel(c,d,min(r,r2),min(s,s2))
            joint=span(c,generators(c,d,r,s)+generators(c,d,r2,s2))
            m0=max(min(r,r2),min(s,s2))
            m1=min(max(r,s),max(r2,s2))
            assert joint<=meet
            assert len(meet)==len(joint)*3**(min(m1,d)-min(m0,d))
            tested+=1

def overlap(kind,a,b):
    C,K=sets[kind]
    m0=max(min(a[0],b[0]),min(a[1],b[1]))
    m1=min(max(a),max(b))
    return {e for e in C-K if m0<=e<m1}

# Actual hostile comparisons and their simultaneous 3-translates.
assert [overlap(k,(29,28),(28,29)) for k in ('B','T','H')]==[{28},set(),{28}]
assert [overlap(k,(24,22),(22,24)) for k in ('B','T','H')]==[set(),{22,23},set()]
for k,(C,K) in sets.items():
    expected={'B':[7],'T':[1,2],'H':[7]}[k]
    for h in range(-4,5):
        D={e+7*h for e in C-K}
        assert [t for t in range(1,8) if t+21+7*h in D]==expected
# A physical total pair (L,S) exists iff their difference lies in K.
for L,S,c in [({28},{28},'B'), ({28},set(),'T'), (set(),{28},'T'),
              ({22,23},{22,23},'T'), ({28},{28},'H')]:
    C,K=sets[c]
    assert L|S <= C and L^S <= K
assert 28 not in K_B and 28 in K_T
assert [t for t in (22,23) if t in C_B]==[]

# Late coarse standalone B image at phase 29 uses both actual coefficients.
assert {e for e in C_B-K_B if e<29}=={21,28}
assert {e+7 for e in C_B if e>=28 and e+7<29}==set()
# Every leading coefficient in the ambient cyclic witness can be shifted
# into the last nonzero physical lane (28 = 21+7).
for j in range(8):
    assert [i+7-j for i in range(j,8) if i+7-j<8]==[7]
assert {e for e in C_B if e<29}=={21,24,27,28}
assert {e for e in C_T-K_T if e<24}=={21,22,23}
assert {e+2 for e in C_T if e>=22 and e+2<24}==set()

print(f'{tested} finite paired-kernel profiles, both hostile phase directions, and minimal-reader witnesses verified.')

# Independent finite checks for the named three-read reference arrow.
"""Independent exact triadic unequal-cap tag and auxiliary tests."""
from itertools import product

p=3
def plus(a,b): return tuple((x+y)%p for x,y in zip(a,b))
def sc(k,a): return tuple(k*x%p for x in a)
def span(basis,m):
    S={tuple(0 for _ in range(m))}
    for a in basis:S={plus(v,sc(k,a)) for v,k in product(S,range(p))}
    return frozenset(S)
def subspaces(m):
    q=tuple(product(range(p),repeat=m))
    W={span([],m)}; todo=list(W)
    while todo:
        H=todo.pop()
        for v in q:
            if v in H:continue
            K=frozenset(plus(u,sc(k,v)) for u,k in product(H,range(p)))
            if K not in W: W.add(K);todo.append(K)
    return W
def log(v):
    r=0
    while v>1: assert v%3==0; v//=3; r+=1
    return r
Ls=tuple(subspaces(m) for m in range(5))
cases=0
for S,L,R,T,U in product((38,39,41,42),repeat=5):
    head=tuple(j for j,N in enumerate((T,U)) if 38<N)
    tip=tuple(j for j,N in enumerate((T,U)) if 41<N)
    m,k=len(head),len(tip)
    def marks(x,l,r):return (l-x)%p,(l-r)%p
    def blind(e,kept):
        Ux=range(p) if e>=S else (0,)
        Ul=range(p) if e>=L else (0,)
        Ur=range(p) if e>=R else (0,)
        vals=tuple(marks(x,l,r) for x,l,r in product(Ux,Ul,Ur))
        return frozenset(tuple(v[j] for j in kept) for v in vals)
    D0=blind(38,head); D1=blind(41,tip)
    D=frozenset(v+w for v,w in product(D0,D1))
    indexes=tuple(head.index(j) for j in tip)
    def w(v):return (0,)*m+tuple(v[j] for j in indexes)
    JD0={tuple(a[j] for j in indexes) for a in D0}
    assert JD0<=D1
    valid=[H for H in Ls[m+k] if len(H&D)==1 and all(w(v) in H for v in H)]
    assert m+k-max(log(len(H)) for H in valid)==log(len(D0))+2*log(len(D1))-log(len(JD0))
    # Same reference F: either long observation or reference observation
    # supplies the old common absolute at a lane; eta is identically zero.
    for e in (38,41):
        x=range(p) if e>=S else (0,)
        l=range(p) if e>=max(L,R) else (0,)
        assert len({(b-a)%p for a,b in product(x,l)})==(3 if e>=min(S,max(L,R)) else 1)
    cases+=1

# Actual old K/C/D and saturated physical exponent lanes.
W={3*i+7*j for i in range(30) for j in range(15)}
def I(k):return {3*k+e for e in W if 3*k+e<90}
C=I(7)-I(10); D=I(7)-I(8); K=I(8)-I(10)
assert sorted(C)==[21,24,27,28,31,34,35,38,41]
assert sorted(D)==[21,28,35] and sorted(K)==[24,27,31,34,38,41]
assert D&set(range(21,24))=={21}
assert (C&set(range(24,30)))-(K&set(range(24,30)))=={28}
assert 28 in D and 28 not in range(21,24)
assert {x for x in K if 41<=x<42}=={41}
print(cases,"exact highest-pair phase/linear tests, actual old coarse/relative migration and same-reference contrast passed.")
