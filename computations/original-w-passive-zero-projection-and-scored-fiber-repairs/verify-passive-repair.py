from fractions import Fraction as F
from itertools import product

A=F(1,10)
rad=A/16
s_upper=F(1,48000*100000*100)
assert F(3,8)*A-s_upper/2 > 4*s_upper
assert -A/2+rad == -F(7,160)
assert 2*(-A-rad)+F(66,100)+F(42,100)==F(347,400)
assert F(79,1000)+F(88,100)-A/2-rad>F(90,100)
assert F(93,100)+F(98,100)+5*s_upper/4-A/2+rad<F(190,100)

# Ordered formal coordinates S, X, m, a, u, tau, D_F.
for N in (20, 32, 99):
    active=(1,0,0,1,0,0,0)
    tested=(0,-1,0,0,-1,0,0)
    other=(0,0,N-2,0,N-2,0,-1)
    threshold=(0,0,-(N-1),0,-(N-1),-1,0)
    assert tuple(map(sum,zip(active,tested,other,threshold)))==(1,-1,-1,1,-2,-1,-1)
assert tuple(map(sum, zip((1,1),(0,-1))))==(1,0) # weakest left: +D12 only
print("exact actual whole-right slack and left charge margins")

e1,e2,e3=(1,0,0),(0,1,0),(0,0,1)
b1,b2,b3=(1,2,0),(1,1,1),(1,0,3)
def tensor(*xs):
    out=(1,)
    for x in xs:
        out=tuple(a*b for a,b in product(out,x))
    return out
# Same active 1+, then same tested passive j, other b2, true left1.
W=[tensor(b1,c,b2,e1) for c in (e2,b3,b2,b1)]
assert all(a-b+3*c-2*d==0 for a,b,c,d in zip(*W))
assert W[0]==tuple(a-3*b+2*c for a,b,c in zip(*W[1:]))
print("same-amplitude full original passive kernel and integral alternate-word repair")

# Formal P,R coordinates. The actual Q graph has coordinates (K r,r).
# rho(0,r)=(-K r,0); eta(p,0)=(0,-K^{-1}p).
# Test the formulas at arbitrary unit K in genuine depth rings, not their existence.
n=0
for p,h in product((2,3,5,7),(1,2,3)):
    q=p**h
    for K in range(1,min(11,q)):
        if K%p==0:
            continue
        Ki=pow(K,-1,q)
        u=0
        for r in range(q):
            image=(-K*r)%q
            ordinary_inverse=(-Ki*image)%q
            assert ordinary_inverse==r
            u+=1
        assert u==q
        n+=u
print(f"zero-complement inverse and split raw controls: {n} exact residues")
