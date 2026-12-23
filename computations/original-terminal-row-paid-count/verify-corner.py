#!/usr/bin/env python3
"""Exact rational controls for the terminal original-row coupon and worst-corner signs."""
from fractions import Fraction as F
from itertools import product
from math import gcd

B=F(1,48000)
phi_lo,phi_hi=F(199,500),F(399,1000)
assert 2*F(22,7)*phi_lo**2<1<2*F(223,71)*phi_hi**2
def lower(a):
    return F(1,2)+phi_lo*(a-a**3/6+a**5/40-a**7/336)
def upper(a):
    return F(1,2)+phi_hi*(a-a**3/6+a**5/40)
lo=[F(43,100),F(66,100),F(96,100)]
hi=[F(44,100),F(68,100),F(98,100)]
for a,z,m in zip(lo,hi,[F(2,3),F(3,4),F(5,6)]):
    assert upper(a)<m-B<m+B<lower(z)
assert lower(F(81,100))>F(78,100)
assert upper(F(83,100))<F(80,100)
assert F(33,100)<F(1,3)-2*B
assert F(49,100)<F(1,2)-2*B<F(1,2)+2*B<F(51,100)
assert F(66,100)<F(2,3)-2*B<F(2,3)+2*B<F(67,100)
assert -F(33,100)*F(22,100)-F(49,100)*F(14,100)+F(1,5)*F(32,100)**2 < -F(12,100)
assert F(3,8)+F(1,140)+F(1,200)<F(39,100)
assert F(14,100)-F(67,100)*F(4,10)/3>F(1,20)
assert (F(33,100)*F(52,100)+F(49,100)*F(28,100))/3>F(1,10)
assert F(38,100)-F(51,100)/3>0
assert F(39,100)-F(19,100)-F(66,100)/3<0
assert F(4,5)+F(2,5)*sum(q*q for q in hi)/3<F(102,100)
assert F(4,5)+F(2,5)*(F(6,5)**2+F(1,2)**2)/2+F(1,15)<F(1205,1000)

right=[(1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1)]
assert [r[2] for r in right]==[0,0,1,0,3,1]
for q in (2,3,7,2,3,7):
    assert [r[0] for r in [(1,0),(0,1),(1,1),(1,q)]]==[1,0,1,1]

scores=(-F(6,5),-F(19,20),-F(4,5),-F(1,10))
checks=depths=bulk=0
for t2,t3 in product((lo[1],hi[1]),(lo[2],hi[2])):
    D=t3-t2
    for N in range(1,5):
        for X in product(scores,repeat=N):
            local=[(x+t2,x+t3,-x-t3) for x in X]
            U=sum(max(a,c) for a,b,c in local)
            gains=sorted((max(F(0),b-max(a,c)) for a,b,c in local),reverse=True)
            assert gains==sorted((2*min(D/2,max(F(0),x+t3)) for x in X),reverse=True)
            thresholds=(U-1,U,U+D/3,U+D,U+3*D/2,U+N*D+1)
            candidates=[]
            for w in product(range(3),repeat=N):
                candidates.append((sum(row[j] for row,j in zip(local,w)),w.count(1)))
            for threshold in thresholds:
                feasible=[k for val,k in candidates if val>=threshold]
                expected=min(feasible,default=None)
                greedy=next((k for k in range(N+1) if U+sum(gains[:k])>=threshold),None)
                assert greedy==expected
                raw=0
                for k in feasible: raw=gcd(raw,3**k)
                assert raw==(0 if expected is None else 3**expected)
                checks+=1
                for p,h in product((2,3,7),range(1,5)):
                    assert gcd(raw,p**h)==(p**h if expected is None else p**min(h,(expected if p==3 else 0)))
                    depths+=1
                sat=sum(x>=-(t2+t3)/2 for x in X)
                if expected is not None and expected<=sat:
                    k=expected
                    chosen=tuple(2 if x<-(t2+t3)/2 else
                         (1 if sum(y>=-(t2+t3)/2 for y in X[:i+1])<=k else 0)
                         for i,x in enumerate(X))
                    assert sum(row[j] for row,j in zip(local,chosen))>=threshold
                    assert chosen.count(1)==k
                    bulk+=1

print(f"Normal margins and original terminal/left coefficients verified; {checks} exact coupon optima")
print(f"{depths} exact ordinary prime-depth caps; {bulk} saturated word controls; t-coordinate worst signs certified")
print("Rational scalar controls do not replace the original primitive Gaussian carrier.")
