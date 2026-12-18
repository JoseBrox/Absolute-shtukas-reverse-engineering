"""Exact-rational certificate for the N=64 scalar-phase covariance sign.
NormalDist supplies candidate brackets only; every bracket used is verified
with rational Taylor bounds before any consequence is computed.
"""
from fractions import Fraction as F
from math import factorial
from statistics import NormalDist

N=64
S=10**7

def add(a,b): return a[0]+b[0],a[1]+b[1]
def neg(a): return -a[1],-a[0]
def sub(a,b): return add(a,neg(b))
def mul(a,b):
    z=tuple(x*y for x in a for y in b)
    return min(z),max(z)
def scale(x,a): return mul((x,x),a)
def ext(a,err): return a-err,a+err
def atan_box(x,n=24):
    s=sum(((-1)**k*x**(2*k+1)/F(2*k+1) for k in range(n)),F(0))
    return ext(s,x**(2*n+1)/F(2*n+1))

pi=sub(scale(16,atan_box(F(1,5))),scale(4,atan_box(F(1,239))))
C=(F(398942280401,10**12),F(398942280402,10**12))
assert 2*pi[1]*C[0]**2<1<2*pi[0]*C[1]**2

def cdf_box(x,n=48):
    if x<0: return sub((F(1),F(1)),cdf_box(-x,n))
    y=x*x/2
    t=x;s=F(0)
    for k in range(n):
        s+=(-1)**k*t/F(2*k+1)
        t=t*y/F(k+1)
    return add((F(1,2),F(1,2)),mul(C,ext(s,t)))

def pdf_box(x,n=48):
    y=x*x/2
    t=F(1);s=F(0)
    for k in range(n):
        s+=(-1)**k*t
        t=t*y/F(k+1)
    return mul(C,ext(s,t))

def exp_norm_qbar():
    dens=[(F(0),F(0))]
    for k in range(1,N):
        target=F(k,N)
        center=round(NormalDist().inv_cdf(float(target))*S)
        lo=F(center-8,S);hi=F(center+8,S)
        assert cdf_box(lo)[1]<target<cdf_box(hi)[0]
        near=F(0) if lo<=0<=hi else min(abs(lo),abs(hi))
        far=max(abs(lo),abs(hi))
        dens.append((pdf_box(far)[0],pdf_box(near)[1]))
    dens.append((F(0),F(0)))
    return [scale(N,sub(a,b)) for a,b in zip(dens,dens[1:])]

def ln_box(r,n=32):
    z=F(r-1,r+1)
    s=2*sum((z**(2*k+1)/F(2*k+1) for k in range(n)),F(0))
    return s,s+2*z**(2*n+1)/(F(2*n+1)*(1-z*z))

ln2,ln3=ln_box(2),ln_box(3)
p=sub((F(1),F(1)),scale(F(3,8),(ln3[0]/ln2[1],ln3[1]/ln2[0])))
one_minus_p=sub((F(1),F(1)),p)
Asq=scale(F(1,2),mul(one_minus_p,one_minus_p))
csq=scale(F(1,2),mul(p,p))
sigsq=scale(2,mul(p,one_minus_p))
A=(F(42027664,10**8),F(42027666,10**8))
c=(F(28683012,10**8),F(28683014,10**8))
sig=(F(69440047,10**8),F(69440049,10**8))
for coeff,square in ((A,Asq),(c,csq),(sig,sigsq)):
    assert coeff[0]**2<square[0]<=square[1]<coeff[1]**2
assert 0<c[1]<A[0]

def floor_scaled(w): return (w*S).__floor__()
def ceil_scaled(w): return (w*S).__ceil__()
def round_out(box): return floor_scaled(box[0]),ceil_scaled(box[1])
def integer_product(a,b):
    t=tuple(x*y for x in a for y in b)
    return min(t),max(t)
def outward_rescale(box):
    return box[0]//S,-((-box[1])//S)
def discrete_J(a,hidden,means):
    left=right=0
    for ell in range(N):
        slots=[(a[j][0]+hidden[(ell+j//2)%N][0],
                a[j][1]+hidden[(ell+j//2)%N][1]) for j in range(N)]
        lo=sorted(x[0] for x in slots);hi=sorted(x[1] for x in slots)
        for j in range(N):
            z=integer_product((lo[j],hi[j]),means[j])
            left+=z[0];right+=z[1]
    return F(left,(N*S)**2),F(right,(N*S)**2)

means=[round_out(x) for x in exp_norm_qbar()]
min_mean_sq=sum((0 if x<=0<=y else min(x*x,y*y) for x,y in means))
errsq_upper=1-F(min_mean_sq,N*S*S)
assert 0<errsq_upper<F(63,1000)**2
sig_means=[outward_rescale(integer_product(round_out(sig),x)) for x in means]
pos_means=[outward_rescale(integer_product(round_out(c),x)) for x in means]
neg_means=[outward_rescale(integer_product(round_out(neg(A)),x)) for x in means]
j_pos=discrete_J(pos_means,sig_means,means)
j_neg=discrete_J(neg_means,sig_means,means)
gap=sub(j_pos,j_neg)
assert gap[0]>F(19,100)
assert A[1]+c[1]+2*sig[1]<F(21,10)
assert gap[0]-F(63,1000)*F(21,10)>F(57,1000)
print("J_N positive",tuple(map(float,j_pos)))
print("J_N negative",tuple(map(float,j_neg)))
print("qbar mean-square error upper bound",float(errsq_upper))
print("exact-rational assertions pass: continuous J(c)-J(-A)>0.057")
