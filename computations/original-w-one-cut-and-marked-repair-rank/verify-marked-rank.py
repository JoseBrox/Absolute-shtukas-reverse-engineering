from fractions import Fraction as Q
from math import factorial
from itertools import product

phi_lo, phi_hi = Q(".39894"), Q(".39895")
boxes = [(Q(".4306"), Q(".4309"), Q(2, 3)),
         (Q(".6743"), Q(".6747"), Q(3, 4)),
         (Q(".9672"), Q(".9677"), Q(5, 6))]
def atan(x, n):
    return sum((-1)**k * x**(2*k+1) / (2*k+1) for k in range(n+1))
pi_lo = 16*atan(Q(1,5), 7) - 4*atan(Q(1,239), 4)
pi_hi = 16*atan(Q(1,5), 8) - 4*atan(Q(1,239), 3)
assert Q("3.14159") < pi_lo < pi_hi < Q(355,113)
assert 2*Q(355,113)*phi_lo**2 < 1 < 2*Q("3.14159")*phi_hi**2
def normal_integral(v, order):
    return sum(Q((-1)**k, 2**k*factorial(k)*(2*k+1))*v**(2*k+1)
               for k in range(order+1))
for lo, hi, mass in boxes:
    assert Q(1,2)+phi_hi*normal_integral(lo,6) < mass-Q(1,48000)
    assert Q(1,2)+phi_lo*normal_integral(hi,5) > mass+Q(1,48000)
assert Q(4,3)*(2*(boxes[0][2]+Q(1,48000))-1) < 1
def gstar(v):
    return 2*phi_lo*(1+v**2/2-v**4/24+v**6/240-v**8/2688)
a, u, t = boxes[0][1], boxes[1][0], boxes[2][1]
bound = Q(4,3)*sum(map(gstar,(a,u,t)))+3*u-4*t-a-Q(".261")
assert bound == Q(809004478777210821387895567363416823751,
                  560000000000000000000000000000000000000)
assert bound > Q("1.44465")
# Exact coefficient accounting for the actual c_minus + b_minus - Z upper.
# Variables (m,u,t,a,e0,w,tau,s,eps); e0 +/- s/16 are used at distinct clips.
bb = (2,3,0,0,-1,-1,1,Q(95,16),0)
cm = (2,4,-2,-1,0,0,1,0,1)
zu = (0,0,0,0,1,0,0,Q(1,16),0)
assert tuple(x+y-z for x,y,z in zip(bb,cm,zu)) == (
       4,7,-2,-1,-2,-1,2,Q(47,8),1)
assert Q(".04")+2*Q(".0105")+Q(".20") == Q(".261")
for n in (20, 64, 100000):
    assert 2-Q(4,n-1) > 0
e1,e2,e3 = (1,0,0),(0,1,0),(0,0,1)
b1,b2,b3 = (1,2,0),(1,1,1),(1,0,3)
for i,j in product(range(3),repeat=2):
    assert e1[i]*e3[j] == ((-3*b1[i]+6*b2[i])*e3[j]
                           -2*b3[i]*(b2[j]-e1[j]-e2[j]))
print("Exact original W quantile boxes and true c_minus/B-prime threshold pass.")
print("Necessary earlier k cutoff for DZ five-word test strictly exceeds 1.44465 sigma.")
print("Literal five-word tensor identity: all nine original entries pass.")
