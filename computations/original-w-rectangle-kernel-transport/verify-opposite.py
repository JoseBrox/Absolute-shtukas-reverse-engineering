from fractions import Fraction as F
from itertools import product
from math import gcd

b=F(1,48000)
d=b/100
Delta=b
g1=(F(1,3)-2*b,F(1,3)+2*b)
g2=(F(1,2)-2*b,F(1,2)+2*b)
g3=(F(2,3)-2*b,F(2,3)+2*b)
assert (d+Delta)/6<F(2,9)*b
assert F(1,10)<g1[0]/(3-g2[0])<g1[1]/(3-g2[1])<F(1,6)
assert F(1,4)<g3[0]/(3-g2[0])<g3[1]/(3-g2[1])<F(1,3)
lo,hi=F(7,64)*d,F(9,64)*d
assert hi+d/6==F(59,192)*d<F(7,16)*d
assert hi+d/6-Delta/4 < -F(9,16)*d
print("exact true two-parameter balance bracket and top/bottom score margins")

# Exact finite original-coordinate complement control (not a Gaussian realization).
# H=A^2 with A=Z^4; U1=(a,0), U2=(0,a), U3=(a,a).
# Earlier D=diagonal a1, terminal P=U1 plus right a0,a1,a2.
# R3 is diagonal a3; Q3=(0,a3+a1), a true different complement.
E=lambda j:tuple(int(i==j) for i in range(8))
add=lambda *xs:tuple(sum(x)for x in zip(*xs))
sc=lambda n,x:tuple(n*v for v in x)
D=add(E(1),E(5))
q=add(E(7),E(5))
def band_R(z): return sc(z[5],D)
def band_Q(z): return band_R(add(z,sc(-z[7],q)))
assert band_R(D)==band_Q(D)==D
assert band_R(q)==D and band_Q(q)==sc(0,D)
for n in range(-4,5):
    zz=sc(n,D)
    # P1- excludes D, P1+ includes D, in the true R-frame chart.
    low=tuple(zz[i]-(zz[i+4] if i>=1 else 0)for i in range(4)) + tuple(zz[i+4] if i<1 else 0 for i in range(4))
    high=tuple(zz[i]-(zz[i+4] if i>=2 else 0)for i in range(4)) + tuple(zz[i+4] if i<2 else 0 for i in range(4))
    assert low==sc(0,D) and high==zz
print("9 exact first-projector sweep controls with a genuine distinct Q/R spill")

b1,b2,b3=(1,2,0),(1,1,1),(1,0,3)
e1,e2,e3=(1,0,0),(0,1,0),(0,0,1)
a_cols=(b1,e1,b2,e2,b3,e3)
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
ell=(-3,2,1)
assert [dot(ell,c) for c in a_cols]==[1,-3,0,2,0,1]
assert [c[1] for c in a_cols]==[2,0,1,1,0,0]
def det(a,b,c):
    return sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3])for i in range(3))
assert det(e1,b2,b3)==3 and det(b1,b2,b3)==-1
assert add(sc(-3,b1),sc(6,b2),sc(-2,b3))==e1
assert sum(x*x for x in (-3,-1,6,0,-2,0))==50
print("literal det 3 / det -1 top fibers, original first-tag primitive switch, exact inherited unit energy 50")

for p,h in product((2,3,7,11),range(1,12)):
    m=p**h
    assert m//gcd(m,3)==p**(h-(p==3))
    for z in range(20):
        # z*e1 in the exact common top projected span iff
        # b2 coefficient 0, b3 coefficient z, and the third row vanishes.
        admitted=(3*z)%m==0
        assert admitted==(dot(ell,sc(z,e1))%m==0)
        if admitted: assert tuple(x%m for x in sc(z,b3))==tuple(x%m for x in sc(z,e1))
print("44 exact prime/depth residual and 880 fresh modular local-route target controls")
