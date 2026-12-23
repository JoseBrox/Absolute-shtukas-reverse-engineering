from fractions import Fraction as Q
from math import factorial

# 333/106 < pi < 355/113; deliberately loose square-root enclosure.
denlo, denhi = Q(25065,10000), Q(25067,10000)
assert denlo**2 < 2*Q(333,106) < 2*Q(355,113) < denhi**2

def cdf_approx(x, n):
    return sum((-1)**j*x**(2*j+1)/(2**j*factorial(j)*(2*j+1))
               for j in range(n+1))
def exp_approx(y,n):
    return sum((-y)**j/factorial(j) for j in range(n+1))
def certified_phi(a, lo, hi, plo, phi):
    assert Q(1,2)+cdf_approx(lo,12)/denlo < a
    assert a < Q(1,2)+cdf_approx(hi,13)/denhi
    assert plo < exp_approx(hi*hi/2,13)/denhi
    assert exp_approx(lo*lo/2,12)/denlo < phi

f1lo,f1hi=Q(3635,10000),Q(3637,10000)
f3lo,f3hi=Q(2497,10000),Q(2500,10000)
certified_phi(Q(2,3),Q(4305,10000),Q(4310,10000),f1lo,f1hi)
certified_phi(Q(5,6),Q(9670,10000),Q(9680,10000),f3lo,f3hi)

b=Q(1,48000)
L=40*b/(31+36*b)
Lmax=Q(3,100000)
assert L<Lmax
assert Q(1,2)+cdf_approx(Q(1,2),13)/denhi>Q(2,3)+Lmax
assert Q(2,3)-Lmax>Q(1,2)
r0lo=Q(2,3)*(f1lo+f3lo)
l0lo=Q(7,36)*f1lo
l0hi=Q(7,36)*f1hi
assert r0lo>4*l0hi
assert 3*(r0lo/2+l0lo)>Q(908,1000)**2
rbhi=(4+3*Lmax)*(f1hi+f3hi)/6
lbhi=Q(7,36)*(f1hi+Lmax/2)
assert rbhi<Q(640,1000)**2
assert lbhi<Q(266,1000)**2
print("Gaussian quantile and density bounds verified by alternating rational series.")
print("One-slot [1,2] sufficient coefficient > 0.908; actual AB witness kappa_b < 0.906.")
