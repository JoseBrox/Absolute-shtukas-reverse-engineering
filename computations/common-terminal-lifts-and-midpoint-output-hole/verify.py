#!/usr/bin/env python3
"""BG: exact margins, native finite marked controls and full quotient constants."""
from fractions import Fraction as Q
from itertools import product
from math import factorial, prod

b = Q(1,48000)
d = b
s = d/1000

def norm_cdf_bounds(x):
    term = sum((-1)**k*x**(2*k+1)/(2**k*factorial(k)*(2*k+1)) for k in range(14))
    nxt = x**29/(2**14*factorial(14)*29)
    return Q(1,2)+Q(3989,10000)*term, Q(1,2)+Q(399,1000)*(term+nxt)

assert Q(3989,10000)**2 * 2*Q(314160,100000) < 1
assert Q(399,1000)**2 * 2*Q(314159,100000) > 1
assert norm_cdf_bounds(Q(3,5))[1] < Q(3,4)-b
assert norm_cdf_bounds(Q(7,10))[0] > Q(3,4)+b
assert norm_cdf_bounds(Q(49,50))[0] > Q(5,6)+b
assert Q(2,1) / Q(22,7) > Q(79,100)**2
assert Q(2,1) / Q(314159,100000) < Q(4,5)**2
assert 2*Q(22,7)*3 < 25
# These two derivative bounds apply to every physical level on the true path.
assert (2*(Q(5,6)-b)-1)/3 > Q(1,5)
assert Q(1,1)/(3-1) == Q(1,2)
assert (Q(3,20)-Q(1,20))*d/5-Q(8,5)*s > d/60
assert d/5-Q(5,4)*s > 3*d/20
assert Q(3,4)*s > 0 and Q(5,4)*s < 2*s
assert Q(5,24)-3*d>d
for N in (2,3,7,100,10_000):
    rad = s/(4*(N-1))
    flo = (N*Q(78,100)-s)/(N-1)-Q(7,10)-rad
    fhi = (N*Q(178,100)-s)/(N-1)-Q(3,5)+rad
    assert 0 < flo < fhi < 3
print("exact Gaussian quantile, common original cutoff, and rank margins passed")

# Check envelope and detector ordering over rational slope/shift extremes.
# The analytic derivative proof, not this grid, applies it to the full W path.
detector_cases = 0
for slope, dt3, res0 in product((Q(1,5),Q(1,4),Q(1,3),Q(1,2)),
                               (d*k/16 for k in range(17)),
                               (3*s/4,s,5*s/4)):
    # Terminal minus-level is zero in these translated coordinates.
    dt2 = slope*dt3
    res = res0+dt2-slope*d
    assert dt3-res > 3*d/20
    threshold = dt3+res
    assert -d < threshold < 2*d
    # Representative positive-detector-slab differences for nearby distinct marks.
    next_threshold = dt3+d/31+res+slope*d/31
    assert (threshold+next_threshold)/2 > threshold
    assert (threshold+next_threshold)/2 < next_threshold
    detector_cases += 1
print(f"{detector_cases} rational residual and detector-order controls passed")

R = ((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
qs = (2,3,7,2,3,7)
cols = [[x*y for x in r for y in l] for r,q in zip(R,qs)
        for l in ((1,0),(0,1),(1,1),(1,q))]
G = [[sum(c[i]*c[j] for c in cols) for j in range(6)] for i in range(6)]
cf = (1,0,1,0,1,0)
ca = (0,0,0,0,1,0)
a = [[Q(x) for x in G[i]+[cf[i],ca[i]]] for i in range(6)]
piv = []
for j in range(6):
    p = a[j][j]
    piv.append(p)
    a[j] = [x/p for x in a[j]]
    for k in range(6):
        if k != j:
            v = a[k][j]
            a[k] = [x-v*y for x,y in zip(a[k],a[j])]
assert prod(piv) == 116871536
f = sum(v*a[k][6] for k,v in enumerate(cf))
c = sum(v*a[k][7] for k,v in enumerate(ca))
assert f == Q(4160763,29217884) and c == Q(2765979,29217884)
print("24 original coefficient columns and both exact full uncut quotient factors passed")

def add(x,y):
    return tuple(a+b for a,b in zip(x,y))
def sc(k,x):
    return tuple(k*a for a in x)
def dot(x,y):
    return sum(a*b for a,b in zip(x,y))
def count_sq(h):
    x,y=h[:3],h[3:]
    v=add(x,sc(-1,y))
    return dot(v,v)+dot(y,y)
def physical_rows(v):
    return tuple(tuple(sum(R[k][i]*v[k][j] for k in range(6)) for j in range(6))
                 for i in range(3))

ncase=0
for bits in product(range(2),repeat=3):
    for u in product(range(-2,3),repeat=3):
        if not any(u): continue
        ju=tuple(c*x for c,x in zip(bits,u))
        z=(0,0,0)+u
        p=add(ju,sc(-1,u))+ju
        ze=(0,)*6
        v=(p,sc(Q(1,3),add(p,sc(-1,z))),sc(-2,p),ze,
           sc(Q(1,3),add(z,sc(2,p))),ze)
        assert physical_rows(v)==(ze,ze,z)
        sq=sum(count_sq(h) for h in v)
        assert sq==(Q(28,9)*count_sq(z)+Q(52,9)*dot(ju,ju))
        assert Q(28,9)*count_sq(z)<=sq<=6*count_sq(z)
        assert all(y.denominator==1 for h in v for y in sc(3,h))
        ncase+=1
# Native high terminal projection test on one actual zero-coordinate column block:
# c at the earlier U1 has zero terminal cut, f is absent on D, e reads with 3.
rows=0
for prime,h in product((2,3,7),range(1,5)):
    mod=prime**h
    got={(3*k)%mod for k in range(mod)}
    expected={k for k in range(mod) if prime!=3 or k%3==0}
    assert got==expected
    rows+=len(got)
print(f"{ncase} exact marked counting/section controls and {rows} reduced conductor residues passed")
