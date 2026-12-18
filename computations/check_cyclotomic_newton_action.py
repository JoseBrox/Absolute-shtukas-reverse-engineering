"""Exact second proof control over Q(q); no cyclotomic specialization or Gaussian binomial table."""
from sympy.polys.fields import field
from sympy import QQ
import sys

K,q = field("q", QQ)
zero,one=K.zero,K.one

def invq(a):
    def reverse(p):
        return sum((K(v)*q**(-e[0]) for e,v in p.items()),zero)
    return reverse(a.numer)/reverse(a.denom)

def mm(a,b):
    return [[sum((x*y for x,y in zip(row,col)),zero) for col in zip(*b)] for row in a]

def bar(a):
    return [[invq(v) for v in r] for r in a]

def ctl(n):
    N=n-1
    E=[[one if i==j else zero for j in range(n)] for i in range(n)]
    J=E[::-1]
    xs=[q**(n-k) for k in range(n)]
    M=[[one]*n for i in range(n)]
    for i in range(n):
        for j in range(1,n):
            M[i][j]=M[i][j-1]*(xs[i]-xs[j-1])
    H=[[M[i][j]/M[j][j] for j in range(n)] for i in range(n)]
    D=[(-1)**j*q**(-(j*(j-1)//2)) for j in range(n)]
    U=[[H[i][j]*D[j] for j in range(n)] for i in range(n)]
    Z=mm(U,J)
    assert mm(U,bar(U))==E
    assert mm(mm(Z,Z),Z)==[[D[-1]*v for v in r] for r in E]
    # Verify actual semilinear Y takes the degree-k evaluation prefix to the first k coordinates via triangular C image matrices.
    C=[[x**j for j in range(n)] for x in xs]
    YC=mm(U,bar(C))
    assert all(not YC[i][j] for j in range(n) for i in range(j+1,n))
    assert all(YC[i][i] for i in range(n))
    XC=mm(J,bar(C))
    assert all(XC[i][j] == C[i][j]*q**(-(n+1)*j) for i in range(n) for j in range(n))
    assert all(not H[i][j] for j in range(n) for i in range(j))
    print(f'n={n}: involution, central cube, and all actual flag images exact over Q(q)', flush=True)

if __name__=='__main__':
    for n in range(2,int(sys.argv[1]) + 1 if len(sys.argv)>1 else 8):
        ctl(n)
