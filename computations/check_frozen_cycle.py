#!/usr/bin/env python3
"""Independent stdlib checks in the literal cyclotomic and native branch bases."""
from math import gcd

PHI=(1,-1,0,1,-1,1,0,-1,1) # Phi_15
class Zeta:
    def __init__(self,x=0):
        z=[x] if isinstance(x,int) else list(x)
        while len(z)>8:
            a=z.pop()
            d=len(z)-8
            for i,b in enumerate(PHI[:-1]):
                z[d+i]-=a*b
        self.c=tuple(z+[0]*(8-len(z)))
    def __eq__(self,x):
        return self.c==(x if isinstance(x,Zeta) else Zeta(x)).c
    def __neg__(self):
        return Zeta([-a for a in self.c])
    def __add__(self,x):
        x=x if isinstance(x,Zeta) else Zeta(x)
        return Zeta([a+b for a,b in zip(self.c,x.c)])
    __radd__=__add__
    def __sub__(self,x):
        return self+-x
    def __rsub__(self,x):
        return -self+x
    def __mul__(self,x):
        x=x if isinstance(x,Zeta) else Zeta(x)
        z=[0]*15
        for i,a in enumerate(self.c):
            for j,b in enumerate(x.c):
                z[i+j]+=a*b
        return Zeta(z)
    __rmul__=__mul__
    def __pow__(self,n):
        assert n>=0
        z,x=Zeta(1),self
        while n:
            if n&1:z=z*x
            x=x*x;n//=2
        return z

w=Zeta([0,1]); one=Zeta(1); zero=Zeta()
wi=w**14
assert w*wi==1 and w**5!=1 and w**3!=1
ip=-w**10*sum((-1)**j*w**(2*j) for j in range(5))
assert ip*(1+w*w)==1
mu=-w*w*ip
def unit_root_minus_one(x):
    # Phi_15(X)-Phi_15(1)=(X-1)*sum_i PHI[i]*(1+...+X^(i-1)).
    y=-sum(PHI[i]*sum(x**j for j in range(i)) for i in range(1,len(PHI)))
    assert (x-1)*y==1
    return y
r1=unit_root_minus_one(w)
r2=unit_root_minus_one(w*w)

def mm(A,B):
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*B)) for row in A)
def transpose(A):
    return tuple(zip(*A))
def tr(A):
    return sum(A[i][i] for i in range(len(A)))
def dt(A):
    return A[0][0]*A[1][1]-A[0][1]*A[1][0]

swap=((0,1),(1,0))
E=((0,1,0,0),(1,0,0,0),(0,0,w,0),(0,0,0,1))
Ei=((0,1,0,0),(1,0,0,0),(0,0,wi,0),(0,0,0,1))
def named(i):
    row=(1,0,w**i,1)
    col=((0,),(1,),(w**i,),(mu,))
    eicol=mm(Ei,col)
    return (row,mm((row,),E)[0]), tuple((v[0],x[0]) for v,x in zip(col,eicol))
L,V=named(0)
Lp,Vp=named(1)
Q,Qp=mm(L,V),mm(Lp,Vp)
assert tuple(row[:2] for row in L)==tuple(row[:2] for row in Lp)==((1,0),(0,1))
assert tuple(V[:2])==tuple(Vp[:2])==swap
assert Lp[0][2]-L[0][2]==w-1
assert Vp[2][0]-V[2][0]==w-1
assert (Lp[1][2]-L[1][2])*wi*r1==1
assert (Vp[2][1]-V[2][1])*w*r1==1
td,dd=tr(Qp)-tr(Q),dt(Qp)-dt(Q)
assert td==2*(w*w-1)
assert dd==(2*mu-wi)*(w*w-1)
assert (dd-mu*td)*(-w*r2)==1
# Independent evaluation of the old characteristic polynomial on the new Q.
Qs=mm(Qp,Qp)
poly0=tuple(tuple(Qs[i][j]-tr(Q)*Qp[i][j]+dt(Q)*int(i==j)
                  for j in range(2)) for i in range(2))
invdet=w**2*r2**4*(1+w*w)**2
assert dt(poly0)==wi**2*(w*w-1)**4*ip**2
assert dt(poly0)*invdet==1
adj=((poly0[1][1],-poly0[0][1]),(-poly0[1][0],poly0[0][0]))
pinv=tuple(tuple(x*invdet for x in row) for row in adj)
assert mm(poly0,pinv)==mm(pinv,poly0)==((1,0),(0,1))
for mod in (2,3,4,8,9,25):
    assert all(all(x%mod==0 for x in (a-int(i==j)).c)
               for i,row in enumerate(mm(poly0,pinv)) for j,a in enumerate(row))

