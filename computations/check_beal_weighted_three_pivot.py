"""Exact source row, F9 units, and rational valuation arithmetic."""
from fractions import Fraction as F
from math import gcd
A,B,C=271**3,-9*438**3,919**3
assert (A,B,C)==(19902511,-756249048,776151559) and A==B+C and gcd(A,C)==1
assert A%3==C%3==1 and B%3**5==0 and B%3**6!=0
assert [2*int(1<=z<4) for z in (1,3,9)]==[2,2,0]
add=lambda x,y:tuple((a+b)%3 for a,b in zip(x,y))
neg=lambda x:tuple(-a%3 for a in x)
mul=lambda x,y:((x[0]*y[0]-x[1]*y[1])%3,(x[0]*y[1]+x[1]*y[0])%3)
one,ii=(1,0),(0,1); U=neg(ii)
assert mul(mul(U,U),U)==ii
assert add(one,neg(U))==(1,1) and add(one,neg(mul(add(one,one),U)))==(1,2)
c,tau=F(1,2),F(1,9); x=2*tau; delta=F(-1,2)
assert F(5,4)<F(3,2) and F(5,4)-1==F(1,4)
assert F(1,4)-1==F(-3,4) and c-F(3,4)==F(-1,4)>delta
assert c-x==F(5,18)>0 and min(x,delta)-tau==F(-11,18)
assert min(tau,c-tau)==tau and tau-(min(x,delta)-tau)==F(13,18)
for h in range(2,20): assert (2*3**h)%4!=0
print("Exact primitive triple, paired slot, F9 units and valuation checks passed.")
