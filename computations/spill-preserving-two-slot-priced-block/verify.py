"""Exact scalar-route Gram for the displayed two-slot original lifts."""
from itertools import permutations, product
from math import prod

def gram(cols):
    return [[sum(a*b for a,b in zip(u,v)) for v in cols] for u in cols]

def det(a):
    n=len(a)
    return sum((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
               *prod(a[i][j] for i,j in enumerate(p)) for p in permutations(range(n)))

def tensor(u,v):
    return tuple(a*b for a,b in product(u,v))

for q in (2,7):
    # Low: (3,T),(2,E),(4,P),(1,P). High: (1,T),(1,P),(4,P).
    lo=((1,-1,0,0),(q,-q,1,-1))
    hi=((q,1,-1),(1,0,0))
    def lifts(cols, weights):
        return [tuple(w*a for a in tensor(u,v))
                for (u,v),w in zip(product(cols,repeat=2),weights)]
    A=lifts(lo,(q*q,1,1,1))
    B=lifts(hi,(1,1,1,q*q))
    G=gram([x+y for x,y in zip(A,B)])
    whole=det(G)
    middle=det([[G[i][j] for j in (1,2)] for i in (1,2)])
    assert whole==288*(5*q**4+6*q*q+2)
    assert middle==12*(5*q*q+3)
    clocks0=(0,1,1,2)
    clocks1=(2,1,1,0)
    assert sum(map(max,clocks0,clocks1))==6
    print(f"q={q}: strict q-exponent 6; four-route determinant {whole}; exchange determinant {middle}")
