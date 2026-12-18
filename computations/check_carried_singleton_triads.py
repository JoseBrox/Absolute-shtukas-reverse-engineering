"""Primitive exact witness that the named triad chart fails carried-U tables."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product

rows=list(product((-1,1),repeat=4))
def singleton(bias,label):
    return [(z,(x==bias and y==label)) for x,y,z,_ in rows]
def table(a,b):
    c=Counter(zip(a,b))
    return tuple(tuple(c[i,j] for j in sorted(set(b))) for i in sorted(set(a)))

assert table(singleton(1,1),singleton(1,-1))==table(singleton(1,1),singleton(-1,1))
assert table(singleton(1,1),singleton(1,-1))==(
    (4,2,0,0),(2,0,0,0),(0,0,4,2),(0,0,2,0))

# Local sheared grid on i_+, i_-, source. Grade shifts can be read in this
# grid since the scalar spectator bit is preserved by each unit shear.
bp,bm,j=(1,0,0),(0,1,0),(0,0,1)
def add(x,y):
    return tuple(a+b for a,b in zip(x,y))
def rank(cols):
    if not cols:
        return 0
    A=[list(map(F,row)) for row in zip(*cols)]
    r=0
    for k in range(len(cols)):
        l=next((i for i in range(r,len(A)) if A[i][k]),None)
        if l is None:
            continue
        A[l],A[r]=A[r],A[l]
        for i in range(r+1,len(A)):
            q=A[i][k]/A[r][k]
            for h in range(k,len(cols)):
                A[i][h]-=q*A[r][h]
        r+=1
        if r==len(A): break
    return r
def cuts(M):
    return [(v,[a for s,a in M if s>=v]) for v in sorted(set(s for s,a in M),reverse=True)]
def flag(w,g,sign,shear,carried):
    lo,hi=(bm,bp) if sign==1 else (bp,bm)
    return [(1 if carried else 0,lo),
            (w+1 if carried else w,hi),
            (g-1 if carried else g,add(j,lo) if shear else j)]
for w,g in [(F(8,5),F(7,5)),(F(5,3),F(19,12))]:
    assert 0<g<w<2
    for s in (-1,1):
        U=flag(w,g,s,True,False)
        R=flag(w,g,s,False,False)
        assert any(rank(a+b)>len(a) for (x,a),(y,b) in zip(cuts(U),cuts(R)))
        P=flag(w,g,s,True,True)
        S=flag(w,g,s,False,True)
        for (x,a),(y,b) in zip(cuts(P),cuts(S)):
            assert x==y and len(a)==len(b)==rank(a+b)
print("Exact equal product tables and literal loss of the shear after carrying checked.")
