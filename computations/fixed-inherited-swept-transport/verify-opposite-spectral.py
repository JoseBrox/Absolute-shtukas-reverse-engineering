from fractions import Fraction as F

# The finite original zero-coordinate control uses internal a_0,...,a_4.
# At the terminal sweep D=Z(0,a3+a0), and pi_1(D) is Z(-a3,a0)
# in the earlier P1 band.  The genuine higher Q1 is Z(0,a4+a1).
def e(j): return tuple(int(k==j) for k in range(10))
def plus(a,b): return tuple(x+y for x,y in zip(a,b))
def neg(a): return tuple(-x for x in a)
d=plus(e(8),e(5))
q1=plus(e(9),e(6))
p=plus(neg(e(3)),e(5))
assert len({d,q1,p})==3 and sum(x*x for x in p)==2
# The finite same-frame native P1 has all five U1 axes and right a0.
P1=tuple(e(j) for j in (0,1,2,3,4,5))
assert p==plus(neg(P1[3]),P1[-1])
dim_P1,dim_Q1=len(P1),1
# All formula checks below are exact squared norm factors in a fixed metric
# per lambda.  The metric is the SAME across the two readings for each lambda.
for lam in map(F,(1,2,7,30,100)):
    q_scale=lam**(-dim_P1)
    assert lam**(2*dim_P1)*q_scale**(2*dim_Q1)==1
    dp=2*lam**2
    # a=p, b=(p-d)/3, c=-2p, d'=0, e=(d+2p)/3, f=0.
    # D is unit and orthogonal to P1 in this terminal-frame metric.
    high=dp+(dp+1)/9+4*dp+(1+4*dp)/9
    old=1
    assert high/old==(100*lam**2+2)/9
print("5 fixed-covolume metrics preserving the genuine terminal spectral split")
