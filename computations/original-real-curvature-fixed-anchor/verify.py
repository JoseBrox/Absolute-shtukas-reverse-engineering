from fractions import Fraction as Q
from math import factorial, isqrt

def atan_part(d, n):
    return sum(Q((-1)**j, (2*j+1)*d**(2*j+1)) for j in range(n+1))
pi_lo=16*atan_part(5,41)-4*atan_part(239,40)
pi_hi=16*atan_part(5,40)-4*atan_part(239,41)
scale=10**26
def sqrt_bounds(lo, hi):
    u=isqrt((lo.numerator*scale**2)//lo.denominator)
    v=isqrt((hi.numerator*scale**2)//hi.denominator)+1
    return Q(u,scale),Q(v,scale)
zlo,zhi=sqrt_bounds(2*pi_lo,2*pi_hi)
def Cpart(x,n):
    return sum((-1)**j*x**(2*j+1)/(2**j*factorial(j)*(2*j+1))
               for j in range(n+1))
def cbounds(x):
    return Q(1,2)+Cpart(x,33)/zhi,Q(1,2)+Cpart(x,32)/zlo
def Epart(y,n):
    return sum((-y)**j/factorial(j) for j in range(n+1))
def density_interval(q):
    lo,hi=Q(0),Q(1)
    assert cbounds(lo)[1]<q<cbounds(hi)[0]
    for _ in range(56):
        x=(lo+hi)/2
        a,b=cbounds(x)
        if b<q: lo=x
        elif a>q: hi=x
        else: raise AssertionError("ambiguous bisection")
    return Epart(hi*hi/2,33)/zhi,Epart(lo*lo/2,32)/zlo
def coefs(v1,v3):
    f1=density_interval(Q(2,3))
    f3=density_interval(Q(5,6))
    g1=density_interval(v1)
    g3=density_interval(v3)
    r=tuple(((2+3*v1)*f1[i]+(2+3*v3)*f3[i])/6 for i in (0,1))
    l=tuple((g1[i]/3+Q(5,6)*g3[i])/6 for i in (0,1))
    rrt,lrt=sqrt_bounds(*r),sqrt_bounds(*l)
    k=tuple(rrt[i]+lrt[i] for i in (0,1))
    return r,l,k,rrt,lrt
b=Q(1,48000)
L=40*b/(31+36*b)
v=Q(2,3)
r0,l0,k0,rrt,lrt=coefs(v,v)
rb,lb,kb,_,_=coefs(v+L,v-2*L/5)
xlo,xhi=rrt[0]/lrt[1],rrt[1]/lrt[0]
assert Q(240510,100000)<xlo<xhi<Q(240512,100000)
assert Q(27705,10**10)<kb[0]-k0[1]<kb[1]-k0[0]<Q(27706,10**10)
x=Q(481,200)
alo=kb[0]**2/(4*(1+x))-r0[1]/(4*x)-l0[1]/4
ahi=kb[1]**2/(4*(1+x))-r0[0]/(4*x)-l0[0]/4
optlo=(kb[0]**2-k0[1]**2)/(4*(1+xhi))
opthi=(kb[1]**2-k0[0]**2)/(4*(1+xlo))
for lo,hi in [(alo,ahi),(optlo,opthi)]:
    assert Q(368,10**9)<lo<hi<Q(369,10**9)
phi0_hi=1/zlo
assert Q(7,36)*phi0_hi*(Q(1,10**6)+Q(1,8*10**5)) < Q(184,10**9)
print("Actual W baseline optimizer ratio in (2.40510, 2.40512).")
print("Actual selected-witness gain kappa_b-kappa_0 in (2.7705e-6, 2.7706e-6).")
print("Canonical-projection/residual allowance in (3.68e-7, 3.69e-7) on both the optimizer ratio and rational 481/200.")
print("AM weighted phase/readout error budget below 1.84e-7 at kappa=10^6 and J=10^5; no spectral value evaluated.")
