from fractions import Fraction as F
from itertools import product
from random import Random

# Certified normal brackets, using alternating Taylor bounds on [0,1].
def phi_cdf_lower(x):
    return F(1,2)+F(199,500)*(x-x**3/6+x**5/40-x**7/336)
def phi_cdf_upper(x):
    return F(1,2)+F(2,5)*(x-x**3/6+x**5/40)
for mass,lo,hi in (
    (F(2,3),F(42,100),F(44,100)),
    (F(3,4),F(66,100),F(70,100)),
    (F(5,6),F(95,100),F(98,100)),
):
    assert phi_cdf_upper(lo)<mass<phi_cdf_lower(hi)
assert phi_cdf_lower(F(1))>F(5,6)
assert F(17,240)*F(251,100)<F(18,100)
for n in (20, 200, 2000):
    assert F(1,2)-n*F(49,300)<0
    assert (n*F(51,300)-F(1,2))/(n*F(65,300)+n-2)<F(1,5)
    assert (n*F(78,100)-1)/(n-2)>F(78,100)
    assert F(78,100)-(1+F(18,100)/n)>-F(23,100)
assert F(78,100)-(1+F(18,100)/20)+F(1,40*20)-F(1,200*20)>-F(1,4)
slack_lo=F(1,40)-F(1,200)-F(1,200)
slack_hi=F(1,40)+F(18,100)+F(1,200)+F(1,200)
assert (slack_lo,slack_hi)==(F(15,1000),F(215,1000))
assert slack_hi < F(95,100)-F(1,2)
assert slack_hi < -2*F(1,4)+F(95,100)

# Exact fixed support score inequalities and nuisance robust margins.
d=F(1,48000*1000)
delta=d/200
b_beta=(1+delta/3,1+delta/2)
xi=(-delta/1000,delta/1000)
om=(-delta/1000,delta/1000)
right_checks=0
for x,b,e,z,sign in product((0,delta),b_beta,xi,om,(-1,1)):
    needed=1+x/2-z-b
    grade=sign*(e+x)
    assert (grade>=needed)==(x==0 or sign==1)
    assert F(21,100)-delta/1000 > needed
    assert F(25,100)-delta/5-delta/1000 > needed
    assert -F(21,100)+delta/1000 < needed
    assert 1+x/2-z-F(2,5)>F(59,100)
    assert 2*(F(78,100)-delta/5-delta/1000)>F(3,2)
    assert F(2,5)-needed<F(3,2)
    right_checks+=1

# Literal active/marker/other spectator coefficient algebra.
R=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
q=(2,3,7,2,3,7)
assert tuple(i for i,c in enumerate(R) if c[0] or c[1])==(0,1,2,3,4)
assert tuple(i for i,c in enumerate(R) if c[2])==(2,4,5)
for u in q:
    assert tuple(c[0] for c in ((1,0),(0,1),(1,1),(1,u)))==(1,0,1,1)
assert -3*R[0][0]+2*R[0][1]==1
def synth(x):
    return tuple(sum(c[j]*v for c,v in zip(R,x)) for j in range(3))
ordinary=(0,1,0,0,1,0)
low=tuple(F(v,23) for v in (0,17,9,-9,20,0))
assert synth(ordinary)==synth(low)==(2,0,3)
assert -2+3==1
assert sum(x*x for x in ordinary)==2
assert sum(x*x for x in low)==F(37,23)
assert F(8,5)<F(37,23)<2

# Independent exact lower relaxation: complete the square on row 1/2.
rng=Random(27)
energy_checks=0
for r in range(1,8):
    def nrm(x): return sum(a*a for a in x)
    for _ in range(80):
        a,b,c=(tuple(F(rng.randrange(-7,8),8) for _ in range(r)) for _ in range(3))
        y=tuple((u+v+w)/2 for u,v,w in zip(a,b,c))
        lhs=nrm(a)+nrm(b)+2*nrm(c)
        rhs=(F(8,5)*nrm(y)
             +F(5,2)*nrm(tuple(w-F(2,5)*z for w,z in zip(c,y)))
             +F(1,2)*nrm(tuple(u-v for u,v in zip(a,b))))
        assert lhs==rhs
        energy_checks+=1
    assert (F(2,1)/F(37,23))**r==(F(46,37))**r
    assert (F(2,1)/F(8,5))**r==(F(5,4))**r

print("exact W quantile, true cutoff, and literal-left-only margins passed")
print(f"{right_checks} actual two-sign/full-marker right margin controls passed")
print(f"{energy_checks} exact row-relaxation energy controls; full primitive synthesis and wedge bracket passed")
