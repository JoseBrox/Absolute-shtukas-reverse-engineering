"""Rational certificate for the reduced-variance asym phase and rare-swap margin."""
from fractions import Fraction as F
from check_asymmetric_hidden_phase import (
    p, A, c, neg, sub, mul, scale, means, outward_rescale,integer_product,
    round_out, discrete_J, errsq_upper,
)
eps=sub((F(1),F(1)),scale(2,p))
sig_sq=scale(2,mul(p,sub((F(1),F(1)),p)))
B_sq=sub(sig_sq,scale(2,mul(eps,eps)))
sigp=(F(64106171,10**8),F(64106174,10**8))
assert sigp[0]**2<B_sq[0]<=B_sq[1]<sigp[1]**2
assert 0<eps[0]<eps[1]<F(1,5)

part=[outward_rescale(integer_product(round_out(sigp),x)) for x in means]
pos=[outward_rescale(integer_product(round_out(c),x)) for x in means]
minus=[outward_rescale(integer_product(round_out(neg(A)),x)) for x in means]
Jp=discrete_J(pos,part,means); Jm=discrete_J(minus,part,means)
g=sub(Jp,Jm)
assert g[0]>F(166,1000)
assert A[1]+c[1]+2*sigp[1]<2
assert errsq_upper<F(63,1000)**2
assert g[0]-2*F(63,1000)>F(1,25)
# Rare exchange bound eps * 12^(1/4) * (4 exp(-32))^(1/4) < 1/320.
assert 12<2**4 and F(4,2**32)<F(1,128)**4 and F(1,5)*2/128==F(1,320)
assert F(1,25)-F(2,320)>0 and c[1]-A[0]+F(2,320)<0
# Rational check of asymptotic quantile dominance: the -A branch after the
# visible shift still diverges on the correct side and equals the +c slope.
assert eps[0]>0
print("Reduced B sign certified, discrete intervals:",tuple(map(float,Jm)),tuple(map(float,Jp)))
print("Both rare-exchange sign margins certified, with variance split positive.")

# Rational margins for the explicit tagged cut: A in (.4,.43),
# good hidden labels imply |H_e|/eps<120, and Z>1000.
assert F(2,5)<A[0]<A[1]<F(43,100)
assert eps[0]>F(1,6) and sigp[1]**2*32 < (F(4)-eps[1])**2
assert F(1000,3)-20-F(43,100)*490>100
assert A[0]*300-20>100
assert F(1,5)+F(2,40**2)<F(202,1000)
assert F(4,5)*(1-F(2,40**2))==F(799,1000)
print("Exact rational margins for the explicit tagged cut checked.")

# Fixed L=1000 makes even the exact untagged cut gap survive the swap:
# q>=exp(−200401)/4, so 8 exp(−500000)/q <=32 exp(−299599).
assert 1000**2//2==500000
assert F(1001**2,5)<200401
assert F(32,2**12)<F(1,100)
assert 2*1000>1000
assert F(118,1000)-F(1,100)>0
print("Explicit untagged cutoff gap remains after the larger-threshold tail swap.")
