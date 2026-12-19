"""Small exact controls for the symbolic condition-255 witness constructions."""
from fractions import Fraction as Q
from math import factorial, gcd, isqrt

def mul(x,y):
    a,b=x;c,d=y
    return a*c+2*b*d,a*d+b*c
def add(x,y):return x[0]+y[0],x[1]+y[1]
def sc(t,x):return t*x[0],t*x[1]
def cj(x):return x[0],-x[1]
def no(x):return x[0]*x[0]-2*x[1]*x[1]
def sg(x):
    a,b=x
    if not b:return (a>0)-(a<0)
    if a*b>=0:return (b>0)-(b<0)
    return ((a>0)-(a<0))*((a*a>2*b*b)-(a*a<2*b*b))
def gcd2(a,b):
    while b!=(0,0):
        n=no(b)
        q=tuple((Q(x,n)+Q(1,2)).__floor__() for x in mul(a,cj(b)))
        r=add(a,sc(-1,mul(q,b)))
        assert abs(no(r))<abs(n)
        a,b=b,r
    return a
def least_factor(n):return next((d for d in range(2,isqrt(n)+1) if n%d==0),n)
def construct(p,r):
    assert p>13 and (r*r-2)%p==0
    z=gcd2((p,0),(r,1))
    assert abs(no(z))==p and (z[0]-r*z[1])%p==0
    z=mul(z,(0,1))
    if no(z)<0:z=mul(z,(1,1))
    if sg(z)<0:z=sc(-1,z)
    assert sg(z)==sg(cj(z))==1 and no(z)==2*p
    eta=(3,2); etai=cj(eta); assert mul(eta,etai)==(1,0)
    while sg(add(sc(8,cj(z)),(-1,0)))>=0:z=mul(z,eta)
    while sg(add(sc(8,mul(eta,cj(z))),(-1,0)))<0:z=mul(z,etai)
    k=next(k for k in range(1,14,2) if sg(add(sc(4*k,cj(z)),(-1,0)))>0)
    u=sc(k,z)
    assert (u[0]%2,u[1]%2)==(0,1)
    assert sg(add(sc(4,cj(u)),(-1,0)))>0 and sg(add(sc(2,cj(u)),(-1,0)))<0
    assert (u[0]-r*u[1])%p==0 and (u[0]+r*u[1])%p!=0
    assert no(u)==2*k*k*p and (no(u)//p)%p
    assert sg(add(u,(-p,0)))>0 and sg(add(u,(-1352*p,0)))<0
for p in (17,23,31,41,47,71,73,79,89,97):
    assert least_factor(p)==p
    construct(p,next(r for r in range(p) if (r*r-2)%p==0))
for M in range(4,9):
    n=factorial(M); p=least_factor(2*n*n-1)
    assert p>M and (4*n*n-2)%p==0
    if p>13: construct(p,2*n%p)
assert 8*1352**2 < 2**24 and 2*factorial(4)*4**5==49152

# Small rational-cylinder controls; A here is deliberately not the source constant.
for M,a,A,C,expected in [(4,1,7,1,(5184,2601,2073)),(500,25,5,5,(648000,369595,525))]:
    X=max(C,1<<((3*A+1)//2))
    H=max(36*(isqrt(X)+1),1296*M)
    lo=X+(a-X)%M
    bad=bytearray(H)
    assert H*H>=648*(X+M*H)+324
    for d in range(3,isqrt(2*X+2*M*H+1)+1,2):
        if gcd(d,M)!=1: continue
        q=d*d
        for z in (0,-1,-pow(2,-1,q)):
            r=((z-lo)*pow(M,-1,q))%q
            bad[r::q]=b'\1'*len(range(r,H,q))
    u=lo+M*bad.index(0)
    D=u*(u+1)*(2*u+1)
    assert (H,bad.count(0),u)==expected
    assert 12*bad.count(0)>=H and u%4==1 and 2*D*D>C*(2*u*(u+1))
    assert M!=500 or D%25==0<D%125

def addbox(a,b):return a[0]+b[0],a[1]+b[1]
def mulbox(a,b):
    v=[x*y for x in a for y in b];return min(v),max(v)
def box(x):return Q(x),Q(x)

assert Q(2**28,400)>21**3*64 and Q(96,7)*2**29<2**33
assert 24*2**58<2**63 and Q(880,899)<1 and Q(63,2)<32
f=lambda z:z**3+z*z-2*z-1
roots=[]
for n in (1246979603717467061,-445041867912628809,-1801937735804838253):
    l=Q(n,10**18); h=l+Q(1,10**18)
    assert f(l)*f(h)<0;roots.append((l,h))
for M in range(3,8):
    n=factorial(M); p=least_factor(f(n))
    assert p>M and f(n%p)%p==0
a,b,c=543025402,1521523364,677141600
p=13
v,s,t=[addbox(box(a),mulbox(z,addbox(box(b),mulbox(box(c),z)))) for z in roots]
assert 2**28*p<v[0]<v[1]<2**29*p
assert Q(9,20)<s[0]<s[1]<Q(1,2)<t[0]<t[1]<Q(11,20)
assert (a%4,b%4,c%4)==(2,0,0)
assert all(f(R)%169==0 for R in (163,34,140))
assert [(a+b*R+c*R*R)%169 for R in (163,34,140)]==[26,72,155]
N=a**3-a*a*b+5*a*a*c-2*a*b*b-a*b*c+6*a*c*c+b**3-b*b*c-2*b*c*c+c**3
assert N==8*13*167*52009
print('Exact rational-cylinder, quadratic-prime and cubic box controls; cubic p=13 is only a scale check.')
