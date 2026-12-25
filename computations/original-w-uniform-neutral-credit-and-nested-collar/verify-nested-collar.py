from fractions import Fraction as F
from itertools import product
from math import gcd

beta=F(9,10**13)
seed=F(4,17*3*3**8)-F(1,12*2**23)
assert seed>0 and seed**2/69-F(1,20*2**50)>beta
assert F(49,100)/15>F(3,100)
assert F(60,100)/F(7,2)<F(18,100)
assert 1-F(18,100)**2>F(98,100)**2
assert (F(18,100)*6+1)/F(98,100)<3
assert F(1,3**6)>F(1,1000)
assert F(3,100)*F(1,1000)>F(1,40000)
assert 16*2*40000*16==20480000
r=F(1,192000000)
c=beta/20480000*(r/4)**2
d=min(r/2000,c/64)
cs=beta/20480000*(d/4)**2
assert F(1,2**799)<min(c,cs)/8
assert c-c/8-F(12,5)*d>F(3,4)*c
assert F(5,6)+F(23,60)<F(17,30)*3
assert F(95,100)-F(1,96000)-F(44,100)+r/4>F(49,100)
assert F(98,100)-F(42,100)+r/2+d/4+d/8<F(60,100)

a=[-5*r/2,r/2,-3*r/2-d,r/2+d]
t=[0,-r/4,r-d/2,-r+d/2]
pairs=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
II=(-7*r/8,-5*r/8)
JJ=(-9*r/8,-7*r/8)
SS=(-d/8,d/8)
J2=(-r/2-3*d/4,-r/2-d/4)
neck=(-r/2-2*d,-r/2+2*d)
tstar=(-d,d)
x0=(-2*r,2*r)
def inside(A,B):
    return B[0]<=A[0]<=A[1]<=B[1]
def before(A,B):
    return A[1]<B[0]
cases=0
for th in [-d/128,0,d/128]:
    H={ij:(min(a[k] for k in ij)+r-th,max(a[k] for k in ij)-r+th) for ij in pairs}
    T={ij:(max(t[k] for k in ij)-r+th,min(t[k] for k in ij)+r-th) for ij in pairs}
    Hf=(min(a)+r-th,max(a)-r+th)
    Tf=(max(t)-r+th,min(t)+r-th)
    L,M,R=(0,1),(1,2),(2,3)
    assert inside(Tf,tstar) and inside(SS,Tf) and T[R]==Tf
    assert inside(T[R],T[M]) and inside(T[M],T[L])
    assert T[R]!=T[M] and T[M]!=T[L]
    assert inside(II,T[L]) and before(II,T[M])
    assert inside(JJ,H[L]) and inside(J2,H[M])
    assert H[M]==(max(H[L][0],H[R][0]),min(H[L][1],H[R][1]))
    assert inside(H[R],neck) and before(JJ,neck)
    assert inside(Hf,x0) and H[(0,3)]==Hf
    assert H[(0,2)][0]>H[(0,2)][1] and H[(1,3)][0]>H[(1,3)][1]
    assert inside(II,T[(0,3)]) and inside(Tf,T[(0,3)])
    cases+=1

rows=0
for q,x,k,P,W in product(range(-2,2),repeat=5):
    A,B,C,D,E,G=3*q,x-k+q,-6*q,P,k+2*q,W-3*k
    assert (A+B+C+E,2*A+C+D,C+3*E+G)==(x,P,W)
    rows+=1

clocks=0
for p,h in product((2,3,5,7),range(1,5)):
    j=max(h-int(p==3),0)
    m=p**h
    for a0,b0 in product(range(h+1),repeat=2):
        a,b=p**a0,p**b0
        lhs=gcd(m,3*b)//gcd(m,3*a,3*b)
        rhs=gcd(p**j,b)//gcd(p**j,a,b)
        assert lhs==rhs
        clocks+=1

print("EF carried-collar controls")
print(f"exact affine geometry: {cases} boundary/center controls, six pairs each")
print(f"literal full output: {rows} six-slot controls")
print(f"paid effective depth: {clocks} image-quotient controls at p=2,3,5,7")
print("same geometry for all depth sorts; native witnesses selected locally")
