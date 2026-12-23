from fractions import Fraction as F
from itertools import product

b=F(1,48000)
freq=(F(1,6)-b)*F(5,6)/6
assert freq>F(1,100)
qcurv=F(19,20)/(F(2,5)**2)
assert 2*qcurv*F(1,120)**2==F(19,23040)
assert 4*F(1,100000)<F(19,92160)
assert F(7,20)*F(13,50)-12*b>F(9,100)
print("exact full-profile frequency exclusion, explicit curvature box radius, and common-graph mean slack")

# Finite integral support check of the triangular conversion, including at the bad prime.
checks=0
for n in range(1,6):
    for chi in product((0,1), repeat=n):
        for mask in product((0,1), repeat=n): # 0 = high axis e1, 1 = low axis e2
            choices=[[0] if not m else ([0,1] if x else [1]) for m,x in zip(mask,chi)]
            for expanded in product(*choices):
                assert all(a<=b for a,b in zip(expanded,mask))
                coef=(-1)**sum(a==0 and b==1 for a,b in zip(expanded,mask))
                assert coef in (-1,1)
                checks+=1
print(checks,"integral low-to-high expansion supports")

# Exact finite arithmetic control using rational proxy score parameters.
# These check the inequalities and source enumeration, not the Gaussian quantile claims.
t1,t2,t3=F(43,100),F(67,100),F(97,100)
A=[F(104,100),F(1),F(967,1000)]
V=[F(43,100)]*3
c=[a-A[2] for a in A]
TR,TL=F(99,100),F(103,100)
d12,d23=2*(A[0]-A[1]),2*(A[1]-A[2])
rR=t3-t2+(t2-t1)/4
rL=(d12-d23)/4
Rf,Ra=-TR-t1,TR+rR-t3
Lf,La=TL-(A[0]+c[0]),TL+rL-A[2]
right=lambda x:[x+t1,-x-t1,x+t2,-x-t2,x+t3]
def left(y,r,i):
    j=r//2
    return (y+A[j]+c[j],-y-V[j]+c[j],y+V[j]+c[j])[i]
for N in range(1,7):
    radius=F(1,100000*N)
    right_pass=[]
    for rs in product(range(5),repeat=N):
        R=sum(right(Ra if s==N-1 else Rf)[r] for s,r in enumerate(rs))
        if R+N*radius>=N*TR:
            right_pass.append(rs)
    joint=[]
    for rs in right_pass:
        for ls in product(range(3),repeat=N): # original left1, left3, left4
            L=sum(left(La if s==N-1 else Lf,r,i) for s,(r,i) in enumerate(zip(rs,ls)))
            if L+N*radius>=N*TL:
                R=sum(right(Ra if s==N-1 else Rf)[r] for s,r in enumerate(rs))
                assert R-N*radius>N*TR and L-N*radius>N*TL
                joint.append((rs,ls))
    assert set(joint)=={((1,)*(N-1)+(2,),(0,)*N),((1,)*(N-1)+(4,),(0,)*N)}
print("6 exact rational proxy enumerations of the actual-name two-word box, with margins to both faces")
