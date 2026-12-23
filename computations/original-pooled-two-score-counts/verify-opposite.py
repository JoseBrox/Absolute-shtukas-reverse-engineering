from fractions import Fraction as F
from itertools import product

right=[(1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1)]
q=[2,3,7,2,3,7]
left=lambda q:[(1,0),(0,1),(1,1),(1,q)]
assert [v[1] for v in right]==[2,0,1,1,0,0]
assert all([v[0] for v in left(z)]==[1,0,1,1] for z in q)
assert right[5][1]==0 and all(left(z)[1][0]==0 for z in q)
print("actual six right and 24 tagged left coefficients; distinguished S2 names killed")

b=F(1,48000)
eta=F(1,120)
dR=F(5,24)                         # strict normalized lower bound
dL=F(1,24)
rdrift=12*b
ldrift=F(387,2)*b
gap=(rdrift+eta)/dR+(ldrift+eta)/dL
assert gap==F(6759,20000)<F(3,8)
assert 3*dR/16>rdrift and 3*dL/16>ldrift
v=F(2,3)-128*b
assert F(1,2)+F(2,5)*F(2,5)<v     # to infer V_j > 0.4 sigma
phi_lo=lambda a:F(1,2)+F(199,500)*(a-a**3/6+a**5/40-a**7/336)
phi_hi=lambda a:F(1,2)+F(2,5)*(a-a**3/6+a**5/40)
assert phi_lo(F(6,5))>F(17,20)
assert phi_hi(F(19,20))<F(5,6)
left_floor=F(199,250)-(2*F(6,5)-F(19,20))
assert left_floor==F(-327,500)>-(F(19,20)+F(2,5))/2
assert 2*left_floor+F(19,20)+F(2,5)==F(21,500)>0
assert F(11,16)-(ldrift+eta)/dL==F(1563,4000)>0
print("exact full-cube score margins: perturbation 6759/20000 < 3/8; minimum p2 count rate 1563/4000")

lo_hi={0:(F(-11,16),F(5,16)),2:(F(5,16),F(-11,16)),3:(F(5,16),F(-11,16))}
names=[(r,i) for r in range(6) for i in range(4) if right[r][1]*left(q[r])[i][0]]
assert len(names)==9
for r,i in names:
    assert sum(lo_hi[r])+gap<0
for n in range(1,9):
    for k in range(n+1):
        R=k*lo_hi[0][0]+(n-k)*lo_hi[2][0]+n*(rdrift+eta)/dR
        L=k*lo_hi[0][1]+(n-k)*lo_hi[2][1]+n*(ldrift+eta)/dL
        assert min(R,L)<0
        if L>=0: assert F(k,n)>=F(1563,4000)
for n,p,h in product(range(1,9),(2,3,7,11),range(1,10)):
    assert pow(right[2][1]*left(q[2])[0][0],n,p**h)==1
    val=pow(right[0][1]*left(q[0])[0][0],n,p**h)
    if p==2 and h<=n: assert val==0
    elif p==2: assert val==2**n
    else: assert val%p!=0
print("9 surviving original label pairs, 44 word-count upper-bound fixtures, 288 one-cut scalar-depth witness pairs")

# Strict endpoint boundary cases for the exact first nonzero reduced depth.
for n,x in product(range(1,21),(F(1563,4000),F(2,5),F(1,2),F(11,16),F(3,4),F(19,20))):
    kstar=(n*x).__floor__()+1
    assert 0<kstar<=n and F(kstar-1,n)<=x<F(kstar,n)
    for h in range(1,n+2):
        nz=[k for k in range(n+1) if F(k,n)>x and pow(2,k,2**h)!=0]
        assert bool(nz)==(h>kstar)
print("120 exact strict endpoint/first-nonzero-dyadic-depth fixtures")
