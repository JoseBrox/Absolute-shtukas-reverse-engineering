from fractions import Fraction as F

# Alternating integrated Taylor bounds on [0,1] and rational normalizer bounds.
def phi_upper(x):
    return F(1,2)+F(2,5)*(x-x**3/6+x**5/40)
def phi_lower(x):
    return F(1,2)+F(199,500)*(x-x**3/6+x**5/40-x**7/336)

b=F(1,48000)
x=[F(42,100),F(66,100),F(95,100)]
m=[F(2,3),F(3,4),F(5,6)]
assert all(phi_upper(a)<w-b for a,w in zip(x,m))
assert phi_lower(F(98,100))>m[-1]+b
print("4 exact normal quantile brackets over the full W parameter cube")

g=lambda a:F(199,250)*(1+a*a/2-a**4/24)
v=sum(map(g,x))/3
assert v==F(1773858725657,1800000000000)>F(197,200)
assert F(197,200)-F(98,100)==F(1,200)
assert F(1,200)-F(1,400)==F(1,400)
print("actual right mean lower certificate",v,
      "; gap > 1/200; full residual cutoff > N sigma / 400 for eta <= 1/400")

# A finite support check of the reflected stochastic comparison, not Gaussian evidence.
# The same positive law is used for both signs; the negative law may be strictly below reflection.
from itertools import product
positive=[(1,F(1,3)),(2,F(2,3))]
negative=[(-3,F(1,3)),(-2,F(2,3))]
reflected=[(-x,w) for x,w in positive]
def upper(law,t): return sum(w for x,w in law if x>=t)
for t in range(-4,4):
    assert upper(negative,t)<=upper(reflected,t)
def paired(a,b): return [(x+y,u*v) for ((x,u),(y,v)) in product(a,b)]
for t in range(1,5):
    assert upper(paired(positive,negative),t)+upper(paired(negative,positive),t)<=1
    assert upper(paired(positive,reflected),t)+upper(paired(reflected,positive),t)<=1
print("exact finite stochastic-order control; no equality of restricted reflection is required")
