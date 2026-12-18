"""Exact controls for shared residual constants and cyclotomic line gaps."""
from fractions import Fraction as F
from sympy import Poly, cyclotomic_poly, resultant, symbols

z=symbols('z')
phi=Poly(cyclotomic_poly(35,z),z)
for k in range(1,4):
    assert abs(resultant(phi,Poly(1-z**k,z)))==1
lo,hi=F(1414213,10**6),F(1414214,10**6)
u=F(6782330,10**6)
assert lo**2<2<hi**2 and u**2>46
def r0(y): return (4*y/(24+y)-1)/3
assert -F(2592,10000)<r0(lo)<r0(hi)<-F(259,1000)
c0=F(2947,5000)
assert (2*u+hi)/(24+hi)<c0
r=F(331,970)
assert 3**306<2**485
assert r-F(2592,10000)>F(82,1000)
assert (1-r/c0**2)*(1-F(259,1000))/2<F(82,1000)**2
print("Three cyclotomic unit gaps and the strict rational separation pass.")
