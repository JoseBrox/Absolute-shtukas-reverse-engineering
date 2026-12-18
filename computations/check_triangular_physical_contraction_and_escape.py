"""Exact finite count, parity-carry and noncommuting Smith checks."""
from fractions import Fraction as F
from itertools import product
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

def on(i,j,n):
    return i+j<n+1 or (i+j==n+1 and i<=n//2)
for n in (2,4,8,16,32):
    cells=list(product(range(1,n+1),repeat=2))
    assert sum(on(i,j,n) for i,j in cells)==n*n//2
    for k in range(1,n+1):
        keep=[(i,j) for i,j in cells if i<=k]
        m=sum(on(i,j,n) for i,j in keep)
        assert m==k*n-k*(k+1)//2+min(k,n//2)
        if k==n//2: assert F(m,len(keep))==F(3,4)+F(1,2*n)
        if k==1: assert m==len(keep)
    carry=[(i,j) for i,j in cells if i+j>=n+2]
    assert len(carry)==n*(n-1)//2 and not any(on(i,j,n) for i,j in carry)
    assert all(on(i,j,n)!=on(n+1-i,n+1-j,n) for i,j in cells)
    for a,b,i,j in product(range(2),range(2),range(1,n+1),range(1,n+1)):
        p=(a+b)%2
        q=((a*n+i-1+b*n+j-1)//n)%2
        assert p^q==int(i+j>=n+2)
# w=1 projection of the two graph vectors, w0,w1 order in the two halves.
for t in (0,1):
    M=Matrix([[0,1],[t,1-t]])
    S=smith_normal_form(M,domain=ZZ)
    diag=[abs(S[i,i]) for i in range(2)]
    assert diag.count(1)==1+t and all(x in (0,1) for x in diag)
A=Matrix([1,0,0,0]); X2=Matrix([0,1,0,1])
X=Matrix.hstack(A,X2)
Q=Matrix([[0,1,0,-1],[0,0,1,0]])
C=Matrix([[0,0,1,0]])
for d,e in [(1,1),(2,4),(3,5),(6,10)]:
    U=Matrix.eye(4); U[1,0]=d
    V=Matrix.eye(4); V[2,1]=e
    assert V*U != U*V
    assert (V*U-Matrix.eye(4)).rank()==2
    assert (V*U*X).rank()==2 and Matrix.hstack(X,V*U*X).rank()==4
    assert Q*V*U*X==Matrix([[d,0],[e*d,e]])
    assert Matrix([[1,0],[-e,1]])*Q*V*U*X==Matrix.diag(d,e)
    assert C*V*U*A==Matrix([[e*d]]) and C*U*V*A==Matrix([[0]])
print("Unary/true carry contraction counts, primitive parity graph and noncommuting Smith template checked exactly.")