# The stronger claim concerns output U, not all source S when U=0.
# Use the helper pivots to construct a source-only map through coker(V) -> ker(Lp).
k=((-Lp[0][2],),(-Lp[1][2],),(1,),(0,))
alpha=((-V[2][1],-V[2][0],1,0),)
source_only=mm(k,alpha)
assert source_only[2][2]==1
assert all(x==0 for row in mm(Lp,source_only) for x in row)
assert all(x==0 for row in mm(source_only,V) for x in row)

# Swapping the two output labels cannot defeat similarity invariants.
assert tr(mm(mm(swap,Qp),swap))==tr(Qp)
assert dt(mm(mm(swap,Qp),swap))==dt(Qp)
assert tr(Q)!=tr(Qp)
print('Exact cyclotomic checks: separate L,V failures and unit inverse for old charpoly evaluated on new Q.')

# Independent finite control of transported versus stationary CP292 branch lattices.
C=((0,-1),(1,-1)); Ci=((-1,1),(-1,0))
T0=((-1,1),(0,1)); T1=((1,0),(1,-1))
I=((1,0),(0,1))
assert mm(T0,T1)==C and mm(C,Ci)==I and mm(mm(C,C),C)==I
assert mm(transpose(C),transpose(Ci))==I
def Up(a):
    s,r=divmod(a,7)
    return tuple(6**s*int(i==r) for i in range(7))
def add(x,y):
    return tuple(a+b for a,b in zip(x,y))
def scaled(s,x):
    return tuple(s*a for a in x)
def transform(C,x):
    return tuple(add(scaled(a,x[0]),scaled(b,x[1])) for a,b in C)
def check_ideal(x,a,N):
    # U^a times the 7 native basis terms is diagonal up to permutation.
    reqs=[1]*7
    for i in range(7):
        s,r=divmod(a+i,7)
        reqs[r]=gcd(6**s,N)
    return all(v%d==0 for v,d in zip(x,reqs))
def J(x,a,b,sign,N):
    # sign=-1: x0,x1 along (1,-1); sign=+1: along (1,1).
    return check_ideal(x[0],a,N) and check_ideal(add(x[1],scaled(-sign,x[0])),b,N)
def gens(a,b,sign):
    z=(0,)*7
    return ((Up(a),scaled(sign,Up(a))),(Up(b),z),(z,Up(b)))
controls=0
for p in (2,3,5,7):
    for n in range(1,5):
        N=p**n
        x=gens(5,7,-1); y=gens(0,2,1)
        for A,B,data,a,b,sign in ((C,Ci,x,5,7,-1),(transpose(Ci),transpose(C),y,0,2,1)):
            for change in (A,B):
                assert all(J(transform(change,g),a,b,sign,N) for g in data)==(p!=2)
        z=(0,)*7
        # CP297 labels: P0 is along b1, hence L0=(5,4); P1 gives L1=(4,5).
        P0_image=((Up(5),z),(z,Up(4)))
        P1_image=((Up(4),z),(z,Up(5)))
        def in_coord(u,a,b):
            return check_ideal(u[0],a,N) and check_ideal(u[1],b,N)
        assert all(in_coord(transform(C,g),5,4) for g in P1_image)
        assert all(in_coord(transform(Ci,g),4,5) for g in P0_image)
        for a,b in ((4,5),(5,4)):
            assert all(in_coord(transform(C,g),a,b) for g in P0_image)==(p not in (2,3))
        # Reciprocal inherited lattices are normalized by U^5 to remove negative powers.
        D0=((Up(0),z),(z,Up(1)))
        D1=((Up(1),z),(z,Up(0)))
        Cd,Cdi=transpose(Ci),transpose(C)
        assert all(in_coord(transform(Cd,g),0,1) for g in D1)
        assert all(in_coord(transform(Cdi,g),1,0) for g in D0)
        for a,b in ((1,0),(0,1)):
            assert all(in_coord(transform(Cd,g),a,b) for g in D0)==(p not in (2,3))
        controls+=1
print(controls,'finite-depth physical and reciprocal CP292 section and projection tests')
