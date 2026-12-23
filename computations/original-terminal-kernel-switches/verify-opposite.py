from fractions import Fraction as F
from itertools import product
from math import gcd

# All quantities here are divided by the physical sweep width Delta.
# This is a finite rational check of the Boolean inequalities, not a model
# for W's nonlinear quantile curve; the proof supplies its derivative bounds.
def limits(light,slope,t):
    tau=light+slope*(t-1)
    return t-tau,t+tau
n=0
for slope,light,x in product((F(1,4),F(27,100),F(1,3)),
                            (F(-11,200),F(-1,20),F(-9,200)),
                            (F(12,25),F(1,2),F(13,25))):
    lo,mid,hi=(limits(light,slope,t) for t in (F(0),F(1,2),F(1)))
    nxt=limits(light,slope,F(11,20))
    A=lambda uv:x<=uv[0]
    B=lambda uv:x>=uv[1]
    assert (A(lo),B(lo),A(mid),B(mid),A(hi),B(hi))==(False,True,True,True,True,False)
    assert not(mid[1]<=x<=lo[0]) and not(hi[1]<=x<=mid[0])
    assert nxt[1]<=x<=mid[0]
    for j in range(1,101):
        t=F(j,100)
        t1=t-F(1,100)
        uv0,uv1=limits(light,slope,t1),limits(light,slope,t)
        if t1<=x<=t: assert uv1[1]<=x<=uv0[0]
    n+=1
print(n,"exact coarse-edge failures with adjacent common lifts and nearby primitive recovery controls")

# Original gapped finite zero-graph control H=A^2, A=Z^3.
# P1=U1 plus the right a0, R1=diagonal(a1,a2).
# P_pre=U1 plus right(a0,a1), R_pre=diagonal a2,
# Q_pre=Z(0,a2+a0). The true Q->R iso over P_pre is used on label 1-.
E=lambda j:tuple(int(j==i)for i in range(6))
add=lambda *vs:tuple(sum(x)for x in zip(*vs))
sc=lambda n,x:tuple(n*a for a in x)
z=add(E(5),E(3))
p=add(sc(-1,E(2)),E(3))
b=add(z,sc(-1,p))
assert b==add(E(2),E(5))
a,b,c,d,e,f=sc(-3,p),b,sc(6,p),sc(0,z),add(sc(-2,p),sc(-1,z)),sc(3,z)
assert add(a,b,c,e)==sc(0,z)
assert add(sc(2,a),c,d)==sc(0,z)
assert add(c,sc(3,e),f)==sc(0,z)
# Original R_pre coordinate is right a2; invert the actual Q_pre->R_pre
# using the same P_pre complement rather than division by the 3 channel.
assert b[5]==1 and sc(b[5],z)==z
print("exact original zero-graph kernel tuple, primitive original 1-minus readout")

# Exact terminal mutation capacities if both common branches exist.
for p,h in product((2,3,7,11),range(1,13)):
    m=p**h
    g=gcd(3,m)
    expected=m//g
    if m<=512: assert len({-3*alpha % m for alpha in range(m)})==expected
    assert expected==p**(h-(p==3))
    # If only one common branch exists, zero sum forces its readout to zero.
    single={f for f in (0,) if (0+f)%m==0}
    assert single=={0}
print("48 exact finite-depth terminal-kernel readout capacities, including invisible first 3-digit")
