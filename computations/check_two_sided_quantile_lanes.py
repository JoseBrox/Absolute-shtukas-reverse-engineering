"""Exact finite-pattern and rational checks for the two-sided quantile lanes."""
from fractions import Fraction as F
from itertools import product

from check_asymmetric_hidden_phase import p, c, A
from check_tail_visible_phase import eps

assert F(81,200)<p[0]<=p[1]< F(49,120)
assert F(11,60)<eps[0]<=eps[1]<F(1,5)
assert c[0]>F(1,4) and A[0]>F(1,4)
scales = [1+F(j,5) for j in range(20)]
for s in scales:
    a=200*s-20
    assert a>=180 and 3*a-F(9,2)>6 # e^6 > 40
    assert F(2,5)*(280*s-10)>80*s
    assert F(11,60)*(a-8)==F(110,3)*s-F(77,15)
    assert 324*s+F(11,60)*(a-8)-8>345*s
    assert F(11,30)*(1000*s+1)-F(11,60)*(a-8)+8==330*s+F(27,2)
    assert 330*s+F(27,2)<345*s
assert 2+2**2+2**3+2**4+2**5+2**6>40 # elementary lower bound e^6 > 2^6
assert F(99,100)*(F(13,100)-2*F(4,1000))-F(1,100)>F(1,10)
assert F(99,100)*(1-2*F(14,100))-F(1,100)>F(2,3)
assert F(1,400)+F(2,4096)+F(1,100)<F(13,1000)
assert (46-3)*F(1,4)>8
assert 69-F(49,150)*201==F(167,50)
assert 200*F(9,25)-69==3
assert 1-2/F(167,50)**2-F(2,9)>F(59,100)
assert F(99,100)*(F(59,100)-2*F(13,1000))-F(1,100)>F(1,2)
assert F(201**2,5)<8081

# Equal-mass array ranks can use a single representative label per forward
# window and lane here; exact capacity for entire real windows is in proof.
marks=[]
for s in scales:
    a=200*s-20
    marks += [(a+1,a-F(7,2)), (-a-1,a-F(15,2))]
assert len({v for _,v in marks})==40
assert len({z for z,_ in marks})==40

def step(h,z,d,fwd,lane):
    out=d*lane
    if abs(h)<=8 and z==fwd: return out,h
    if h==out and abs(z)<=8: return z,fwd
    return h,z
S={0,1,-1,8,-8,9,-9,990,-990,1000,-1000,1001,-1001}
for r,u in marks: S.update([r,-r,u,-u])
for d,h,z in product((-1,1),S,S):
    support=0
    for r,u in marks:
        out=step(h,z,d,r,u)
        assert step(*out,d,r,u)==(h,z)
        if out!=(h,z):
            support+=1
            assert 100<=max(abs(h),abs(z))<1000
    assert support<=1
print("Two-sided inverse lanes, both quantile sign margins, and central absolute defect checked.")
e_lo=F(1957,720)
assert (F(14,5)**2)/(2*F(13,20)**2)>F(46,5)
assert F(64)/(e_lo**9*(1+F(1,5)+F(1,50)))<F(65,10000)
assert F(2)/e_lo**8<F(7,10000)
assert F(2)/e_lo**32<F(1,10000)
assert F(2*7+1+65,10000)==F(8,1000)
assert c[0]>F(7,25) and A[0]>F(7,25)
assert (24-3)*F(7,25)>F(28,5)
assert 2*(F(101,10)+2)<25
assert F(69,2)-F(49,150)*101>F(3,2)
assert 36-F(69,2)==F(3,2)
assert 1+F(9,16)+F(9,16)**2/2>F(5,3)
assert F(99,100)*(F(2,5)-2*F(8,1000))-F(1,100)>F(1,3)
assert F(101**2,5)<2041
print("Sharper standardized support cutoff 25 and negative witness at Y=-100 checked exactly.")
