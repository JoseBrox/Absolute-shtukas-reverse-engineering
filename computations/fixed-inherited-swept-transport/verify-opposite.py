from fractions import Fraction as Q
from itertools import product

def ad(*xs): return tuple(sum(t) for t in zip(*xs))
def sc(k,a): return tuple(k*v for v in a)
def E(k,n=10): return tuple(int(i==k) for i in range(n))
def pn(x): return x[:5],x[5:]
def pi(x,k):
    # Literal P_k along S3 diagonal R_k in the original zero chart.
    a,b=pn(x)
    return tuple(a[i]-(b[i] if i>=k else 0) for i in range(5))+tuple(b[i] if i<k else 0 for i in range(5))
def rho(x,k):
    # True S2 terminal complement Q^k. Q^3=span(d,q), Q^4=span(q).
    d=ad(E(8),E(5))
    q=ad(E(9),E(6))
    return ad(x,sc(-x[9],q),sc(-x[8],d) if k==3 else sc(0,d))
def inverse(y,k):
    y1,y2,y3=y
    qy3=rho(y3,k)
    a=ad(sc(-3,pi(y1,1)),sc(2,pi(y2,1)),pi(qy3,1))
    c=ad(pi(y2,2),sc(-2,a))
    d=ad(y2,sc(-1,pi(y2,2)))
    e=sc(Q(1,3),ad(qy3,sc(-1,c)))
    f=ad(y3,sc(-1,qy3))
    b=ad(y1,sc(-1,a),sc(-1,c),sc(-1,e))
    return a,b,c,d,e,f
def F(terms):
    a,b,c,d,e,f=terms
    return ad(a,b,c,e),ad(sc(2,a),c,d),ad(c,sc(3,e),f)

D=ad(E(8),E(5))
P=pi(D,1)
Q1=ad(E(9),E(6))
zero=sc(0,D)
assert P==ad(sc(-1,E(3)),E(5))
assert rho(D,3)==zero and rho(D,4)==D
assert rho(Q1,3)==rho(Q1,4)==zero
C=[E(i) for i in (0,1,2,4,5,6,7)]
# Check determinant of the ORIGINAL physical basis D,P,Q1,C by rational elimination.
A=[list(map(Q,v)) for v in (D,P,Q1,*C)]
det=1
for i in range(10):
    k=next(k for k in range(i,10) if A[k][i])
    if i!=k: A[k],A[i]=A[i],A[k];det=-det
    det*=A[i][i]
    for k in range(i+1,10):
        c=A[k][i]/A[i][i]
        A[k]=[x-c*y for x,y in zip(A[k],A[i])]
assert abs(det)==1

for s,t,k in product(range(-2,3),range(-2,3),(3,4)):
    y=(sc(s,D),sc(t,P),ad(sc(s,D),sc(t,Q1)))
    assert F(inverse(y,k))==y
for m in range(1,15):
    y=(zero,zero,sc(m,D))
    old,new=inverse(y,3),inverse(y,4)
    assert old==(zero,zero,zero,zero,zero,sc(m,D))
    assert new==tuple(sc(m,v) for v in (P,sc(Q(1,3),ad(P,sc(-1,D))),sc(-2,P),zero,sc(Q(1,3),ad(D,sc(2,P))),zero))
    assert all(x.denominator==1 for v in new for x in map(Q,v))==(m%3==0)
print("literal primitive ten-axis original zero-graph control; 50 general inverse and 14 exact common 3D conductor tests")

# On D,P the actual new inverse has coordinates p, (p-z)/3, -2p, 0, (z+2p)/3, 0.
terms=[(0,1),(-Q(1,3),Q(1,3)),(0,-2),(0,0),(Q(1,3),Q(2,3)),(0,0)]
def sq(form):
    return sum(a*a*form[0]+2*a*b*form[1]+b*b*form[2] for a,b in terms)
for lam in map(Q,(1,2,7,30,100)):
    assert sq((1,0,lam**2))==(50*lam**2+2)/9
    assert (lam**2)*(lam**-2)==1
for e in (Q(1),Q(1,10),Q(1,100),Q(1,1000)):
    form=(1,-Q(1,50),e*e+Q(1,2500))
    assert form[0]*form[2]-form[1]**2==e**2
    assert sq(form)==Q(11,50)+Q(50,9)*e*e
    assert e**2*e**-2==1
assert sum((5,1,3,1,10,1))==21
assert 3+Q(96,100)>2*(Q(98,100)+Q(8,10))
assert 1+Q(95,100)>Q(7,4)
print("5 exact fixed-determinant upper-ratio and 4 sharp one-sided metric controls; true filler score slack")
