"""Finite exact controls for the two named literal optimizer masks."""
from fractions import Fraction as Q
from itertools import product
from random import Random

def norm(B,z,q):
    C=3*sum(q)
    return C*B**2/2+2*sum(q[k]*z[i][k]**2 for i in range(3) for k in range(2))
def inn(xs,q):
    return sum(a*b for a,b in zip(xs,q))
R=Random(385)
for _ in range(250):
    q=(Q(R.randrange(1,10),7),Q(R.randrange(1,7),11))
    B=Q(R.randrange(-15,16),7)
    z=[[Q(R.randrange(-15,16),11) for k in range(2)] for j in range(3)]
    W=sum(q); C=3*W
    x=[[t+B/2 for t in s] for s in z]
    D=inn(x[0],q);X=inn(x[1],q)+inn(x[2],q)
    g=(D-2*W*B)/C;h=(X-W*B)/C
    B0=(D+X)/C;B3=(D+2*W*B-X)/C
    assert (B0-B,B3-B)==(g+h,g-h)
    assert C*((B-B0)**2+(B-B3)**2)==2*C*(g*g+h*h)
    Bp=B+3*g/2
    zp=[[t-(3*g/4 if i==0 else 3*h/2) for t in s] for i,s in enumerate(z)]
    assert [t+Bp/2 for t in zp[0]]==x[0]
    assert sum(inn(s,q)+W*Bp/2 for s in zp[1:])==W*Bp
    assert inn(zp[0],q)+W*Bp/2==2*W*Bp
    assert norm(Bp-B,[[a-b for a,b in zip(s,t)] for s,t in zip(zp,z)],q)==3*C*g*g/2+3*C*h*h

words=dict(zip("abcdef",(3,5,6,9,10,12)))
S={s for s,w in words.items() if w&8};T={s for s,w in words.items() if w&1}
assert (S,T,S&T,S|T)==(set("def"),set("abd"),set("d"),set("abdef"))
for p,h in product((2,3,5,37),range(1,7)):
    n=p**h
    counts=[1 if p!=2 else (1 if h==1 and j<5 else 2) for j in range(7)]
    if p==2:
        assert sum(a-1 for a in counts)==(2 if h==1 else 7)
    for H,P in product(range(min(n,8)),repeat=2):
        assert ((P%n==0 and (2*H-P)%n==0)==(P%n==0 and 2*H%n==0))
for a, ps in [(1,[37]),(2,[1297]),(3,[13,37,97])]:
    c=6**a
    from math import prod
    assert prod(ps)==c*c+1
    for p in ps:
        assert pow(-c,7,p)==c%p and ((-c)**2+1)%p==0
        assert (7*pow(-c,6,p))%p
        assert (c*c+1)%(p*p)
def cost(obs,r):
    return sum(min((r-x)%6,(x-r)%6)**2 for x in obs)
for obs, expected, excess in [([0,3,-3],{2,4},12),([0,6,-6],{0},0),
                              ([3,3,3],{3},27),([6,0,0],{0},0)]:
    vals=[cost(obs,r) for r in range(6)]
    assert {r for r in range(6) if vals[r]==min(vals)}==expected
    assert vals[0]-min(vals)==excess
print("CP385 exact overlap, projection, finite mask, and residue checks passed.")
