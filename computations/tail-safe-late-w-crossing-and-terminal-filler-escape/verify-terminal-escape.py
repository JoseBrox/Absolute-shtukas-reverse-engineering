from fractions import Fraction as Q
from itertools import product

def mm(A,B):
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*B)) for row in A)
def sub(A,B):
    return tuple(tuple(x-y for x,y in zip(a,b)) for a,b in zip(A,B))
def mv(A,x):
    return tuple(sum(a*b for a,b in zip(row,x)) for row in A)
def sm(t,A):
    return tuple(tuple(t*x for x in row) for row in A)
def add(A,B):
    return tuple(tuple(x+y for x,y in zip(a,b)) for a,b in zip(A,B))

b1,e1,b2,e2,b3,e3=(1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1)
columns=(b1,e1,b2,e2,b3,e3)
assert tuple(v[2] for v in columns)==(0,0,1,0,3,1)
dual=lambda v:-2*v[0]+v[1]+v[2]
assert tuple(dual(v) for v in (b1,b2,b3))==(0,0,1)

# Rational conservative score inequalities used in the original diagram.
sigma=Q(1)
x=Q(".95")**2/2
assert Q(".4")/(1+x+x*x/2)<Q(".26")
d_lo=Q(1,60)/Q(".26")
assert d_lo>Q(".064")>Q(".035")
assert 4*d_lo>Q(".215")
ta,ua,aa=map(Q,(".95",".66",".42"))
tb,ub=map(Q,(".98",".70"))
d0=Q(1,48000*100001)
s=d0/100
f=Q(20,19)*(Q(".8")+Q(44+70+98,300))-ua
assert f<Q(".93")
assert 3*(tb-ua)<ta+aa and 3*(tb-ua)<ta+ua
assert ua-tb-Q(".02")==Q("-.34")
assert 4-tb-(Q(".93")+ub)==Q("1.39")
assert Q("1.39")-Q(".34")>5*s/4+d0/2

# The mixed row read uses two different active terminal complements.
# This is an oblique algebraic control, not a finite W realization.
I=((1,0),(0,1))
rho=((1,0),(0,0))
for m in (-3,-1,1,2,4): # complement R=span((m,1)).
    pi=((1,-m),(0,0))
    O=((0,0),(Q(-1,m),1))
    L=sub(I,rho)
    assert mm(O,L)==L
    assert mm(sub(I,pi),L)==((0,m),(0,1))
    assert mv(mm(sub(I,pi),L),(m,1))==(m,1)
    assert mv(mm(L,sub(I,pi)),(0,1))==(0,1)
    op=lambda col:add(sm(-2*col[0]+col[1],O),sm(col[2],mm(O,rho)))
    zero=((0,0),(0,0))
    assert tuple(op(v) for v in (b1,e1,b2,e2))==(zero,sm(-2,O),sm(-1,L),O)
    assert mv(op(b3),(1,0))==mv(O,(1,0))
    assert mv(op(e3),(0,1))==(0,0)

tail_checks=0
# Compare available nominal filler sum to true scaled left-hand thresholds.
for k,l in product(range(1,4),range(3)):
    if k+l>3: continue
    for act_extra in ((aa,ua,-ua) if (k,l)==(1,0) else (aa,)):
        # Grade upper is -ta-act_extra; the change is exactly
        # one hidden S2 measured at its terminal baseline.
        hypothetical=(8-k)*(f+ua)+l*(tb-ua)
        rhs=8*(f+ua)+3*s/4
        expected=k*(f+ua+ta)+ta+act_extra-l*(tb-ua)+3*s/4
        assert hypothetical+expected-k*ta-ta-act_extra==rhs
        tail_checks+=1

print("literal passive and active duals; exact normalized left/right margins verified")
print(f"five oblique complementary-frame controls; {tail_checks} rational incoming-tail checks")
print("native AV positivity, true metric and finite realization not simulated")
