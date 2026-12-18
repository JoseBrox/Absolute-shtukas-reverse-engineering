"""Exact core shutter coordinates, rational sign margins, and local slope checks."""
from fractions import Fraction as F
from itertools import product

from check_asymmetric_hidden_phase import p,A,c
from check_tail_visible_phase import eps,sigp

assert F(405,1000)<p[0]<=p[1]<F(406,1000)
assert F(2,5)<A[0] and eps[1]<F(19,100) and sigp[0]>F(16,25)
assert 1+F(3,20)*10-F(3,20)**2/2>2
assert F(2,5)*(F(28,100)*64-F(5,2)) > 2*F(19,100)*(16-F(3,20))
assert F(2,5)*(F(28,100)*99-F(5,2)) > 2*F(19,100)*(23-F(3,20))
assert F(1,4)*F(19,100)==F(19,400)
for y,x in [(65,F(223,10)),(100,F(69,2))]:
    assert x-F(4,5)*p[1]*(y+1)-F(19,400)>F(81,100)
    assert (F(2,5)*p[0]+F(1,5))*y-x-F(19,400)>F(81,100)
assert 1+F(81,100)**2/4>F(1,1)/F(86,100)
assert F(99,100)*(F(14,100)-2*F(31,1000))-F(1,100)>F(1,16)
assert 2*F(31,1000)+F(19,400)/(F(16,25)*F(12,5))<F(1,10)
assert F(8,3)**3*(1+F(23,25)+F(23,25)**2/2)>40
assert F(8,3)**3*(1+F(1,8))>20
assert F(1,100)+F(2,100)+F(1,4096)<F(31,1000)
assert F(5,2)**4>2**5
assert 2*F(4,3)*(sigp[1]+eps[1])<3
assert F(1,25)-F(6,4096)>F(1,30)
assert c[1]-A[0]+F(6,4096)<-F(1,30)

# Exact representative quantile-cell pattern. These are stationary labels,
# not evaluations of Gaussian inverse CDFs. The disjoint orbit arithmetic
# depends only on J and separate lane signs and their amplitudes.
cells=[]
for a,b in [(10,16),(17,23)]:
    for i in range((b-a)*20):
        r=a+F(i,20)
        z=r+F(1,40)
        cells.extend([(z,r-F(19,100)),(-z,r-F(17,100))])
assert len({u for z,u in cells})==len(cells)
assert len({z for z,u in cells})==len(cells)
assert all(F(3,20)<=abs(z)-u<=F(1,4) for z,u in cells)

def orbit(h,z):
    for v,u in cells:
        if (abs(h)<=8 and z==v) or (abs(h)==u and abs(z)<=8):
            return v,u
    return None

def phase_pair(h,z,d,enabled):
    box=orbit(h,z)
    if box is None or not enabled:return h,z
    v,u=box
    if abs(h)<=8:return d*u,h
    if h==d*u:return z,v
    return h,z

def B_shift(h,z,j):
    return 0 if orbit(h,z) is not None else j//2

# Test every forward and inverse point with representative small-coordinate
# labels and both contrast signs. A phase-invariant orbit is the key fact.
for v,u in cells:
    for w,d in product((-8,0,8),(-1,1)):
        for pair in [(w,v),(u,w),(-u,w)]:
            nxt=phase_pair(*pair,d,True)
            assert phase_pair(*nxt,d,True)==pair
            assert orbit(*pair)==orbit(*nxt)==(v,u)
            assert B_shift(*pair,63)==B_shift(*nxt,63)==0
            assert max(map(abs,pair))>9
for pair in [(0,9),(9,0),(0,24),(24,0)]:
    assert B_shift(*pair,63)==31

print("Core interval capacities, shutter orbit invariance, both rank margins, and covariance radii checked exactly.")

def exp_lower(x,m=15):
    from math import factorial
    return sum(x**j/F(factorial(j)) for j in range(m+1))

assert 1+F(3,20)*6-F(3,20)**2/2>F(1,1) # capacity certified below
assert exp_lower(F(3,20)*6-F(3,20)**2/2)>2
qz=F(189,100)
assert qz**2*F(9,10)<F(9,5)**2
assert 2/(F(12,5)*qz*exp_lower(qz**2/2))<F(74,1000)
assert 1/(F(12,5)*F(9,5)*exp_lower(F(9,5)**2/2))<F(46,1000)
assert 2/(F(12,5)*4*exp_lower(F(8)))<F(1,10000)
assert F(2,5)*(F(28,100)*40-F(9,5))>2*F(19,100)*(10-F(3,20))
assert (F(55,4)-F(4,5)*p[1]*41-F(19,400))**2>2*F(27,100)**2
assert ((F(2,5)*p[0]+F(1,5))*40-F(55,4)-F(19,400))**2>2*F(48,100)**2
assert (1-F(48,100)**2/2)/F(251,100)>F(35,100)
assert F(999,1000)*(F(35,100)*(F(27,100)+F(48,100))-2*F(1202,10000))-F(1,1000)>F(1,50)
assert F(19,100)*14+2*sigp[1]<4
assert F(1957,720)**16 * exp_lower(F(41,50)) > 16_000_000
assert F(1,25)-2*(F(3,4096)+F(2,1000))>F(1,30)
print("Shallower signed Y=40 cuts and conditional L² shutter radius checked.")
