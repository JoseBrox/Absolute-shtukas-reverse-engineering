#!/usr/bin/env python3
"""Exact AP27BW weighted marker controls, not a simultaneous Gaussian model."""
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial

def atan_br(p):
    def part(n):
        return sum(Q((-1)**k, (2*k+1)*p**(2*k+1)) for k in range(n+1))
    return part(13),part(12)
a,b=atan_br(5)
c,d=atan_br(239)
pi_lo,pi_hi=16*a-4*d,16*b-4*c
assert Q(314159,100000)<pi_lo<pi_hi<Q(314160,100000)
rootlo,roothi=Q(250662,100000),Q(250664,100000)
assert rootlo**2<2*pi_lo<2*pi_hi<roothi**2
def phib(x):
    def primitive(n):
        return sum((-1)**k*x**(2*k+1)/Q(2**k*factorial(k)*(2*k+1))
                   for k in range(n+1))
    return Q(1,2)+primitive(11)/roothi,Q(1,2)+primitive(12)/rootlo
for lo,prob,hi in ((Q(43,100),Q(2,3),Q(44,100)),
                   (Q(67,100),Q(3,4),Q(68,100)),
                   (Q(96,100),Q(5,6),Q(98,100))):
    assert phib(lo)[1]<prob<phib(hi)[0]
assert Q(79,100)**2<2/pi_hi
print("exact Machin/Taylor certificates for original normal quantile brackets passed")

d=Q(1,48000000)
delta=d/200
kap=Q(2,5)
tests=0
# Test algebra with all extrema of conservative rational marginal boxes.
# The continuous actual W relation t(x) and its order stay analytic inputs.
for a,u,t,xx,xi,om,beta_edge in product(
    (Q(43,100),Q(44,100)),(Q(67,100),Q(68,100)),(Q(96,100),Q(98,100)),
    (Q(0),delta),(-delta/1000,delta/1000),(-3*delta/1000,3*delta/1000),
    (delta/3,delta/2)):
    residual=10*d+kap+xx/2-om
    beta=10*d+kap+beta_edge
    for move in (2*xx,4*xx):
        score=(-u+xi+a,u-xi-a,xi+xx,-xi-xx,t+move-u+xi)
        assert residual-max(score)>Q(79,1000)
        assert score[1]-(u+xx-a)==score[3]
        for tag,i,j,k in product(range(5),range(3),range(2),range(2)):
            effective=score[tag]-i*(u+xx-a)-j*Q(7,5)-k*Q(99,100)
            actual=beta>=residual-effective
            expected=(j==k==0 and
                      ((tag==1 and (i==0 or (i==1 and xx==0))) or
                       (tag==2 and i==0) or
                       (tag==3 and i==0 and xx==0) or
                       (tag==4 and i<=1)))
            assert actual==expected,(tag,i,j,k,xx,effective,beta-residual)
            tests+=1
print(tests,"exact visible full-marker original nuisance/threshold controls passed")

LC=0
for N in range(20,101):
    for k in range(N+1):
        slope=N-2*k
        dev=Q(N,1000)
        low=slope*4*N-k*Q(1,2)-dev
        high=slope*4*N+(N-k)*Q(13,10)+k*Q(1,10)+dev
        if slope>0:
            assert low>Q(7,4)*N
        else:
            assert high<Q(78,100)*N
        LC+=1
    m=sum(comb(N,k)*2**(N-k) for k in range((N+1)//2))
    assert 0<m<=3**N
print(LC,"exact uniform true-left-roster margin cases passed")

e1=(1,0,0);b3=(1,0,3);b2=(1,1,1);e2=(0,1,0);b1=(1,2,0)
w=(2,0,3)
assert tuple(x+y for x,y in zip(e1,b3))==w
WC=0
for N in range(20,121):
    M=N-3
    K=1+4*M
    m=sum(comb(N,k)*2**(N-k) for k in range((N+1)//2))
    gains=[1]+[2]*M
    assert sum(g*g for g in gains)*m==m*K
    rho=Q(9,18*K+5)
    vec=(1-2*rho/3,1-rho/3,rho,-rho)
    ret=tuple(sum(vec[j]*u[i] for j,u in enumerate((e1,b3,b2,e2)))
              for i in range(3))
    assert ret==w
    init=sum(vec[i]**2/Q(m*K if i<=1 else m) for i in range(4))
    assert init==(2-rho)/(m*K)<Q(2,m*K)
    late_lower=Q(4,m*(K+1))
    assert late_lower/init>Q(2*K,K+1)>1
    center_lower=Q(8,m*(1+4*K))
    late_witness=Q(K+1,m*K)
    assert late_witness/center_lower==Q((K+1)*(1+4*K),8*K)
    for y in range(-4,5):
        for z in range(-4,5):
            assert Q(y*y,m)+Q(z*z,m*K)>=Q((y+z)**2,m*(K+1))
            for c in (-3,0,4):
                first=Q((2*y-c)**2,2*m*K)+Q(2*c*c,m)
                assert first>=center_lower*y*y
                WC+=1
print(WC,"exact weighted global lower, full-marker upper and arity coarea controls passed")

proof=0
for p,h in ((2,1),(2,3),(3,1),(3,2),(7,1),(7,3)):
    n=p**h
    assert (w[2]-w[0])%n==1
    for z in range(-3,4):
        term=tuple(z*a*(c+d) for a in b1 for c,d in zip(e1,b3))
        target=tuple(z*a*c for a in b1 for c in w)
        assert tuple(x%n for x in term)==tuple(x%n for x in target)
        assert (term[2]-term[0])%n==z%n
        proof+=1
print(proof,"exact primitive whole-marker original lift and raw-depth controls passed")
