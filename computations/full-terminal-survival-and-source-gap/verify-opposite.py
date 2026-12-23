from fractions import Fraction as F
from itertools import product
from math import gcd

b=F(1,48000)
assert (F(2,3)-2*b)/(F(5,2)+2*b)>F(1,4)
assert (F(2,3)+2*b)/(F(5,2)-2*b)<F(1,3)
assert F(11,200)+F(1,3)<F(389,1000)<F(12,25)
assert F(199,250)-F(1,100)-F(17,25)>0
assert F(7,25)-b/50>F(389,1000)*b  # earlier 2+ lies below every possible cutoff
assert 3>F(7,4)                   # genuine left1 band passes the true mean bound
print("exact balance slope, effective all-negative cutoff, full-band earlier 2+ exclusion and left bounds")

# Exact dimensionless tests of the literal +/- terminal gates and their coefficients:
# s = (S2-t_minus)/Delta, j=(t3-t_minus)/Delta, k=t2' in a rational control.
# This is a finite control of the Boolean/ordinary formulas, not a model for the true nonlinear path.
n=0
for k,tau_high,s in product((F(1,4),F(27,100),F(1,3)),
                            (F(-11,200),F(-1,20),F(-9,200)),
                            (F(12,25),F(1,2),F(13,25))):
    units,paid=[],[]
    for w in range(101):
        j=F(w,100)
        tau=tau_high+k*(j-1)
        minus=s-j>=tau             # original 3- terminal unit
        plus=j-s>=tau              # original 3+ terminal cost 3
        assert minus or plus and tau<0
        # The primitive b3 target has a direct 3+ route on this true early half;
        # otherwise it has its old strict inverse, whose grades are all >=0.
        assert (plus if s<=j else minus)
        if not minus: assert plus and j-s>0
        units.append(minus)
        paid.append(plus)
        n+=1
    assert units[0] and not units[-1] and not paid[0] and paid[-1]
    assert all(a>=b for a,b in zip(units,units[1:]))
print(n,"exact literal terminal-gate / unit-vs-3 split controls, including crossed endpoints")

right=[(1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1)]
assert [v[1] for v in right]==[2,0,1,1,0,0]
assert [v[2] for v in right]==[0,0,1,0,3,1]
assert right[2][1]==right[4][0]==1
assert all([v[0] for v in [(1,0),(0,1),(1,1),(1,d)]]==[1,0,1,1] for d in (2,3,7,2,3,7))

for p,h in product((2,3,7,11),range(1,13)):
    m=p**h
    g=gcd(3,m)
    # Exact elementary divisor of the actual ordinary meet image vs zero
    # image of the actual common external source, both then reduced.
    assert m//g==p**(h-(p==3))
    if m<=512: assert len({3*v % m for v in range(m)})==m//g
print("six/24 original word projections and 48 exact ordinary meet-vs-common-source depth controls")
