from fractions import Fraction as Q
from itertools import product
from math import gcd

rows=((1,1,1,0,1,0),(2,0,1,1,0,0),(0,0,1,0,3,1))
def apply(M,x):
    return tuple(sum(a*b for a,b in zip(row,x)) for row in M)

assert gcd(2,3)==1
# Outside the correlatively contracted middle domain, only actual tags
# 1-, 3+, 3- could be present; none has row-2 coefficient.
assert all(rows[1][i]==0 for i in (1,4,5))
# In the terminal peeled band, the surviving possible active tags have
# zero row-3 coefficient; the original strict terminal-late tag is unit.
assert all(rows[2][i]==0 for i in (0,1,3))
assert rows[2][5]==1
synthesis=0
for p,q,n,w,k in product(range(-4,5), repeat=5):
    z=p+q+n
    lift=(0,2*(q+n),3*p,3*q,-p,w-k)
    assert apply(rows,lift)==(2*z,3*z-3*n,w-k)
    synthesis+=1

# Factor 3 in primitive target material: verify distinct residue clocks
# and pointwise criterion for arbitrary ordinary reps before reducing.
ticks=0
for h in range(1,9):
    m=3**h
    assert len({3*n % m for n in range(m)})==3**(h-1)
    assert len({w % m for w in range(m)})==3**h
    assert gcd(3,m)==3 and gcd(1,m)==1
    for p,q,n,w,k in product(range(-2,3),repeat=5):
        z=p+q+n
        lifted=apply(rows,(0,2*(q+n),3*p,3*q,-p,w-k))
        same=all((a-b)%m==0 for a,b in zip(lifted,(2*z,3*z,w)))
        assert same == (3*n % m==0 and k % m==0)
        ticks+=1

# Away from the paid prime the two clocks are both unit.
unit_controls=0
for prime in (2,7):
    for h in range(1,6):
        modulus=prime**h
        assert gcd(3,modulus)==1
        assert len({3*n % modulus for n in range(modulus)})==modulus
        unit_controls+=1

# Exact widths of extrema when margin may depend on the reading.
widths=0
for o in product(range(-2,3),repeat=3):
    for d in product(range(4),repeat=3):
        top=max(x+y for x,y in zip(o,d))
        bot=min(x-y for x,y in zip(o,d))
        assert 0<=top-max(o)<=max(d)
        assert 0<=min(o)-bot<=max(d)
        widths+=1

# Native proof uses these exact widened-band bounding margins, not samples
# of the Gaussian distribution or of a replacement finite diagram.
b=Q(1,48000)
mu=Q(9,10**13)*Q(1,256000)*(b/500)**2
s=mu/100
zeta=s/100
assert s<b/10000
assert zeta/3+Q(5,4)*s<3*s
assert -zeta/3+Q(3,4)*s>0
assert Q(5,4)*s+b/30 < b*(Q(1,12)-Q(1,50))
assert 2*(Q(5,4)*s+b/30)<2*(Q(1,12)-2*b)
assert Q(3,4)-Q(1,4)==Q(1,2)

print(f"original coefficient and mixed detector synthesis: {synthesis}")
print(f"ordinary-to-fresh two-clock comparisons: {ticks} across 8 depths at 3; {unit_controls} unit comparisons away from 3")
print(f"extremal correlated width controls: {widths}; strict genuine margins exact")
print("native raw crossing and physical metric not simulated")
