from fractions import Fraction as F
from itertools import product

r=F(1,48000*4000)
guard=0
for m,om,theta in product((1,2,3,11,101),
                          (r/13,r/7,r/4-r/1000),
                          (-r/256,F(0),r/256)):
    centers=[i*om/m for i in range(m+1)]
    def head(x,y): return min(x,y)+r-theta,max(x,y)-r+theta
    A=[head(-2*r+c,2*r+c) for c in centers]
    assert A[0][0]==-r-theta and A[-1][1]==r+om+theta
    assert all(lo<-r/8<r/8<hi for lo,hi in A)
    for i,c in enumerate(centers[:-1]):
        d=centers[i+1]-c
        L,R=A[i],A[i+1]
        assert L[0]<R[0]<L[1]<R[1]
        assert head(2*r+c,-2*r+c+d)==(R[0],L[1])
        mid=c+d/2
        B=head(-2*r+mid,2*r+mid)
        assert L[0]<B[0]<R[0]<L[1]<B[1]<R[1]
        assert R[0]-B[0]==B[1]-L[1]==d/2
        for sl in (-2*r,2*r):
            a,b=head(sl+c,sl+mid)
            assert b<a
    assert F(3,4)*r < F(17,30)*2*r
    assert F(2,5)*F(1,96000)<F(1,48000)
    assert -r+theta < -r/8 < r/8 < r-theta
    guard+=1

def keys(lo,hi):return set(range(lo,hi))
def coord(x,H):return tuple(x[i] for i in sorted(H))
def image(V,H):return {coord(x,H) for x in V}
def merge(a,A,b,B):
    da=dict(zip(sorted(A),a)); db=dict(zip(sorted(B),b))
    if any(da[i]!=db[i] for i in A&B):return None
    da.update(db)
    return tuple(da[i] for i in sorted(A|B))
def maxima(lst):
    s={frozenset(x) for x in lst if x}
    return sorted([set(x) for x in s if not any(x<y for y in s)],key=min)
def compatible(V,lst):
    heads=maxima(lst); H=set(); Q={()}
    for A in heads:
        IA=image(V,A); O=H&A; Z=A-H
        old=len(Q)
        oi=sorted(O)
        ha=[sorted(H).index(i) for i in oi]
        aa=[sorted(A).index(i) for i in oi]
        by={}
        for b in IA: by.setdefault(tuple(b[i] for i in aa),[]).append(b)
        Q={merge(a,H,b,A) for a in Q for b in by.get(tuple(a[i] for i in ha),[])}
        assert None not in Q
        assert len(Q)*len(image(V,O))==old*len(IA)
        if H:
            f=lambda X,Y:len({coord(v,Y) for v in V if all(v[i]==0 for i in X)})
            assert len(Q)==old*f(O,Z)
            assert len(image(V,H|A))==len(image(V,H))*f(H,Z)
        H|=A
    return H,Q

sorts=((2,1),(2,2),(2,3),(3,1),(3,2),(3,3),(7,1))
fixtures=(
    ((1,0),(1,1),(0,2),(1,-1),(3,0)),
    ((1,0),(0,0),(1,0),(0,1),(1,1)),
    ((3,0),(0,2),(0,0),(2,1),(0,3))
)
plans=(
    ((0,2),(1,3),(2,5)),
    ((0,2),(2,4),(3,5)),
    ((0,3),(1,2),(1,4),(2,5),(2,5)),
    ((0,5),(1,4))
)
insertions=prefixes=0
for (p,h),M in product(sorts,fixtures):
    j=max(0,h-int(p==3)); mod=p**j; absolute=p**h
    def vals(m):
        return {tuple((a*x+b*y)%m for a,b in M) for x,y in product(range(m),repeat=2)}
    V=vals(mod)
    assert {tuple(3*z%absolute for z in v) for v in V}=={
        tuple(3*z%absolute for z in v) for v in vals(absolute)}
    for plan in plans:
        heads=[keys(*z) for z in plan]
        H,Q=compatible(V,heads); prefixes+=1
        assert H==keys(0,5)
        for lo in range(5):
            for hi in range(lo+1,6):
                B=keys(lo,hi)
                B1,W=compatible(V,[A&B for A in heads])
                assert B1==B and image(Q,B)==W
                H1,Q1=compatible(V,heads+[B])
                assert H1==H and Q1<=Q
                assert len(Q)*len(image(V,B))==len(Q1)*len(W)
                insertions+=1

print(f"EM OK: {guard} exact many-reading geometry guards; {prefixes} finite paid prefix checks.")
print(f"EM OK: {insertions} exact restriction/insertion cases on the same modular stock, including empty/touch/containment.")
print("Finite algebra controls only: no native W kernel-sum sign or physical model evaluated.")
