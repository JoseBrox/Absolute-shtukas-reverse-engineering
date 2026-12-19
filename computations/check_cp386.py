"""Exact finite controls: anchored word shear, graph/drop and fractional monic masks."""
from itertools import product, combinations
from fractions import Fraction as Q

def bits(x): return tuple((x >> (3-i)) & 1 for i in range(4))
def shear(x,J):
    b=bits(x)
    return {x}|({(x|8) & ~(1<<(3-j)) for j in J if b[j]} if not b[0] else set())
for J in (s for k in range(4) for s in combinations((1,2,3),k)):
    for x in range(16):
        for j in J:
            b=bits(x)
            v=shear(x,J)
            assert all(bits(y)[0]+bits(y)[j]>=b[0]+b[j] for y in v)
            if b[j]:
                assert len([y for y in v if bits(y)[0]!=bits(y)[j]])==(0 if b[0] else 2)
for p in (2,3,4,5,8,9):
    I={(a+b,a+c,b+c) for a,b,c in product(range(p),repeat=3)}
    I={tuple(x%p for x in z) for z in I}
    assert len(I)==p**3//(2 if p%2==0 else 1)

edges=[(0,1),(2,3),(0,2),(1,3)]
for q in (2,3):
    all_v=list(product(range(q),repeat=4))
    for tie in range(16):
        es=[e for i,e in enumerate(edges) if tie>>i&1]
        for anch in range(16):
            Z={v for i,e in enumerate(edges) if anch>>i&1 for v in e}
            glob=[v for v in all_v if all(v[i]==v[j] for i,j in es) and all(v[i]==0 for i in Z)]
            for mask in range(16):
                X=[i for i in range(4) if mask>>i&1]
                re={tuple(v[i] for i in X) for v in glob}
                cw=[{i} for i in range(4)]
                for i,j in es:
                    U=cw[i]|cw[j]
                    for v in U: cw[v]=U
                rank=len({frozenset(cw[i]) for i in X if not cw[i]&Z})
                assert len(re)==q**rank

def ceil7(n): return -(-n//7)
for N in range(1,50):
    old=set(range(max(5,N-7),N))
    assert len(old)==max(0,min(7,N-5))
    assert all(x>=N-7 for x in old)
    for k in (8,10):
        mark=set(range(max(7,N-7),min(N,k)))
        assert all(j+7>=N for j in mark)
    shifted=[]
    for j in range(7):
        H=max(0,ceil7(N-2*j))
        m=2 if j<5 else 0
        actual=min(H,max(m,min(2,H)-1))
        reduced=min(H,max(m,1))
        if actual!=reduced: shifted.append(j)
    assert shifted==[j for j in (5,6) if 2*j<N<=2*j+7]
assert [sum(max(0,min(7,N-5)) for N in range(7*h+1,7*h+8))
        for h in range(3)]==[3,39,49]
for k in (8,10):
    def tent(t): return sum(max(0,1-abs(t-Q(j,7))) for j in range(7,k))
    assert max(tent(Q(i,7)) for i in range(25))==(1 if k==8 else Q(19,7))
print("CP386 exact star, fixed-drop, dyadic phase and marked pulse controls passed.")
