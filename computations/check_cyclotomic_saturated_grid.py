"""Direct exact norms of normalized Newton projection minors (Python/SymPy)."""
from itertools import combinations
from functools import lru_cache
from sympy import QQ, Poly, Symbol, ZZ, cyclotomic_poly, resultant
from sympy.polys.fields import field

K,q = field("q",QQ)
x=Symbol("q")
def newton(n):
    nodes=[q**(n-i) for i in range(n)]
    V=[[K.one]*n for _ in nodes]
    for i in range(n):
        for j in range(1,n): V[i][j]=V[i][j-1]*(nodes[i]-nodes[j-1])
    return [[V[i][j]/V[j][j] for j in range(n)] for i in range(n)]

def reduce_at(a,phi):
    P=Poly.from_dict(a.numer.to_dict(),(x,),domain=QQ)
    S=Poly.from_dict(a.denom.to_dict(),(x,),domain=QQ)
    b=P*S.invert(phi)
    return b.rem(phi).set_domain(ZZ)

def check(n,p):
    phi=Poly(cyclotomic_poly(p,x),x,domain=ZZ)
    mat=[[reduce_at(v,phi) for v in r] for r in newton(n)]
    @lru_cache(None)
    def det(rows):
        if not rows:return Poly(1,x,domain=ZZ)
        k=len(rows); c=Poly(0,x,domain=ZZ)
        for i,j in enumerate(rows):
            c+=(-1)**(k-1+i)*det(rows[:i]+rows[i+1:])*mat[j][k-1]
        return c.rem(phi)
    count=0
    for s in range(1,n+1):
        for I in combinations(range(n),s):
            w=det(I); assert abs(resultant(phi,w))==1
            assert w.eval(1)%p != 0
            count+=1
    # Raw two-row Gram minor = x_2-x_1; its integer norm is p, not one.
    assert abs(resultant(phi,Poly(x**2-x,x)))==p
    print(f'n={n}, conductor {p}: {count} saturated minors of unit norm and nonzero mod (1-q); raw pivot norm {p}.')

if __name__=='__main__':
    for n,p in [(3,5),(4,5),(5,7),(6,7),(7,11),(8,11)]:check(n,p)
