#!/usr/bin/env python3
"""Exact arithmetic controls for the named A5 field and translated windows."""
from fractions import Fraction as F
from itertools import permutations


f = (-9, 25, -1, -19, 0, 1)
P = 69457


def isprime(p):
    return p >= 2 and all(p % d for d in range(2, int(p**0.5)+1))


def eval_poly(a, x):
    value = 0
    for z in reversed(a):
        value = value*x+z
    return value


def bareiss(a):
    a = [list(row) for row in a]
    sign, prev = 1, 1
    for k in range(len(a)-1):
        pivot = next((i for i in range(k, len(a)) if a[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign *= -1
        for i in range(k+1, len(a)):
            for j in range(k+1, len(a)):
                new = a[i][j]*a[k][k]-a[i][k]*a[k][j]
                assert new % prev == 0
                a[i][j] = new//prev
        for i in range(k+1, len(a)):
            a[i][k] = 0
        prev = a[k][k]
    return sign*a[-1][-1]


fp = tuple(j*f[j] for j in range(1, len(f)))
fpp = tuple(j*fp[j] for j in range(1, len(fp)))
fppp = tuple(j*fpp[j] for j in range(1, len(fpp)))
sy = [[0]*j+list(reversed(f))+[0]*(3-j) for j in range(4)]
sy += [[0]*j+list(reversed(fp))+[0]*(4-j) for j in range(5)]
assert bareiss(sy) == P**2 and isprime(P)
assert all(eval_poly(f, l)*eval_poly(f, r) < 0
           for l, r in [(-5,-4),(-2,-1),(0,F(1,2)),(F(3,4),1),(4,5)])


def mul(a, b, mod, divisor=f):
    out = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] = (out[i+j]+x*y) % mod
    d = len(divisor)-1
    for k in range(len(out)-1, d-1, -1):
        for j in range(d):
            out[k-d+j] = (out[k-d+j]-out[k]*divisor[j]) % mod
    return tuple((out+[0]*d)[:d])


def power(a, n, mod):
    out = (1,0,0,0,0)
    while n:
        if n & 1:
            out = mul(out, a, mod)
        a = mul(a, a, mod)
        n //= 2
    return out


def substitute(a, x, mod):
    h = (0,0,0,0,0)
    for c in reversed(a):
        h = mul(h, x, mod)
        h = ((h[0]+c) % mod, *h[1:])
    return h


def van(roots, mod):
    h = (1,0,0,0,0)
    for i, r in enumerate(roots):
        for s in roots[i+1:]:
            h = mul(h, tuple((x-y) % mod for x, y in zip(r,s)), mod)
    return h


x0 = (0,1,0,0,0)
assert all(eval_poly(f, i) % 2 for i in range(2))
rem02 = (0,0)
for c in reversed(f):
    rem02 = mul(rem02, (0,1), 2, divisor=(1,1,1))
    rem02 = ((rem02[0]+c) % 2, rem02[1])
assert rem02 != (0,0)
assert [a for a in range(3) if eval_poly(f,a) % 3 == 0] == [0,1]
assert all(eval_poly(fp,a) % 3 for a in [0,1])

rootsP = {a: (1 if eval_poly(fp,a) % P else 3) for a in range(P) if eval_poly(f,a) % P == 0}
assert sorted(rootsP.values()) == [1,1,3]
assert all(not(eval_poly(fpp,a) % P) and eval_poly(fppp,a) % P for a,e in rootsP.items() if e == 3)

h2 = (0,2,3,2,0)
assert substitute(f,h2,4) == (0,0,0,0,0)
orbit2 = [x0]
for _ in range(4):
    orbit2.append(substitute(orbit2[-1],h2,4))
assert substitute(orbit2[-1],h2,4) == x0 and van(orbit2,4) == (1,0,0,0,0)
classes = {"+": [], "-": []}
for p in range(3, 250):
    if not isprime(p):
        continue
    orbit = [x0]
    for _ in range(5):
        orbit.append(power(orbit[-1],p,p))
    if orbit[-1] != x0 or orbit[1] == x0:
        continue
    a = van(orbit[:5],p)
    assert a in ((P % p,0,0,0,0),((-P) % p,0,0,0,0))
    sign = "+" if a[0] == P % p else "-"
    classes[sign].append(p)
    assert van([orbit[k] for k in (0,2,4,1,3)],p) == ((-a[0]) % p,0,0,0,0)
assert all(classes.values())


# Coordinates (a,b) mean a+b*sqrt(5).
def pair_add(a,b):
    return (a[0]+b[0], a[1]+b[1])


def pair_sub(a,b):
    return (a[0]-b[0], a[1]-b[1])


U = ((3,0),(-1,0),(0,0),(F(1,2),F(1,2)),(F(1,2),-F(1,2)))
Up = U[:3]+(U[4],U[3])
V = ((4,0),(0,0),(1,0),(-1,0),(-1,0))
W = ((5,0),(1,0),(-1,0),(0,0),(0,0))
one = ((1,0),)*5
power2 = (0,0,2,4,3)
counts = (1,15,20,12,12)
N = tuple(pair_add(a,b) for a,b in zip(U,Up))
D = tuple(pair_sub(a,b) for a,b in zip(U,Up))
M = tuple(pair_add(a,pair_add(b,c)) for a,b,c in zip(U,V,W))
Mp = tuple(pair_add(a,pair_add(b,c)) for a,b,c in zip(Up,V,W))
assert tuple(pair_sub(a,b) for a,b in zip(M,Mp)) == D
assert tuple(U[i] for i in power2) == tuple(pair_sub(pair_add(a,b),c) for a,b,c in zip(one,W,U))
assert tuple(D[i] for i in power2) == tuple((-a,-b) for a,b in D)
assert sum(counts[i]*U[j][0] for i,j in enumerate(power2)) == 60
assert sum(counts[i]*U[j][1] for i,j in enumerate(power2)) == 0
assert N == ((6,0),(-2,0),(0,0),(1,0),(1,0))

perm = tuple(permutations(range(5)))
G = [g for g in perm if sum(g[i]>g[j] for i in range(5) for j in range(i+1,5)) % 2 == 0]
e = tuple(range(5))


def comp(g,h):
    return tuple(g[h[i]] for i in range(5))


def inv(g):
    return tuple(g.index(j) for j in range(5))


cycle = (1,2,3,4,0)
C = [e]
for _ in range(4):
    C.append(comp(C[-1],cycle))
D10 = [g for g in G if comp(inv(g),comp(cycle,g)) in C]
assert len(D10) == 10
representatives = (e,(1,0,3,2,4),(1,2,0,3,4),cycle,C[2])
ind = [
    F(sum(1 if h in C else -1 for g in G
          if (h := comp(inv(g),comp(r,g))) in D10),len(D10))
    for r in representatives
]
assert tuple(ind) == tuple(z[0] for z in N)
lam = ((1,0),(F(-1,4),F(1,4)),(F(-1,4),-F(1,4)),(F(-1,4),-F(1,4)),(F(-1,4),F(1,4)))
def ind_C(mult):
    # Pair inverse conjugates, which have cancelling imaginary parts.
    vals = []
    for r in representatives:
        out = (0,0)
        for g in G:
            h = comp(inv(g),comp(r,g))
            if h in C:
                out = pair_add(out,lam[(mult*C.index(h)) % 5])
        vals.append(tuple(F(c,5) for c in out))
    return tuple(vals)
assert ind_C(1) == M and ind_C(2) == Mp


# Rational interval and translate constants for the first certified N pair.
tau = F(461442507,10**9)
tau_radius = F(25,10**9)
second = F(508782538,10**9)
assert second-tau-2*tau_radius > F(1,25)
assert F(13629854,10**6)-tau-tau_radius > 12
h = F(3,4)
assert 1-(F(1,25)*h/2)**2/7 == 1-F(9,280000)
target_min = 1-(F(1,1000)*h/2)**2/6
assert target_min > 1-F(9,280000)
assert 3*2/(12*h) == F(2,3)
assert F(5,6) < target_min
print("A5 discriminant:", P**2, "ramified roots/multiplicities:", rootsP)
print("plus/minus odd 5-cycle primes tested:", classes)
print("exact C5 and D10 induction controls:", len(representatives)*3)
print("first-pair certified rational gap, near/far attenuation and detuning constants checked")

# Explicit finite mixed-width budget in the note, no prime-sum evaluation.
fact = 1
exp_lower = F(0)
for n in range(13):
    fact *= max(1,n)
    exp_lower += F(23,5)**n/fact
assert exp_lower > 96
assert 1-F(1,2)*(F(47,100)*F(23,5)/2)**2 > F(2,5)
assert 76*36//3 == 912 and 76*144//3 == 3648
H = 8192
assert F(3,4)*2/(12*F(1,2)) == F(1,4)  # factor prior to exp(v+H)/2
assert F(11,4)*2/(12*F(1,2)) == F(11,12)
assert 2/(F(1,25)*128) == F(25,64)
low_attn = 1-F(1,10**6)*(H*F(1,2)**2+(H//512)*128**2)/24
assert low_attn > F(988,1000)
assert F(11,12)**H*3648 < F(1,10**7)
assert F(1,2)**(H//8)*6 + F(1,2)**(3*H//16)*4000 < F(1,10**7)
E_S = 912*F(25,64)**(H//512)+F(1,10**6)
E_D = 3648*F(25,64)**(H//512)+F(1,10**6)
assert E_S < F(3,10000) and E_D < F(12,10000)
assert 2*(E_S+E_D)/(F(1,25)*low_attn) < F(1,10)
print("explicit mixed-width arithmetic budget: H =", H, "and ratio error < 1/10")
