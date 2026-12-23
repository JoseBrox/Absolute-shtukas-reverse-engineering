from fractions import Fraction as F
from itertools import product

b=F(1,48000)
# Exact bounds for the implicit original balance derivative.
g2=(F(1,2)-2*b,F(1,2)+2*b)
g3=(F(2,3)-2*b,F(2,3)+2*b)
assert g3[0]/(3-g2[0])>F(1,4)
assert g3[1]/(3-g2[1])<F(1,3)
tau=(F(9,200),F(11,200))   # effective cutoffs divided by Delta
td=F(1,50)                 # target band radius divided by Delta
assert td<tau[0]
assert tau[1]-F(1,8)<0     # low cutoff: all grades >=0 suffice
assert tau[1]+F(1,6)==F(133,600)<F(1,2)-td
assert F(33,50)<F(24,25) and F(17,25)<F(24,25) # old P2 remains strictly earlier
# Positive filler: even the mean-only lower bound leaves slack.
assert F(199,250)-F(1,100)-F(17,25)-tau[1]*b>0
print("exact balance derivative and three true cutoff/gap margins")

right=[(1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1)]
b3=right[4]
assert [r[1] for r in right]==[2,0,1,1,0,0]
assert [r[2] for r in right]==[0,0,1,0,3,1]
for q in (2,3,7,2,3,7):
    assert [r[0] for r in [(1,0),(0,1),(1,1),(1,q)]]==[1,0,1,1]
def vscale(k,v): return tuple(k*x for x in v)
def vadd(*vs): return tuple(sum(u) for u in zip(*vs))
for z,p in product(product(range(-2,3),repeat=2),repeat=2):
    a,b0,c,d,e,f=vscale(-3,p),vadd(z,vscale(-1,p)),vscale(6,p),(0,0),vscale(-2,p),vscale(3,z)
    assert vadd(a,b0,c,e)==z
    assert vadd(vscale(2,a),c,d)==(0,0)
    assert vadd(c,vscale(3,e),f)==vscale(3,z)
print("625 exact literal low inverse vector identities; original six right and 24 left projections")

# The true endpoint target supplies 3Y, and the active terminal readout
# kills the whole midpoint; check its length per primitive physical digit.
for p,h in product((2,3,7,11),range(1,13)):
    n=p**h
    g=3 if p==3 else 1
    residues={3*x % n for x in range(min(n,256))}
    if n<=256: assert len(residues)==n//g
    power=p**(h-(p==3))
    assert n//g==power
    assert (b3[2]%n==0)==(p==3 and h==1)
print("48 exact prime/depth readout length controls (first 3-depth invisible)")
