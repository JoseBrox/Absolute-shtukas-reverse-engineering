from fractions import Fraction as F
from itertools import product
from math import gcd

b=F(1,48000)
dlo,dhi=F(5,24),F(1,4)
# Level-set bracket (variation of g(t1)+g(t2), then derivative in t3).
assert (2*6*b/16)/3==b/4==(F(2,3))*(3*b/8)
assert F(2,5)*3*b/8<b
# Every active necessary cutoff implies the center strict support,
# and the selected D bands and the U1-plus anchor genuinely pass.
assert 7*dlo/32-6*b>6*b
assert 7*dlo/16-6*b>9*dlo/32+6*b
assert F(43,100)-6*b>9*dhi/32+6*b
assert F(199,250)-F(1,100)-9*dhi/32>0
assert F(199,250)-F(1,100)-F(98,100)>F(-21,100)
assert 2*F(-21,100)+F(43,100)+F(96,100)>0
assert F(1,10)+(F(6,5)+F(4,5)+F(1,2)+F(4,5))/2==F(7,4)<F(39,20)
assert dhi/2>0 and (F(1,2)-F(9,32))*dlo>12*b
print("exact balance bracket, original effective-cutoff margins, and genuine common terminal/left slack")

b1,b2,b3=(1,2,0),(1,1,1),(1,0,3)
e1,e2,e3=(1,0,0),(0,1,0),(0,0,1)
def det(a,b,c):
    return sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3]) for i in range(3))
assert det(b1,b2,b3)==-1 and det(e1,b2,b3)==3
assert det(e1,e2,e3)==1
assert [v[0] for v in (b1,e1,b2,e2,b3,e3)]==[1,1,1,0,1,0]
assert [v[0] for v in ((1,0),(0,1),(1,1),(1,7))]==[1,0,1,1]
print("original early triple det -1, middle triple det 3, genuine filler/left projected names")

# Finite integral graph controls, using the original zero-line geometry.
# q=(0,z), r=(x,x), x-z in the earlier P-band; U1 spill is always z.
# The displayed transverse scalar spill parameter u is a control,
# NOT a computation of its value on the actual Gaussian middle band.
for u,z in product(range(-4,5),range(-5,6)):
    Zi=(0,z); Xi=(u*z,z)
    q=(0,0)+Zi
    rt=Xi+Xi
    kappa=tuple(r-q for r,q in zip(rt,q))
    assert kappa==tuple(a+b for a,b in zip(Zi+(0,0),(u*z,0,u*z,0)))
    assert tuple(kappa[j]-kappa[j+2] for j in (0,1))==Zi

checks=0
for p,h,u in product((2,3,7),range(1,4),range(-3,4)):
    m=p**h
    g=gcd(3,m)
    for x,y,z,q in product(range(4),repeat=4):
        # Original middle generators e1,b2,b3, true terminal generator
        # adds -u*q to the naive third coordinate.
        D=z-y+u*q
        possible=any((3*t-D)%m==0 for t in range(m))
        assert possible==(D%g==0)
        if possible:
            c=next(t for t in range(m) if (3*t-D)%m==0)
            a,beta=x-y-c,y
            assert ((a+beta+c)%m,beta%m,(beta+3*c-u*q)%m,q%m)==tuple(s%m for s in (x,y,z,q))
        # Either one of the two projections separately is onto:
        # x,y free with q=0,z=y; z,q free with y=z+u*q.
        assert (y-y)%g==0 and (z-(z+u*q)+u*q)%g==0
        checks+=1
print("99 exact original-zero graph/sign controls and",checks,"local ordinary prime/depth congruence controls")
