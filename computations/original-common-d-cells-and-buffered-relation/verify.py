#!/usr/bin/env python3
"""Exact arithmetic controls for the AP27CS grade proof; not a simulation of native ranks."""
from fractions import Fraction as Q
from itertools import product

def dot(a,b): return sum(t*s for t,s in zip(a,b))
def overlap(s,t):
    l,r=max(s[0],t[0]),min(s[1],t[1])
    return (l,r) if l<r else None
def integral_abs_affine(A,B,h):
    root=B/A
    grid=[Q(0)]+([root] if 0<root<h else [])+[h]
    return sum((r-l)*(abs(A*l-B)+abs(A*r-B))/2 for l,r in zip(grid,grid[1:]))
cnt0=0
for n in (1,2,3,4):
    D=[1]*(2*n)
    for ws in product(range(-2,3),repeat=n):
        X=[z for w in ws for z in (w,-w)]
        assert dot(D,X)==0
        assert dot(X,X)==2*sum(w*w for w in ws)
        for i in range(n):
            right=[w if j//2==i else 0 for j,w in enumerate(X)]
            left=[w if j//2!=i else 0 for j,w in enumerate(X)]
            assert dot(right,left)==dot(D,right)==dot(D,left)==0
        cnt0+=1
cnt1=0
for A,h in product((Q(2),Q(3),Q(7)),(Q(1,7),Q(4,5),Q(3,2))):
    for k in range(-10,11):
        B=A*h*Q(k,10)
        value=integral_abs_affine(A,B,h)
        assert value>=A*h*h/4
        assert (value==A*h*h/4)==(k==5)
        cnt1+=1
cnt2=0
for a0,b0,a1,b1 in product(range(-2,3),repeat=4):
    a,b,c,d=(Q(x,5) for x in (a0,b0,a1,b1))
    if not (a<b and c<d and a<c): continue
    shared=overlap((a,b),(c,d))
    if shared is None: continue
    l,r=shared
    for A,u in product((Q(1),Q(7,4)),(Q(-5,12),Q(1,3))):
        for i in range(5):
            x=l+(r-l)*Q(i,5)
            first,second=u-A*(x-a),u-A*(x-c)
            assert second-first==A*(c-a)>0
            assert l<=x<r
            for y in (Q(-3),Q(5),u-A*(b-a)-1,u+A*(d-c)+1):
                if abs(y-u)>max(A*(b-a),A*(d-c)):
                    assert (y>=first)==(y>=second)==(y>=u)
            cnt2+=1
# Exact margins implied by CM's original delta, s and Delta brackets.
sigma=Q(1); Delta=sigma/48000; delta=Delta/101; s=delta/100
assert delta-5*s/4==79*delta/80
assert Delta/2-delta-5*s/4>Q(48,100)*Delta
assert Q(95,100)*sigma-Q(44,100)*sigma-4*delta-5*s/4>sigma/2
print(f"{cnt0} balanced covariances, {cnt1} exact affine area inequalities, and {cnt2} shared-grade interval/strict-buffer checks PASS.")
print("Original CM strict right margins follow with exact rational brackets; positive Gaussian ranks are proved analytically.")
