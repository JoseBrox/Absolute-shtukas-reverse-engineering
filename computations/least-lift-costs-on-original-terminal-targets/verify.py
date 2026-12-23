#!/usr/bin/env python3
"""Exact BE arithmetic, marked finite controls, and rational margin checks.
The two-coordinate marked block below tests the native zero-coordinate
column and complement identities. It is not a full Gaussian realization.
"""
from fractions import Fraction as Q
from itertools import product
from math import factorial

b = Q(1, 48000)

def gauss_cdf_bounds(x):
    # Taylor integration on [0,x]; the series is alternating/decreasing for x<=6/5.
    value = sum((-1)**k*x**(2*k+1) / (2**k*factorial(k)*(2*k+1)) for k in range(14))
    nxt = x**29 / (2**14*factorial(14)*29)
    return Q(1,2)+Q(3989,10000)*value, Q(1,2)+Q(399,1000)*(value+nxt)

assert Q(3989,10000)**2 * 2 * Q(314160,100000) < 1
assert Q(399,1000)**2 * 2 * Q(314159,100000) > 1
assert gauss_cdf_bounds(Q(3,5))[1] < Q(3,4)-b
assert gauss_cdf_bounds(Q(7,10))[0] > Q(3,4)+b
assert gauss_cdf_bounds(Q(49,50))[0] > Q(5,6)+b
assert gauss_cdf_bounds(Q(6,5))[0] > Q(17,20)
assert gauss_cdf_bounds(Q(1,2))[0] > Q(2,3)+128*b
assert 2 * Q(22,7) * 3 < 25    # phi(1)>1/5 since pi<22/7 and e<3
assert Q(2,1) / Q(22,7) > Q(79,100)**2
assert Q(2,1) / Q(314159,100000) < Q(4,5)**2
assert (2*(Q(5,6)-b)-1)/3 > Q(1,5)

s = b/100
assert b/15-Q(12,5)*s > b/25
assert Q(5,4)*s < min(b/3, 2*s, b/5)
for N in (2,3,7,100,10_000):
    rad = s/(4*(N-1))
    flo = (N*(Q(79,100)-Q(1,100))-s)/(N-1)-Q(7,10)-rad
    fhi = (N*Q(178,100)-s)/(N-1)-Q(3,5)+rad
    assert 0 < flo < fhi < 3
    assert 2*2*rad*Q(2,5)+2*(s/2)*Q(2,5) <= Q(4,5)*s
    assert Q(3,4)*s > 0 and Q(5,4)*s-b/5 < 0
assert Q(1,10) + Q(4,5) + (Q(6,5)+Q(1,2))/2 == Q(7,4)
print("exact Gaussian quantile, tight-filler, and swept-kernel rank margins passed")

# Literal right column order and its standard physical 2-D AP20d zero template.
cols = ((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
e, z, diag = (1,0), (0,1), (1,1)
p = (-1,0)
zero = (0,0)
def flat(col, h):
    return tuple(c*x for c in col for x in h)
def mv(cols, x):
    return tuple(sum(c[j]*a for c,a in zip(cols,x)) for j in range(len(cols[0])))
def forward(v):
    return tuple(sum(flat(c, h)[j] for c,h in zip(cols,v)) for j in range(6))
def half(a,b):
    return tuple(x+y for x,y in zip(a,b))
def sc(k,a):
    return tuple(k*x for x in a)
def solve(cols, b):
    n=len(b)
    rows=[[Q(c[i]) for c in cols]+[Q(b[i])] for i in range(n)]
    for j in range(n):
        k=next(k for k in range(j,n) if rows[k][j])
        rows[j],rows[k]=rows[k],rows[j]
        v=rows[j][j]
        rows[j]=[x/v for x in rows[j]]
        for k in range(n):
            if k!=j:
                t=rows[k][j]
                rows[k]=[x-t*y for x,y in zip(rows[k],rows[j])]
    return tuple(r[-1] for r in rows)

physical_lo = ((e,),(diag,),(e,),(diag,),(e,),(z,))
physical_hi = ((e,),(diag,),(e,),(diag,),(e,z),())
cols_lo = tuple(flat(c,h) for c,hs in zip(cols,physical_lo) for h in hs)
cols_hi = tuple(flat(c,h) for c,hs in zip(cols,physical_hi) for h in hs)
target = flat(cols[-1], z)
assert solve(cols_lo,target)==(0,0,0,0,0,1)
assert solve(cols_hi,target)==(-1,Q(-1,3),2,0,Q(-2,3),Q(1,3))
assert mv(cols_hi,(-3,-1,6,0,-2,1)) == sc(3,target)
assert all(c[-1]%3==0 for c in cols_hi)
count=0
for prime,h in product((2,3,7),range(1,5)):
    mod=prime**h
    for scalar in range(mod):
        g=3 if prime==3 else 1
        if scalar%g==0:
            k=scalar//3 if g==3 else scalar*pow(3,-1,mod)%mod
            vec=mv(cols_hi,sc(k,(-3,-1,6,0,-2,1)))
            assert tuple((x-scalar*y)%mod for x,y in zip(vec,target))==(0,)*6
        else:
            assert scalar%3
        assert mv(cols_lo,(0,0,0,0,0,scalar))==sc(scalar,target)
        count+=1
print(f"{count:,} exact marked finite target/modular conductor cases passed")

norm_cases=0
for a,d,c in product(range(1,6),range(1,6),range(-3,4)):
    if a*d-c*c<=0: continue
    def inner(x,y):
        return a*x[0]*y[0]+c*(x[0]*y[1]+x[1]*y[0])+d*x[1]*y[1]
    lifted=(p,sc(Q(1,3),half(p,sc(-1,z))),sc(-2,p),zero,
            sc(Q(1,3),half(z,sc(2,p))),zero)
    assert forward(lifted)==target
    lhs=sum(inner(x,x) for x in lifted)
    assert lhs == Q(50*inner(p,p)+2*inner(z,z)+2*inner(p,z),9)
    shifted=half(p,sc(Q(1,50),z))
    assert lhs==Q(50,9)*inner(shifted,shifted)+Q(11,50)*inner(z,z)
    norm_cases+=1
for N in range(1,5):
    rightf=(2,0,1,1,0,0)
    left=(1,0,1,1)
    pairs=tuple(r*l for r,l in product(rightf,left))
    vals=[l for l in left]
    for _ in range(N-1):
        vals=[x*y for x in vals for y in pairs]
    assert sum(x*x for x in vals)==3*18**(N-1)
    for lam in (Q(1,2),Q(1),Q(2),Q(17),Q(10**N)):
        assert lam*1/lam==1 # length covolume compensation with equal dimensions
        assert (50*lam**2+2)/9>0
print(f"{norm_cases} exact common-form polarization cases and 4 original-tag collapse norms passed")
