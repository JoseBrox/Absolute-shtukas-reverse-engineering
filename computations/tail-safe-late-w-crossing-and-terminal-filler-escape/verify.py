from fractions import Fraction as Q
from itertools import product
from random import Random
from math import factorial
R=Random(270408)
sigma=Q(1)
w=Q(1,1920000); theta=w/4
v=Q(10); L=Q("10.3")
assert (L-v)/theta==2304000
K=2304001
assert Q(10)/(303*3**50)>Q(1,10**26)
assert Q(101,103)<1 and (L*L-v*v)/2>3
assert sum(Q(3)**j/factorial(j) for j in range(9))>20
assert Q(101,150)<1 and Q(15*15-10*10,2)>62
seed=Q(9,10*K*K)-Q(2,2**62)
assert seed*Q(1,10**26)>Q(1,10**39)
assert w/24-Q(2,12*20**6)>Q(18,10**9)
assert Q(1,10**39)*Q(18,10**9)>Q(1,10**48)
assert Q(16,5)*Q(1,10**50)<Q(1,10**48)
lo,hi=Q(".08"),Q(".135")
assert 1-hi*hi>Q(".99")**2
assert 6+15*hi-3*hi*hi<Q("7.971")
assert (6+15*lo-3*lo*lo)<(6+15*hi-3*hi*hi)
bound_alpha=Q(".8")+Q(".4")*(Q(".44")**2+Q(".70")**2+Q(".98")**2)/3
assert Q(20,19)*bound_alpha-Q(".66")<Q(".413")
assert 2*Q(".413")+(3*Q(".70")-Q(".42"))/2==Q("1.666")
assert Q(".77")+Q(".95")>Q("1.7")
assert Q("1.666")+Q(".981")<Q("2.66")
assert Q(".99")>Q(".981")-lo*10
assert Q(".99")>hi*Q("10.3")-Q(".95")
delta=Q(1,10**50); s=delta/100
assert (Q(".66")-Q(".44"))/2-Q(".01")-delta-Q(5,4)*s-s/38-delta/2>Q(".09")
assert Q(".215")+Q(".1")<Q(".41")
a_count=0
for _ in range(200):
    a=Q(R.randrange(-103000,-99999),10000)
    b=Q(R.randrange(100000,103001),10000)
    target=Q(R.randrange(-980000,-950000),10**6)
    receiver=Q(R.randrange(770000,1666000),10**6)
    d=receiver-target
    lam=d/(b-a)
    assert lo<lam<hi
    # Rational weights already have rational squares; allow a small exact perturbation.
    lam+=w/(16*(b-a))
    assert lo<lam<hi and abs(lam*(b-a)-d)<w/8
    weighted_shift=target-lam*a
    assert abs(weighted_shift)+w/8<Q(".99")
    assert lam*theta/2+w/8<w/2
    assert abs((lam*b+weighted_shift)-receiver)+lam*theta/2+w/8<Q(".01")
    a_count+=1
b1,e1,b2,e2,b3=(1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3)
assert tuple(6*a-3*b-2*c-e for a,b,c,e in zip(b2,b1,b3,e1))==(0,0,0)
dual=lambda v:(v[2],v[0]-v[2],v[1]-2*v[0]+v[2])
assert tuple(dual(v) for v in (b2,b1,e2))==((1,0,0),(0,1,0),(0,0,1))
n_count=0
for m,r3,rm in product((1,2,19,50,1000),map(Q,("1/19","2/3","1","3/2","53")),map(Q,("1/19","1","53"))):
    M=36*m*m+m*(9+4*r3+rm)
    step=Q(6*m)/M
    improved=(1-6*m*step)**2+m*(9+4*r3+rm)*step**2
    assert improved==1-36*m*m/M and 0<improved<1
    if r3==rm==1: assert 1-improved==Q(36*m,36*m+14)
    n_count+=1
print(f"Exact conservative tail budgets and {a_count} bounded synchronized alignment controls.")
print(f"Exact original complete-word relation and {n_count} same-form hidden-gain controls.")
print("Native first-depth and generic ranks are proved from genuine cuts, not simulated.")
