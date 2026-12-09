"""Dyadic check of the doubled 714 class independent of its global solver."""
from itertools import product
from math import comb
from fractions import Fraction

def dyad(z):
    v=0
    while not z%2:v+=1;z//=2
    s,e=next((s,e) for s,e in product((0,1),range(16)) if ((-1)**s*5**e-z)%64==0)
    return (s,v,e)

def root(z,n,r4):
    return next(t for t in range(r4,2**n,4) if (t*t-z)%2**n==0)

r=root(25585,16,1)
s=root(25585,16,3)
d0,d4=2*(215+r),215-s
corr=[(0,-1,2),(0,5,6),(0,17,4),(0,43,14),(4,2,2),(4,3,14),
      (4,5,8),(2,3,8),(2,7,8),(1,2,8),(1,3,8),(3,2,8),(3,3,8)]
def coeff(g,a,b):
    def k(z):
        sg,v,e=dyad(z);return sg*((g-1)//2)+v*a+e*b
    # In the Tate basis m_0 is toric = marked P_1, so interchange coordinates.
    x=[0]*5
    x[0]+=k(25585);x[4]+=k(20640)
    for i in [1,2]:x[i]+=8*k(d0)
    for i in [2,3]:x[i]+=8*k(d4)
    for i,d,v in corr:x[i]+=v*k(d)
    return [2*z%32 for z in reversed(x)]

def matrix(g,a,b):
    n=(2*a+10*b)%32
    return [[(g*g**(4-j)*comb(j,i)*n**(j-i) if i<=j else 0)-int(i==j) for j in range(5)] for i in range(5)]

def solve(A,b):
    n=len(A[0])
    R=[[x%32 for x in z]+[v%32] for z,v in zip(A,b)]
    pi=list(range(n)); piv=0
    while True:
        candidates=[(v&-v,i,j) for i in range(piv,len(R)) for j,v in enumerate(R[i][:n]) if j>=piv and v]
        if not candidates:break
        d,i,j=min(candidates)
        R[i],R[piv]=R[piv],R[i]
        pi[j],pi[piv]=pi[piv],pi[j]
        for z in R:z[j],z[piv]=z[piv],z[j]
        R[piv]=[(v*pow(R[piv][piv]//d,-1,32))%32 for v in R[piv]]
        for k in range(piv+1,len(R)):
            f=R[k][piv]//d;R[k]=[(x-f*y)%32 for x,y in zip(R[k],R[piv])]
        assert R[piv][-1]%d==0
        piv+=1
    assert all(not x[-1] for x in R[piv:])
    sol=[0]*n
    for i in range(piv-1,-1,-1):
        need=(R[i][-1]-sum(x*y for x,y in zip(R[i][i+1:n],sol[i+1:])))%32
        assert need%R[i][i]==0
        sol[i]=need//R[i][i]
    return [sol[pi.index(i)] for i in range(n)]
gs=[(-1,0,0),(5,1,0),(1,2,0),(1,0,1)]
M=sum([matrix(*h) for h in gs],[]);w=sum([coeff(*h) for h in gs],[])
x=solve(M,w)
count=0
for g,a,b in product(range(1,32,2),range(16),range(16)):
    if a%2!=int(g%8 in (3,5)):continue
    rhs=coeff(g,a,b)
    assert all((sum(z*xx for z,xx in zip(row,x))-v)%32==0 for row,v in zip(matrix(g,a,b),rhs))
    count+=1
print('Dyadic 714 audit',r%1024,s%1024,d0%1024,d4%1024,dyad(d0),dyad(d4),'literal trivializer',x,'tuples',count)
