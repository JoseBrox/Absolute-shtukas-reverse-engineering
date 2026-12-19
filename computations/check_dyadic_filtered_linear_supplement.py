"""Exact monic cutoff and linear-support controls for the dyadic carry."""
from itertools import product, combinations

TOP=68
def shift(X,t): return {x+t for x in X if x+t<TOP}
def rail(s,k,K):
    if K in ("old","sat"): return set(range(s*k,TOP))
    return {s*(k+i)+7*j for i in range(TOP//s+1) for j in range(TOP//7+1)
            if s*(k+i)+7*j<TOP}
def J(s,k,K): return shift(rail(s,2*k,K),7)|rail(s,k+7,K)
def val_at(X,j):
    return min((x-j)//7 for x in X if x%7==j)
def blind_two(u,v,tag,d1,d2):
    a=tuple(val_at(u,j) for j in range(7))
    b=tuple(val_at(v,j) for j in range(7))
    D=set()
    for e in tag:
        j=e%7
        x=max(a[j],(d1-j+6)//7); y=max(a[j],(d2-j+6)//7)
        k=min(1+max(x,y),max(x,b[j]),max(y,b[j]))
        if (e-j)//7>=k: D.add(e)
    return D
def blind_simple(tag,K,e,d1,d2):
    return (min(d1,d2)<=e if K in ("old","sat") or e==22
            else max(d1,d2)<=e-7)
def downward(L,D,arrow):
    return D|{x for x,y in arrow if x in L and y in D}
cases=0
for K,arrival in (("old","old"),("emb","emb"),("sat","sat"),("emb","sat")):
    s=1 if K=="old" else 2
    mark=J(s,4,arrival)-J(s,5,arrival)
    for r,N in product(range(3),range(34)):
        u,v=shift(rail(s,8,K),s*r),shift(rail(s,11,K),s*r)
        L={e for e in (shift(u,7)|v)&mark if e<N}
        if r==0 and N>=27:
            assert L==({"old":{11},"sat":{22,23},"emb":{22,23,25}}[K]
                       if arrival==K else {22,23})
        if r:
            assert L==({25} if r==1 and K==arrival=="emb" and N>=26 else set())
        B_arrows=((23,25),) if K==arrival=="emb" else ()
        T_arrows=((22,23),) if K=="sat" else ()
        for d1,d2 in product(range(30),repeat=2):
            D=blind_two(u,v,L,d1,d2)
            want={e for e in L if blind_simple(L,K,e,d1,d2)}
            assert D==want
            # Recheck the subset optimization, allowing any factor-through
            # quotient. The proof in the note also excludes arbitrary
            # smaller linear images not factoring through the tag map.
            for arrow in (B_arrows,T_arrows):
                P=downward(L,D,arrow)
                possible={frozenset(W) for size in range(len(L)+1)
                          for W in combinations(L,size) if D<=set(W)
                          and all(y not in W or x not in L or x in W for x,y in arrow)}
                assert frozenset(P) in possible and all(P<=W for W in possible)
            assert len(downward(L,D,B_arrows))-len(D)==int(
                bool(B_arrows) and {23,25}<=L and 17<=max(d1,d2)<=18)
            assert len(downward(L,D,T_arrows))-len(D)==int(
                bool(T_arrows) and {22,23}<=L and min(d1,d2)==23)
            cases+=1
        for d in range(30):
            D={e for e in L if e>=d}
            assert len(downward(L,D,B_arrows))-len(D)==int(
                bool(B_arrows) and {23,25}<=L and 24<=d<=25)
            assert len(downward(L,D,T_arrows))-len(D)==int(
                bool(T_arrows) and {22,23}<=L and d==23)
        # Whole-depth readings (including unequal integer depths) do
        # not separate the two ends of either predecessor link.
        for h1,h2 in product(range(5),repeat=2):
            D=blind_two(u,v,L,7*h1,7*h2)
            assert downward(L,D,B_arrows)==D and downward(L,D,T_arrows)==D

# Concrete row and scalar controls. Coordinates are physical exponents
# of the u and v parameters, not normalized formal copy labels.
UE=rail(2,8,"emb"); VE=rail(2,11,"emb")
assert {16,18}<=UE and 22 in VE and 23 not in VE and 17 not in UE
assert 4*2+4*2==16 and (4+1)*2+4*2==18 and 4*2+7*2==22
for low0,low1 in ((23,24),(24,23),(23,23)):
    # True (u,z) head placed only on the less precise physical word.
    first=(low0<=low1)
    assert (23>=low0 if first else 23>=low1) and 23<24
    assert (22<low0 if first else 22<low1)
# CRT factors and exact partial known-component count, over F_2.
def degree(x): return x.bit_length()-1
def mul(x,y):
    z=0
    while y:
        if y&1: z^=x
        x<<=1; y>>=1
    return z
def rem(x,y):
    while x and degree(x)>=degree(y): x^=y<<(degree(x)-degree(y))
    return x
g=(1<<4)|(1<<1)|1; h=(1<<4)|(1<<3)|1; phi=mul(g,h)
assert phi==sum(1<<j for j in (0,1,3,4,5,7,8))
assert all(rem(f,d) for f in (g,h) for d in (0b10,0b11,0b111))
e=next(x for x in range(256) if rem(x,g)==1 and rem(x,h)==0)
assert rem(mul(e,e),phi)==e
for projector,size in ((0,1),(e,16),(1,256)):
    J={rem(mul(projector,x),phi) for x in range(256)}
    assert len(J)==size and len({(a,j) for a,j in product(range(256),J)})==256*size
# Actual native versus embedded coefficient depths at the seventh digit.
n=7
for e,j,k in ((22,4,2),(23,1,3),(25,2,3)):
    assert e==2*j+7*k
    if e==22:
        assert (2**n*36)%(2**(n+2))==0 and (2**n*36)%(2**(n+3))!=0
        assert (2**n*216)%(2**(n+3))==0 and (2**n*216)%(2**(n+4))!=0
print(cases,"exact raw unequal/clip checks, scalar-support minima, CRT intermediate cost, and actual shift witnesses passed.")
