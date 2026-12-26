#!/usr/bin/env python3
"""Exact finite controls for AP28Q exterior duals; no native Hilbert model."""
import hashlib
import itertools
import json
import math
import sys
from fractions import Fraction as F

PINS = {
    "w": (23524, "23500ac643ad78f3c61a31a877abf1d0883812a22057a87634ac421b3f22a8b1"),
    "d": (20853, "c4abeadd0426a00c46233ca5712f9c36b1042642a8f61aa0f33cb00cc68d284e"),
    "j": (23432, "4c8f3a525459ba54e687c524b9ab3920cbaf9e98badddade9d66cce2c785da03"),
    "x": (30877, "b8a87c803714fdca5fd6cd2e0aa1681dd0d0543ddb274bbcc42eb1e3d48ec915"),
    "e": (4906, "a0f87a69f733532ee1e908051f3263ca9acdf6d6f95c96fc7bcf7f767b9c59de"),
    "h": (16632, "2e842d2565c04fe78bbd36e1189faf8e63e26b27bdc569e61d62fa02dd1a5d92"),
    "o": (15383, "1cd606bebc1a2b1da795d1c3ed8c468416e550e17a6e70f9a991ed9a7260314c"),
    "p": (17077, "ba6fa7d2cc4f3a8c4e1210062b8570729866b6aef18fa7a94890ab7a7f6c77cc"),
}
src = {k:v.encode() for k,v in json.load(sys.stdin).items()}
assert {k:(len(v),hashlib.sha256(v).hexdigest()) for k,v in src.items()} == PINS

def atan_bounds(x):
    lo=sum(((-1)**j*x**(2*j+1)/(2*j+1) for j in range(12)), F(0))
    return lo,lo+x**25/25
al,au=atan_bounds(F(1,5)); bl,bu=atan_bounds(F(1,239))
pi_l,pi_u=16*al-4*bu,16*au-4*bl
c_l,c_u=F(3989,10000),F(399,1000)
assert 2*pi_u*c_l*c_l<1<2*pi_l*c_u*c_u
assert 2*pi_u<(F(63,25))**2 and 2/pi_l<F(4,5)**2
def cdf_bounds(x):
    s=F(0); p=F(1)
    for j in range(14):
        s+=p*x/(2*j+1)
        p*=-x*x/(2*(j+1))
    return F(1,2)+c_l*s,F(1,2)+c_u*(s+p*x/29)
b=F(1,48000)
assert cdf_bounds(F(2,5))[1]<F(2,3)-b
assert cdf_bounds(F(9,20))[0]>F(2,3)+b
assert cdf_bounds(F(33,50))[1]<F(3,4)-b
assert cdf_bounds(F(7,10))[0]>F(3,4)+b
assert cdf_bounds(F(1))[0]>F(5,6)+b
assert F(17,480)*F(63,25)<F(9,100)
assert F(8,7)*F(63,25)*256*b<F(1,50)
mu=(F(29,10)+F(5,6)-F(1,50))/3
alpha=F(9,100)+F(4,5)+F(1,5)*(F(36,25)+F(1,4))
assert (mu,alpha,mu-alpha)==(F(557,450),F(307,250),F(11,1125))
assert mu-alpha>F(1,200)
assert 2*F(1,200)**2/8**2==F(1,1280000)

right=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
qs=(2,3,7,2,3,7)
b1,e1,b2,e2,b3,e3=right
assert (b2[0]*b3[1]-b2[1]*b3[0])==-1
# Unique functional on the quotient: value 1 on b2 and zero on b3.
assert [v[1] for v in right]==[2,0,1,1,0,0]
assert [v[2] for v in right]==[0,0,1,0,3,1]
assert sum(v[1]**2 for v in right)==6
assert sum(v[2]**2 for v in right)==11
corners=0
for m in range(1,9):
    for word in itertools.product((b2,b3),repeat=m):
        assert math.prod(v[1] for v in word)==int(all(v==b2 for v in word))
        corners+=1

r=F(1,192000000)
assert F(1)-F(2,5)+F(5,2)*r+r/16384<F(61,100)
assert 3*F(21,100)>F(61,100) and F(66,50)>F(61,100)
assert 2*(F(19,10)-1)>F(61,100)
assert 2*(r+r/16384)<F(21,100)
polynomial=0
for m in range(1,11):
    found=0
    for word in itertools.product((0,1,2),repeat=m):
        # Classes max / slightly slower plus / opposite minus;
        # use the proven conservative lower deficits.
        df=sum((F(0),F(21,100),F(132,100))[t] for t in word)
        if df<F(61,100):
            found+=4**word.count(1)
    assert found==sum(math.comb(m,j)*4**j for j in range(min(m,2)+1))
    polynomial+=1
forced=0
for x,t in itertools.product(range(-5,6),repeat=2):
    A=B=C=D=0; E=-x; Fslot=t+3*x
    assert (A+B+C+E,2*A+C+D,C+3*E+Fslot)==(-x,0,t)
    forced+=1

def G(q): return 3, 1+q, 2+q*q
def W(terms):
    return tuple(sum(w*G(q)[i] for w,q in terms) for i in range(3))
def cost(q,t):
    a,b,d=G(q)
    return a-2*b*t+d*t*t
def opt(terms):
    a,b,d=W(terms)
    return F(b,d), F(a)-F(b*b,d)
assert W(((5,2),(1,7)))==(18,23,81)
assert opt(((5,2),(1,7)))==(F(23,81),F(929,81))
assert W(((2,7),(9,3)))==(33,52,201)
assert opt(((2,7),(9,3)))==(F(52,201),F(3929,201))
assert max(cost(q,F(2,9)) for q in set(qs))==F(53,27)
assert cost(3,F(4,11))==F(17,11)
assert cost(7,F(8,51))==F(89,51)
assert 4*cost(2,F(8,51))/cost(7,F(8,51))==F(7652,1513)

print("Exact W/DC/DJ/EX and accepted AP28E/H/O pins")
print("Directed Gaussian, genuine right margins and left admission gap: exact")
print(f"{corners} original filler high-corner quotient controls")
print(f"{polynomial} visible right-deficit polynomial controls")
print(f"{forced} forced paid-row controls and exact original left-dual Grams")
print("Finite algebra only; no held-target saturation or uniform full ratio inferred")
