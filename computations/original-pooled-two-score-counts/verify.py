#!/usr/bin/env python3
"""AU exact original coefficients, Gaussian margins and small pooled-count replay."""
from itertools import product
from fractions import Fraction as F
from math import ceil, floor

b = F(1,48000)
def Phi_up(x):
    return F(1,2)+F(2,5)*(x-x**3/6+x**5/40)
def Phi_lo(x):
    return F(1,2)+F(199,500)*(x-x**3/6+x**5/40-x**7/336)

for lo, hi, mass in ((F(42,100),F(44,100),F(2,3)),
                     (F(66,100),F(68,100),F(3,4)),
                     (F(96,100),F(98,100),F(5,6))):
    assert Phi_up(lo)<mass-b<mass+b<Phi_lo(hi)
assert F(96,100)-2*F(68,100)+F(42,100)==F(1,50)
assert F(68,100)-F(42,100)==F(13,50)
assert F(66,100)-F(44,100)==F(11,50)
assert 2*F(223,71)>F(5,2)**2 and Phi_up(F(1,4))<F(2,3)-128*b
g=lambda x:F(199,250)*(1+x*x/2-x**4/24)
assert sum(g(t) for t in (F(42,100),F(66,100),F(96,100)))/3>F(197,200)
print("six true W rational quantile brackets; strict right slope gap")

eps,rho,eta=F(1,4000),F(1,20000),F(1,20000)
w=b/128
assert eps-rho-200*w>0
assert (eps+rho+eta+12*w)/F(11,50)+(eps+rho+eta+200*w)/F(1,24)<F(3,250)<F(1,52)
assert F(197,200)-F(3,4)*F(44,100)-F(1,4)*F(98,100)>0
assert F(199,250)-F(3,2)*F(6,5)+F(1,2)*F(96,100)>-F(53,100)
assert F(11,50)-F(1,4)*(F(98,100)-F(42,100))-12*w>0
assert F(1,48)-200*w>0
print("same-box e1 primitive, e2 empty, both separate e2 scores feasible: exact margins")

right=[(1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1)]
weights=[(1,0,0),(0,1,0),(1,-1,1)]
def dot(u,v):
    return sum(a*c for a,c in zip(u,v))
assert [[dot(u,v) for v in right] for u in weights]==[
    [1,1,1,0,1,0],[2,0,1,1,0,0],[-1,1,1,-1,4,1]]
q=(2,3,7,2,3,7)
assert all([v[0] for v in ((1,0),(0,1),(1,1),(1,z))]==[1,0,1,1] for z in q)
print("three original receiver coefficient lists and all six literal left tag lists")

# Exact finite arithmetic of the pooled count rule on rational lattice-score controls.
# Shifts retain the actual order and nonparallel slopes; these are not Gaussian samples.
R=[10,16,24]
L=[30,18,8]
total=0
for n in range(1,7):
    points=[{(sum(R[i] for i in word),sum(L[i] for i in word),
                  sum(i==0 for i in word) if j==2 else 0)
                 for word in product(range(j),repeat=n)} for j in (2,3)]
    for x in range(n*R[0]-1,n*R[2]+2,2):
        for y in range(n*L[2]-1,n*L[0]+2,3):
            uc=min(n,floor(F(n*L[0]-y,L[0]-L[1])))
            lc=max(0,ceil(F(x-n*R[0],R[1]-R[0])))
            b2=min((e for r,l,e in points[0] if r>=x and l>=y),default=None)
            assert b2==(n-uc if lc<=uc else None)
            rec3=any((n-i-j)*R[0]+i*R[1]+j*R[2]>=x and
                     (n-i-j)*L[0]+i*L[1]+j*L[2]>=y
                     for i in range(n+1) for j in range(n+1-i))
            assert rec3==any(r>=x and l>=y for r,l,e in points[1])
            total+=1
print(total,"exact pooled integer-count and ordinary dyadic minimization controls")

# Original filler envelope constants, before choosing any metric.
assert 18*40*b+F(271,100) < (F(40-2,2)-F(1,2))*F(11,50)
assert 18*b<F(11,100)
assert F(27,200)+F(1,50)<F(1,4)
assert F(24,1)/F(11,50)<110
assert (2*F(142,100)+F(3,2))/F(11,50)+1<22
assert F(197,200)-F(1,100)-(F(44,100)+F(68,100))/2-F(1,10)>F(3,10)
assert F(40,38)*F(178,100)+F(1,10)<F(21,10)
assert F(1,4)+F(4,5)+(F(6,5)+F(1,2))/2<2
print("two-score filler steering: integer range, actual score margins, and switch bounds")
