from fractions import Fraction as Q
from itertools import product
from math import factorial

b1,e1,b2,e2,b3,e3=(1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1)
names=(b1,e1,b2,e2,b3,e3)
dot=lambda v,w:sum(a*b for a,b in zip(v,w))
assert tuple(v[2] for v in names)==(0,0,1,0,3,1)
assert tuple(dot((2,-1,0),v) for v in names)==(0,2,1,-1,2,0)
assert tuple(dot((-2,1,1),v) for v in names)==(0,-2,0,1,1,1)
assert tuple(x-y for x,y in zip(b1,e1))==tuple(2*x for x in e2)
for i,j in product(range(3),repeat=2):
    assert b3[i]*e1[j]-e1[i]*b3[j]==3*(e3[i]*e1[j]-e1[i]*e3[j])

v=Q(26,25)
g=Q(1,2)+Q(199,500)*sum((-1)**i*v**(2*i+1)/(2**i*factorial(i)*(2*i+1))
                          for i in range(6))
assert g>Q(17,20)
x=v*v/2
assert Q(199,500)*(1-x+x*x/2-x**3/6)>Q(".22")
w=Q(".95")**2/2
assert Q(".4")/(1+w+w*w/2)<Q(".26")
assert Q(".035")+1/(60*Q(".22"))-2/(60*Q(".26"))<0

s=Q(1,48000*100001*100)
beta=Q(".01")
assert beta+3*s/16 < 2*Q(".079")
assert 2*(Q("2.29")-Q(".32"))>2+2*Q(".32")
assert Q("2.70")-Q(".32")-Q(".70")>0
assert -beta-Q(".44")-2*Q(".70")-25*s/16>-2
assert Q("2.70")-Q(".98")>Q("1.70")>Q(".98")+beta+s/16
assert Q("2.70")>2-Q(".95")
assert 2*(Q(".95")+beta-s/16-Q(".93"))>Q(".04")>4*s

# Evaluate exact old margin intervals with actual box radii and literal F deficits.
margins=0
for optional in (1,2):
    ss=[3*s/2+sum(displ)-loss
        for displ in product((-s/16,s/16),repeat=1+optional)
        for loss in (0,s/2)]
    expected=(Q(7,8),Q(13,8)) if optional==1 else (Q(13,16),Q(27,16))
    assert min(ss)==expected[0]*s and max(ss)==expected[1]*s<4*s
    margins+=len(ss)

checks=0
for p in (2,3,5,7):
    for h in range(1,5):
        mod=p**h
        for eta in range(mod):
            assert (2*eta%mod==0)==(eta==0 or (p==2 and eta%(mod//2)==0))
            assert (6*eta%mod==0)==(eta==0 or (p in (2,3) and eta%(mod//p)==0))
            if 6*eta%mod==0:
                assert 2*eta%mod==0 or 3*eta%mod==0
            checks+=1
print("original active and passive coefficients and two literal tensor corrections: exact")
print(f"Gaussian left budget and right bounds; {margins} exact box margin cases")
print(f"{checks} exact prime-depth conductor controls; native supports and metric not simulated")
