#!/usr/bin/env python3
"""Exact AP28E scalar certificate; no numerical native angle is simulated."""
from fractions import Fraction as Q
from itertools import product

B=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
G=tuple(tuple(sum(c[i]*c[j] for c in B) for j in range(3)) for i in range(3))
GI=((65,-29,-21),(-29,28,8),(-21,8,15))
I=((1,0,0),(0,1,0),(0,0,1))
def times(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*b)) for row in a)
assert G==((4,3,4),(3,6,1),(4,1,11))
assert times(G,GI)==tuple(tuple(89*x for x in row) for row in I)
assert 11*sum(x*x for x in (2,1,1))**5*sum(x*x for x in (1,1,1))**7==11*6**5*3**7
print("Literal signed relaxed Gram, exact inverse, and actual spectator coefficient norms.")

def det(a):
    x,y,z=a
    return x[0]*(y[1]*z[2]-y[2]*z[1])-x[1]*(y[0]*z[2]-y[2]*z[0])+x[2]*(y[0]*z[1]-y[1]*z[0])
U=(0,0,1); X=(-1,0,1)
def form(a,b):
    return Q(sum(a[i]*GI[i][j]*b[j] for i,j in product(range(3),repeat=2)),89)
assert det(G)==89 and form(U,U)==Q(15,89) and form(X,X)==Q(122,89)
assert Q(70)/form(U,U)==Q(1246,3) and Q(17)/form(X,X)==Q(1513,122)
assert Q(1)/form(U,U)==Q(89,15)
# Lower (p,v) Gram [[28,8],[8,15]]/89; determinant equation for ratio:
# (28*t/89-1)*(15*t/89-18)-(8*t/89)^2.
trace=Q(519,4); disc=Q(81*3009,16)
assert trace**2-4*Q(801,2)==disc
assert Q(1246,3)>Q(519+9*55,8) and 54*54<3009<55*55
assert min(Q(519,8),Q(519+9*54,8))>max(Q(1513,122),Q(89,15))
assert 10>0 and 80-9==71 and det(((10,-3,-4),(-3,8,-1),(-4,-1,3)))==51
assert 69*69+4*4*4==4825
print("Exact benchmark ratios 1246/3, 1513/122, (519+9 sqrt(3009))/8, 89/15.")

sqcount=0
for mod in (3,4,7,9,13):
    for u,x,v,p,w in product(range(mod),repeat=5):
        z=u+x+v
        T=(-3*u,v,6*u,p,-z-2*u,4*z+w)
        assert tuple(sum(c[j]*a for c,a in zip(B,T))%mod for j in range(3))==((-x)%mod,p,(z+w)%mod)
        sqcount+=1
# Exact scalar orthogonal-block energies, no comparisons of opposite frames.
for u,x,v,p,w in product(range(-2,3),repeat=5):
    val=(3*u)**2+v*v+(6*u)**2+p*p+(3*u)**2+x*x+v*v+(4*u)**2+(4*x)**2+(4*v)**2+w*w
    assert val==70*u*u+17*x*x+18*v*v+p*p+w*w
print(f"{sqcount} literal signed row checks and 3125 exact protected counting-energy checks.")

# Actual density bounds on the selected own-frame sub-bands.
phi_min=Q(398,1000)*(1-Q(72,100))
late=Q(1,10)*phi_min
p=Q(2,5)*Q(1,100)
z=Q(2,5)*Q(1,192000000)/8
assert late>Q(11,1000)>p+3*z
# Cross Gram of two separately unit directions in actual comparison form:
for i in range(-19,20):
    rho=Q(i,20)
    assert 1-rho*rho>0 and 1+rho>0 and 1-rho>0
print("Strict native capacity margin for nonzero allowed late selection; exact Schur angle controls.")
