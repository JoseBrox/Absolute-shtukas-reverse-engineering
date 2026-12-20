"""Finite ordinary-lattice controls for AP-006.14c, not its general theorem."""
from fractions import Fraction as F
from itertools import combinations, product

def det(v,w): return v[0]*w[1]-v[1]*w[0]
def vp(q,p):
    q=F(q)
    def val(n):
        k=0
        while n%p==0:
            k+=1; n//=p
        return k
    return val(abs(q.numerator))-val(q.denominator)
def score(cols,p):
    return -min(vp(d,p) for a,b in combinations(cols,2) if (d:=det(a,b)))
def mul(g,v):
    return tuple(sum(a*b for a,b in zip(row,v)) for row in g)
n=0
for p in (2,3,5):
    for a,b,c,d in product(range(-2,3),repeat=4):
        g=((F(a,p),F(b,2)),(F(c,3),F(d,p)))
        d0=det(*g)
        if not d0: continue
        for t in range(-1,2):
            cols=[(F(1),F(0)),(F(0),F(1)),(F(p)**t,F(2)*F(p)**t),
                  (F(a,p**2),F(d,p)),(F(0),F(0))]
            assert score([mul(g,v) for v in cols],p)==score(cols,p)-vp(d0,p)
            n+=1
print(f"{n} exact rational determinant controls at primes 2, 3, 5")
