"""Finite exact arithmetic checks for the two packet-plane quadratic criteria."""
from fractions import Fraction as F
from itertools import accumulate
from math import comb

def vertices(n):
    return {x for x in accumulate(F(comb(n,j),2**n) for j in range(n+1))
            if x <= F(1,2)}

def R(n,s):
    value = F(0)
    for j in range(n+1):
        m=min(s,F(comb(n,j),2**n))
        value+=m*(n-2*j)
        s-=m
        if not s:
            break
    return value

def small_log(q):
    assert 1 <= q <= 2
    x=(q-1)/(q+1)
    n=24
    l=2*sum(x**(2*j+1)/(2*j+1) for j in range(n))
    return l,l+2*x**(2*n+1)/((2*n+1)*(1-x*x))

L2,U2=small_log(F(2))

def logI(q):
    assert q >= 1
    k=0
    while q>2:
        q/=2
        k+=1
    l,u=small_log(q)
    return l+k*L2,u+k*U2

def entropyI(s):
    l,u=logI(1/s)
    v,w=logI(1/(1-s))
    return s*l+(1-s)*v,s*u+(1-s)*w

l43,u43=logI(F(4,3))
assert len(vertices(36)) == 18
for s in vertices(36):
    assert u43*R(36,s) < entropyI(s)[0]
assert l43*R(37,F(1,2)) > U2

k=5
cuts=set.union(*[vertices(i) for i in range(1,k+1)])
assert len(cuts)==7
def avg(k,s):
    return sum(comb(k,i)*2**(k-i)*R(i,s) for i in range(k+1))/3**k
m=F(1895,1944)
for s in cuts:
    assert 2*avg(5,s) <= m*4*s*(1-s)
assert 2*avg(5,F(1,2)) == m
assert 2*avg(6,F(1,2)) == F(233,216) > 1

print("Hexagonal metric: passed all 18 vertices for 36; threshold fails at 37.")
print("Omitted-axis method: passed all seven vertices at 5; threshold fails at 6.")
