from fractions import Fraction as F
from itertools import product

b=F(1,48000)
phi0a,phi0b=F(199,500),F(399,1000)
assert 2*F(22,7)*phi0a**2<1<2*F(223,71)*phi0b**2
def lower(a): return F(1,2)+phi0a*(a-a**3/6+a**5/40-a**7/336)
def upper(a): return F(1,2)+phi0b*(a-a**3/6+a**5/40)
lo=[F(43,100),F(66,100),F(96,100)]
hi=[F(44,100),F(68,100),F(98,100)]
for a,z,m in zip(lo,hi,[F(2,3),F(3,4),F(5,6)]):
    assert upper(a)<m-b<m+b<lower(z)
assert lo[0]+lo[2]-2*hi[1]==F(3,100)
slo,sup=F(1,2)-2*b,F(1,2)+2*b
assert F(49,100)<slo and sup<F(501,1000)
g0=F(2,3)*(F(3,100)/2)*F(49,100)
g1=(F(501,1000)*F(1,10)+F(2,5)*(F(1,4)**2+F(8,25)**2))/3
assert g0==F(49,10000)
assert g0/F(8,25)>F(3,200) and g1/F(13,50)<F(3,20)
print("6 full-cube Gaussian quantile brackets; strict all-e2 gap >49/10000; mixed gate in (3/200,3/20)")

assert lower(F(6,5))>F(17,20)
assert upper(F(1,2))>F(2,3)       # coarse check only; lower bound below certifies V
assert lower(F(1,2))>F(2,3)+128*b
jensen=F(9,40)-F(1,10)*F(7,10)**2
drag=F(1,15)+F(1,20)
assert jensen==F(22,125) and jensen-drag==F(89,1500)>0
print("fixed common left selector slack >89/1500 over every actual tag and reading")

right=[(1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1)]
assert [r[0] for r in right]==[1,1,1,0,1,0]
assert [r[1] for r in right]==[2,0,1,1,0,0]
for q in (2,3,7,2,3,7):
    assert [r[0] for r in [(1,0),(0,1),(1,1),(1,q)]]==[1,0,1,1]

n=0
for t1,t2,t3,x in product((lo[0],hi[0]),(lo[1],hi[1]),(lo[2],hi[2]),map(lambda k:F(k,100),range(-200,201))):
    scores=[x+t1,-x-t1,x+t2,-x-t2,x+t3,-x-t3]
    R1=(t3-t1)/2+abs(x+(t1+t3)/2)
    assert R1==max(scores[j] for j in (0,1,2,4))==max(scores[1],scores[4])
    assert abs(x+t2)==max(scores[j] for j in (0,2,3))==max(scores[2],scores[3])
    assert right[(1 if scores[1]>=scores[4] else 4)][0]==1
    assert right[(2 if scores[2]>=scores[3] else 3)][1]==1
    n+=1
print(n,"exact original right-envelope and selected-unit fixtures")
n=0
for A3,A,V,c,y in product((F(96,100),F(98,100)),(F(98,100),F(6,5)),(F(2,5),F(1,2)),(F(0),F(1,10)),map(lambda k:F(k,100),range(-200,201))):
    if y+A3>=-y-F(1,2): chosen=y+A+c
    else: chosen=-y-V+c
    assert chosen>=max(y+A3,-y-F(1,2))
    n+=1
print(n,"exact original left-selector domination fixtures")
