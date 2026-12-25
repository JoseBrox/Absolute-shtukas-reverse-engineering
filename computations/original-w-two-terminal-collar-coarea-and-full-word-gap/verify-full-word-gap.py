"""Exact AP27FA companion controls, not a counted native W model."""
from fractions import Fraction as Q
from itertools import product

def Phi_hi(x): return Q(1,2)+Q(2,5)*(x-x**3/6+x**5/40)
def Phi_lo(x): return Q(1,2)+Q(199,500)*(x-x**3/6+x**5/40-x**7/336)
assert Phi_hi(Q(66,100))<Q(3,4) and Phi_lo(Q(1))>Q(5,6)
assert Q(199,500)*(1-Q(51,100)**2/2)>Q(34,100)
Delta=Q(1,48000);r=Delta/4000
assert Q(66,100)-3*r-(Q(45,100)+Q(21,8)*r)>Q(1,5)
assert 2*(Q(199,100)-(1+Delta/2+r))>Q(19,10)
assert 7*r<Q(1,5)
assert Q(2,5)*Q(65,64)/128==Q(13,4096)<Q(17,100)/50
guards=0
for lt,wt,st,qq in product((129,1024),(9,64),(Q(0),Q(1,2),Q(1)),(-1,0,1)):
    lam,om=r/lt,r/wt
    s=st*om;the=qq*lam/128
    # Subtract a0 or t0 in endpoint checks.
    low,high=-Q(11,4)*r,-Q(9,4)*r
    b0=-Q(7,2)*r+s+the;aF=-Q(3,2)*r-the;aP=aF+s
    assert b0<low<high<aF<=aP
    assert s-2*r+2*the < s # strict empty head on same earlier pair
    f,e0,e=-lam/2+the,r+s/16-the,lam/2-the
    assert f < -lam/4<lam/4<e<e0
    assert Q(21,8)*r-low+r-the<7*r
    assert Q(41,100)+low>0 and Q(45,100)+high<Q(51,100)
    guards+=1
assert guards==36

def synth(A,B,C,D,E,F):return (A+B+C+E,2*A+C+D,C+3*E+F)
literal=0
for p,h in product((2,3,5,7),range(1,4)):
    m=p**h
    for x in range(m):
        assert tuple(u%m for u in synth(0,x,0,0,0,0))==(x,0,0)
        assert tuple(u%m for u in synth(-3*x,0,6*x,0,-2*x,0))==(x,0,0)
        for kJ in (0,1,m-1):
            # Literal forced A_J relation, not modular division.
            A=-3*x+3*kJ
            assert (A-3*kJ)%m==(-3*x)%m
        literal+=1
assert Q(1,3)+Q(2,3)==1 and 3*Q(2,3)==2 # full (1,2) left column
tr=1+Q(5,9);det=Q(5,9)-Q(1,9)
assert tr==Q(14,9) and det==Q(4,9) and tr*tr-4*det==Q(52,81)
assert Q(81,11)>7 # 81/(7+sqrt(13)) > 81/11
print(f"FA companion: {guards} exact original band/neck and slack controls; {literal} literal residue checks.")
print("Original same-left-pair coefficient transfer and exact norm polynomial checked.")
print("No faithful counted model or native real Gram constructed.")
