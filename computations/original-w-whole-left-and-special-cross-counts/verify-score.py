from fractions import Fraction as F
from math import factorial

def atan_bounds(x, n):
    t = sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(n))
    nxt = (-1)**n*x**(2*n+1)/(2*n+1)
    return min(t,t+nxt),max(t,t+nxt)

a,b=atan_bounds(F(1,5),18)
c,d=atan_bounds(F(1,239),10)
pi0,pi1=16*a-4*d,16*b-4*c
c0,c1=F(3989422803,10**10),F(3989422805,10**10)
assert 2*pi1*c0*c0<1<2*pi0*c1*c1
assert F(797,1000)**2*pi1<2

def cdf(x):
    t = sum((-1)**k*x**(2*k+1)/(2**k*factorial(k)*(2*k+1)) for k in range(20))
    nxt=x**41/(2**20*factorial(20)*41)
    return F(1,2)+c0*t,F(1,2)+c1*(t+nxt)

for l,u,p in (("1.03","1.04",F(408,480)),("1","1.01",F(404,480)),
              (".96",".97",F(400,480))):
    assert cdf(F(l))[1]<p<cdf(F(u))[0]
assert cdf(F(".42"))[1] < F(2,3)-F(128,48000)
assert cdf(F(".44"))[0] > F(2,3)+F(128,48000)
h=lambda x:1+x*x/2-x**4/24
lower = F(".797")*(h(F(".96"))+h(F(".42")))/2+F(".03")-F(".01")
assert lower==F(102115713697,10**11)>F("1.02")
a=(51,-8,43,-5)
bprime=(51,8,43,91)
ep=F("0.001")
w=[(u*u+ep*ep*v*v)/2601 for u,v in zip(a,bprime)]
S=sum(w)
alpha=F(89,51)
rel=S/alpha-1
assert rel==F(853,302600000)
guards=tuple(map(F,("4.16","-3.96","-3.37","3.59")))
assert max(guards)-min(guards)<9
mu=sum(u*v for u,v in zip(w,guards))/S
assert mu==F(221268703219,226950639750)
assert rel+F(".001")*(mu-F("1.02"))+81*F(".001")**2/8 < -F(1,40000)

for q in (2,3,7):
    n=(51,-8,43,51-8*q)
    b=(51,8,43,43+(q-1)*8)
    assert sum((u*u+ep*ep*v*v)/2601 for u,v in zip(n,b))<16
assert F(1)/(1-F(".00796"))<2
print("W guard brackets: A1/A2/A3 and all V verified with rational Gaussian bounds")
print("same whole-left q=7 operator weights; left cutoff >1.02; Chernoff saving >1/40000")
print("three active q controls and both finite nonfiller weights verified")
