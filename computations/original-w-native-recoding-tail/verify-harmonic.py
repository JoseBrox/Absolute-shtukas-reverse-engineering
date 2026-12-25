#!/usr/bin/env python3
"""Exact finite controls for native harmonic recoding. Not a Gaussian count."""
import hashlib
import itertools
import json
import math
import sys
from collections import Counter
from fractions import Fraction as F

PINS = {
    "w": (23524, "23500ac643ad78f3c61a31a877abf1d0883812a22057a87634ac421b3f22a8b1"),
    "a": (28523, "01966c98e9d0ca3c69cb9c0e685e92dd90e4f00a3356dede5c0a3ef8a35931ce"),
    "h": (16632, "2e842d2565c04fe78bbd36e1189faf8e63e26b27bdc569e61d62fa02dd1a5d92"),
    "r": (20992, "4b7d2b247a069c5e03e4acc8daefa18f059bbb56d84e8061a2d93ae7a60caea0"),
    "i": (9463, "eef0f19635f4aee4301f5a12b52364acbdde651c68cab7ce8358c091ed600e3e"),
}
src = {k: v.encode() for k,v in json.load(sys.stdin).items()}
assert {k:(len(v),hashlib.sha256(v).hexdigest()) for k,v in src.items()} == PINS

def mul(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*b)) for row in a)
def trans(a): return tuple(zip(*a))
def action(a,b): return tuple(sum(x*y for x,y in zip(row,b)) for row in a)
def det(a): return a[0][0]*a[1][1]-a[0][1]*a[1][0]

bits=0
for x,y in itertools.product((0,1), repeat=2):
    xp,yp=x,x^y
    assert (xp,yp,xp^yp)==(x,x^y,y)
    assert (xp,xp^yp)==(x,y)
    bits+=1
# Actual AP20d zero-chart lines and the actual (23) matrix on their
# standard factor. Adapt to the earlier split (U1,U3) before counting.
g=((1,-1),(0,-1))
j=((1,1),(0,1))
inv=((1,-1),(0,1))
b=mul(mul(inv,g),j)
assert b==((1,1),(0,-1)) and mul(b,b)==((1,0),(0,1))
assert action(g,(1,0))==(1,0)
assert action(g,(0,1))==(-1,-1)
assert action(g,(1,1))==(0,-1)
gram=mul(trans(b),b)
assert gram==((1,1),(1,2)) and det(gram)==1
# Roots of z^2-3z+1 are phi^2,phi^-2: singular logs +/-log(phi).

harmonic=0
for m in (1,2,3,5,8,16,31,64,100,122,512,1024,3000):
    c=[math.isqrt(m//h) for h in range(1,m+1)]
    S=sum(x*x for x in c)
    for h,z in enumerate(c,1):
        err=m-h*z*z
        assert err>=0 and err*err<=4*m*h
    for q in (2,3,4,5,9):
        cc=[z for z in c for _ in range(q)]
        assert all(x>=y for x,y in zip(cc,cc[1:]))
        dot=sum(x*y for x,y in zip(c,cc))
        assert dot*dot<=q*S*S and sum(z*z for z in cc)==q*S
        u=math.isqrt(q)
        if u*u==q:
            # Padded c versus q copies of c/u, with common squared unit qS.
            num=sum((u*(c[i] if i<m else 0)-cc[i])**2 for i in range(q*m))
            assert F(num,q*S)==2-F(2*dot,u*S)
        for i in range(1,m+1):
            j=q*((i+q-1)//q)
            gap=F(j-i,2*i)
            if gap<1:
                assert F(i,j)>=(1-gap)**2  # 1-sqrt(i/j) <= gap
        harmonic+=1

# Pure finite grade-enumeration fixture with integral log units log(phi).
# One total grade uses the zero-chart plane, the other its square product.
# It tests conditional symmetry under two simultaneous genuine total cuts as
# algebra, not a local model for the Gaussian W diagram.
atoms=((-1,-1),(-1,1),(1,-2),(1,0),(1,0),(1,2))
assert sum(l for d,l in atoms)==sum(d*l for d,l in atoms)==0
common=0
for m,q in itertools.product((1,2,3,4),(2,3,4)):
    c=[math.isqrt(m//h) for h in range(1,m+1)]
    S=sum(z*z for z in c)
    a=c+[0]*(q*m-m)
    b=[z for z in c for _ in range(q)]
    h=Counter({(0,0,0,0):1})
    for ah,bh in zip(a,b):
        new=Counter()
        for (u,v,xa,xb),r in h.items():
            for d,ell in atoms:
                new[u+ah*d,v+bh*d,xa+(ell if ah else 0),xb+ell]+=r
        h=new
    assert sum(h.values())==6**(q*m)
    for scale in (1,2,3):
        La,Lb=Counter(),Counter()
        for (u,v,xa,xb),mass in h.items():
            if u*u<=scale*scale*S and v*v<=scale*scale*q*S:
                La[xa]+=mass
                Lb[xb]+=mass
        assert sum(La.values())==sum(Lb.values())
        assert all(La[x]==La[-x] for x in La) and all(Lb[x]==Lb[-x] for x in Lb)
        assert sum(x*r for x,r in La.items())==sum(x*r for x,r in Lb.items())==0
        common+=1

# Actual AP28H relative earlier marks a0 - 3r/2, a0 + 3r/2.
# Rational bounds enclose the non-rational sqrt for all tested q.
cut_controls=0
for r,q in itertools.product((F(1,192000000),F(1,96000000),F(3,192000000)),
                             (2,3,4,5,7,9,16)):
    A,B=-3*r/2,3*r/2
    hi=F(3,4)
    assert hi*hi>F(1,q)
    eps=(B-A)/16
    assert 2*hi*eps<(1-hi)*(B-A)
    for alpha in (F(0),F(1,4),F(1,2),hi):
        assert (1-alpha)*A+alpha*eps<(1-alpha)*B-alpha*eps
        cut_controls+=1
print("W, AP-006.13b, AP28H, physical recoding and AP28I: exact pins")
print(f"{bits} literal bit actions and the actual signed zero-chart involution")
print(f"{harmonic} harmonic coefficient and exact copied-norm controls")
print(f"{common} conditional two-total tensor rank controls")
print(f"{cut_controls} original relative marked interval incompatibility controls")
print("finite controls only; no faithful refining Gaussian count constructed")
