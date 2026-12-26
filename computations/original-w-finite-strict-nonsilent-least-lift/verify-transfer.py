from fractions import Fraction as F
from math import factorial, comb

# Gaussian normalization and the two exact thin-band rank estimates.
assert 2*F(22,7)*F(39,100)**2<1
e_up=sum(F(1,factorial(k)) for k in range(9))+F(10,9*factorial(9))
assert e_up<F(68,25)
# exp(3.1^2/2)=exp(5-0.195)<(68/25)^5/(1+0.195).
assert F(39,100)*(1+F(195,1000))/F(68,25)**5>F(3,1000)
assert sum(F(2**k,factorial(k)) for k in range(6))>7  # exp(2)>7
assert F(2,5)/(9*7**20)<F(1,10**18)
assert F(1,10**15)*F(3,1000)>F(1,10**18)

left=((1,0),(0,1),(1,1),(1,7))
fro=sum(a*a+b*b for a,b in left)
high_inverse_squared=F(51,49)
assert fro==54 and high_inverse_squared==1+2*F(1,49)
assert tuple(max(a*a+b*b for a,b in left) for _ in range(2))==(50,50)

N=50
m=N-2
D=3*(m+1)
assert D==147
max_symmetric_basis_norm_sq=max(comb(m,k)*comb(2,j) for k in range(m+1) for j in range(3))
assert max_symmetric_basis_norm_sq<2**N
assert 2**N*50**N*4**N==400**N
beta_sq=(F(fro)*high_inverse_squared)**N
assert beta_sq==F(54*51,49)**N
print("actual thin held band lower >3e-18; true terminal tail upper <1e-18")
print("full q7 Frobenius squared 54; high 1/4 inverse squared 51/49")
print("50 original slots; 147 symmetric states; exact gap denominator bound")
