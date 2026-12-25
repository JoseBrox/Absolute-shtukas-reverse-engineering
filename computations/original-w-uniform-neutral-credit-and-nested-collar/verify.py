from fractions import Fraction as Q
from itertools import product
from math import gcd

def ceil(x):
    return -(-x.numerator // x.denominator)

# The gaussian inequalities themselves are elementary analytic inputs to the proof.
# These assertions check the exact comparisons on their rational bounds.
beta = Q(9, 10**13)
w_b = Q(1,768000000)
w_a = Q(1,10**60)
r = 4*w_b
delta = w_a
eta = delta/32
assert r == Q(1,48000*1000*4)
assert delta < r/64 and eta < min(r,delta)/16
assert Q(65,32)**2 < 9*Q(15,16)
assert Q(1,3*3**5) > Q(1,1000)
assert 224000*49*33 < 4*10**8
assert Q(1,2**2047) < Q(1,10**612)
assert 2**10 > 10**3

size_checks = 0
for w in (w_a,w_b,Q(1),Q(1,10),Q(1,100),Q(19,100),Q(1,37)):
    m,l = ceil(48/w),ceil(32/w)
    assert Q(6,m) <= w/8 and Q(4,l) <= w/8
    assert m*l <= 49*33/w**2
    assert beta*w/(224000*m*l) > beta*w**3/(4*10**8)
    for d, seed_i, seed_j, shift in product(
        (Q(1,4),Q(1,2),Q(1)), (Q(-10),Q(-4)), (Q(0),Q(4)),
        (-w/8,Q(0),w/8)):
        lam = d/(seed_j-seed_i)
        assert Q(1,56) <= lam <= Q(1,4)
        assert abs(shift) + w/16 < w/(2*lam)
        c = seed_j + shift
        assert abs(c) <= Q(33,8)
        assert (1+lam*abs(c))**2 < 9*(1-lam**2)
        size_checks += 1

assert w_b > Q(1,10**10)
def bound(w):
    return beta*w**3/(4*10**8)
assert bound(Q(1,10**10)) == Q(9,4*10**51)
assert bound(w_a) == Q(9,4*10**201)
assert bound(w_b) - Q(1,10**612) - Q(8,5)*delta > Q(1,10**52)
assert bound(w_a) - Q(1,10**612) > Q(1,10**202)
assert Q(5,6)*r < Q(17,30)*2*r
assert all(Q(2,5)*m < Q(1,48000)
           for m in (Q(5,2)*r,2*r,Q(1,96000)))

# EC endpoint checks at both actual spectator endpoints and the center.
geometry_checks = 0
for theta in (-eta/8,Q(0),eta/8):
    h12=(-3*r/2-theta,-r/2+theta)
    h23=(-r/2-delta-theta,-r/2+theta)
    h34=(-r/2-delta-theta,-r/2+delta+theta)
    head=(-3*r/2-theta,-r/2+delta+theta)
    neck=(-r/2-2*delta,-r/2+2*delta)
    jb=(-9*r/8,-7*r/8)
    ja=(-r/2-delta/2,-r/2+delta/2)
    assert all(a<b for a,b in (h12,h23,h34,head,neck,jb,ja))
    assert h23 == (max(h12[0],h34[0]),min(h12[1],h34[1]))
    assert head == (min(h12[0],h34[0]),max(h12[1],h34[1]))
    assert h12[0] < jb[0] < jb[1] < h34[0]
    assert h34[0] < ja[0] < ja[1] < h34[1]
    assert neck[0] < h34[0] < h34[1] < neck[1]
    assert -r+theta < -r/8 < r/8 < r-theta
    geometry_checks += 1
assert all(Q(1,4) < t-a+r/2 <= t-a+r < 1
           for t,a in product((Q(95,100),Q(98,100)),(Q(42,100),Q(44,100))))

# Finite coefficient-layer testing, not a model or sampling of native W images.
paid_checks = 0
for p,h in product((2,3,5,7,11),range(1,5)):
    n = p**h
    j = h-(p==3)
    d = p**j
    image=set(3*x % n for x in range(n))
    assert len(image) == d
    assert len({3*x % n for x in range(d)}) == d
    assert (j==0) == (p==3 and h==1)
    for x in (0,1,min(2,d-1),d-1,d,d+1,2*d-1):
        for y in (0,1,min(2,d-1),d-1,d,d+1,2*d-1):
            assert (3*(x-y)%n==0)==((x-y)%d==0)
            paid_checks += 1
print(f"{size_checks} exact grid kernel/inset corner controls; {geometry_checks} held spectator endpoint controls")
print("Uniform normalized two-read and neck bounds checked with rational arithmetic")
print(f"{paid_checks} regular paid-layer residue comparisons, including every tested depth at 2 and 7")
print("These controls do not evaluate native W image ranks or select a global lift.")
