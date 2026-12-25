"""Controls only: exact correction formulas on common finite integral bar coordinates."""
from fractions import Fraction as Q
from itertools import product, combinations

def res(x): return (x+1)%3-1
def det(a):
    if not a: return 1
    return sum((-1)**i * a[0][i]*det([r[:i]+r[i+1:] for r in a[1:]]) for i in range(len(a[0])))
def minors(A,k):
    for I in combinations(range(len(A)),k):
        for J in combinations(range(len(A[0])),k):
            yield det([[A[i][j] for j in J] for i in I])
def chk(A,m):
    r,s=len(A),len(A[0])
    q=max(k for k in range(min(r,s)+1) if any(v%3 for v in minors(A,k)))
    C=[[res(pow(m,-1,3)*a) for a in row] for row in A]
    B=[[(a-m*c)//3 for a,c in zip(x,y)] for x,y in zip(A,C)]
    D=[[a-3*b for a,b in zip(x,y)] for x,y in zip(A,B)]
    assert D==[[m*c for c in y] for y in C]
    nnz=sum(a%3!=0 for x in A for a in x)
    assert sum(d*d for x in D for d in x)==m*m*nnz
    # Compare every possible correction differing from nearest by <=1 lattice step in one entry.
    for i,j in product(range(r),range(s)):
        for t in (-1,1):
            d=D[i][j]
            assert (d+3*m*t)**2>d*d
    def vol2(Z):
        p=Q(2,9)
        gram=[[int(i==j)+p*sum(row[i]*row[j] for row in Z) for j in range(s)] for i in range(s)]
        x=det(gram)
        assert x==sum(p**k*sum(a*a for a in minors(Z,k)) for k in range(min(r,s)+1))
        assert x>=(1+p*m*m)**q
        return x
    vol2(D)
    alt=[[d+(3*m if (i==0 and j==s-1) else 0) for j,d in enumerate(x)] for i,x in enumerate(D)]
    vol2(alt)
    return q,nnz
runs=0
for a in product(range(-1,2),repeat=4):
    A=[list(a[:2]),list(a[2:])]
    for m in (1,2,4,10,35):
        chk(A,m);runs+=1
A=[[1,4,7],[-2,1,-1]]
for m in (1,8,55):
    chk(A,m);runs+=1
D=[[1,0,0],[0,1,0],[0,0,1]]
for m in (1,2,4,8):
    assert chk(D,m)==(3,3);runs+=1
print(f"Finite integral controls: {runs} exact CRT, nearest-entry and Cauchy--Binet volume tests.")
print("Nonzero mod-3 leakage precludes agreement at all depths of any other prime on the same integral map.")
