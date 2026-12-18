"""Rational bilateral quadrature and physical-arm margins in a certified box."""
from fractions import Fraction as F
from itertools import product
from check_asymmetric_hidden_phase import p,A,c
from check_tail_visible_phase import eps,sigp

alpha=F(1,100)
k0=F(2,3)*sigp[0]**2/(sigp[0]**2+alpha**2*F(2,3))
assert k0>F(6665,10000)
assert (2/k0-1)/(2*F(7071,10000))<F(1415,1000)
dmax=eps[1]*alpha**2*F(2,3)/(sigp[0]**2+alpha**2*F(2,3))
assert dmax<F(32,10**6)
m=6; d=F(1,200); rmax=F(64,10000)
assert dmax/d<rmax
assert rmax*20*(1+rmax)**5<F(1,7)
# Compute a rational member of the admissible parameter family exactly.
for delta in (F(29,10**6),F(31,10**6),F(32,10**6)):
    U=F(-271,1000)
    nodes=[U-j*d for j in range(m+1)]
    at=U+delta
    L=[]
    for j,x in enumerate(nodes):
        p0=F(1)
        for k,y in enumerate(nodes):
            if j!=k:p0*=(at-y)/(x-y)
        L.append(p0)
    w=[F(1,m+1)+Lj-int(j==0) for j,Lj in enumerate(L)]
    assert min(w)>0 and sum(w)==1
    for n in range(m+1):
        assert sum((wj-F(1,m+1))*x**n for wj,x in zip(w,nodes))==at**n-U**n
    D=at**(m+1)-U**(m+1)-sum((wj-F(1,m+1))*x**(m+1) for wj,x in zip(w,nodes))
    P=F(1)
    for x in nodes:P*=at-x
    assert D==P>0

assert F(1414,1000)-2*eps[1]/A[0]>0
assert F(1415,1000)-2*eps[0]/A[1]+F(3,100)/(k0*A[0])<F(7,10)
assert (A[1]*F(1415,1000)-2*eps[0]+F(3,100)/k0)/c[0]<F(94,100)
assert F(1414,1000)-eps[1]/A[0]>F(96,100)
assert p[0]>2*(eps[1]+alpha)
assert (A[1]+2*F(708,1000)*(eps[1]+2*alpha))**2/3+(eps[1]+2*alpha)**2<F(22,100)<sigp[0]**2

# Representative actual inverse for varied POSITIVE and NEGATIVE arm settings.
def act(h,z,D,Lam,a,k):
    M=max(abs(h),abs(z))
    if M==0:return h,z
    dom=(1 if z>0 else -1) if abs(z)>abs(h) else (1 if h>0 else -1)
    tag=dom if abs(z)>abs(h) else -dom
    if M>12 and alpha*M<=Lam<=2*alpha*M and 2*min(abs(h),abs(z))<=M:
        if -k*M<=tag*D<=a*M:return -z,-h
        if F(9,10)*M<=abs(D)<=k*M:return h,z
    if abs(h)!=abs(z) and dom*D>0 and abs(D)>=F(9,10)*M:return z,h
    return h,z
S=(-200,-100,-30,-20,-1,0,1,20,30,100,200)
for h,z,D,Lam,a,k in product(S,S,range(-220,221,20),(0,1,2,4,7),(0,F(3,5)),(F(4,5),F(93,100))):
    assert act(*act(h,z,D,Lam,a,k),D,Lam,a,k)==(h,z)
print("Positive bilateral moments through six, exact seventh defect and integral overlap decisions checked.")

# A simple exact trial of the positivity mechanism at rational nodes:
# A=x², B=(x−1)² on [0,1]. Bezout A(3−2x)+B(1+2x)=1.
# The same geometric correction is used with degree-6 triples in the proof.
for i in range(101):
    x=F(i,100)
    aa=x*x; bb=(x-1)**2
    s0=3-2*x; t0=1+2*x
    assert aa*s0+bb*t0==1
    R=sum((1-aa-bb)**j for j in range(8))
    u=(t0-s0)*R
    s=s0+bb*u; t=t0-aa*u
    assert aa*s+bb*t==1 and s>0 and t>0
    assert 0<=aa*s<=1
    assert (aa*s==0)==(x==0) and (aa*s==1)==(x==1)
print("Exact positivity-certificate Bézout correction checked on rational samples.")
