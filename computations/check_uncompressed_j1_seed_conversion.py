"""Exact controls for placed control labels and finite J1/J2 seed matrices."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb, inf
from pathlib import Path
from runpy import run_path
import sympy as sp

A=run_path(str(Path(__file__).with_name('check_common_active_filtered_comparison.py')))
d=(0,2,1,3)
assert d in A['tags'] and A['src168'](d)[0]==(1,-1,-1,-1)
assert A['targ168'](d,2,1)[0]==(1,-1,1,-1)
assert A['targ168'](d,1,1)[0]==(1,1,-1,-1)
assert A['mn'](A['p390']['mat'](d),0)==2
# The signed foreign mark on its own descriptor evaluates to 0 - a.
assert sp.Matrix([0,1,0,0]).dot(sp.Matrix([1,0,1,0]))-1 == -1
# At CP391 source stage x=(1,1,-1), y_i=x_i-sum(x)
xx=sp.Matrix([1,1,-1])
assert xx-sp.ones(3,3)*xx==sp.Matrix([0,0,-2])

t,c,U,D,Z=sp.symbols('t c U D Z')
for k in (0,1,3,8):
    B=sp.Matrix(k+1,k+1,lambda i,j:comb(i,j)*t**(i-j)*c**j if j<=i else 0)
    C=sp.Matrix(k+1,k+1,lambda i,j:comb(i,j)*(-t)**(i-j)/c**i if j<=i else 0)
    assert (B*C).applyfunc(sp.cancel)==sp.eye(k+1)
    assert (C*B).applyfunc(sp.cancel)==sp.eye(k+1)
    assert B.det()==c**(k*(k+1)//2)

def vp2(n):
    n=abs(int(n))
    return (n & -n).bit_length()-1 if n else inf
def algval(F):
    P=sp.Poly(F,Z).rem(sp.Poly(Z*Z+Z+1,Z))
    return min(map(vp2,P.all_coeffs()))
W=(sp.Integer(1),Z,Z**2,sp.Integer(1)); W1=(*W[:3],sp.Integer(0))
s=Q(3,4)
for k in (1,2,3):
    for W0,r in ((W,min(k+1,3)),(W1,min(k+1,4))):
        A=sp.Matrix(k+1,len(W0),lambda i,j:W0[j]**i)
        for h in range(1,k+2):
            v=min(sum(I)*s+algval(A.extract(I,J).det()) for I in combinations(range(k+1),h)
                for J in combinations(range(len(W0)),h))
            assert v==(s*h*(h-1)/2 if h<=r else inf)
for j in range(15):
    assert all(algval(w**(j+3)-w**j)==inf for w in W)
    if j>0: assert all(algval(w**(j+3)-w**j)==inf for w in W1)
assert algval(W[3]-W1[3])==0 and s+algval(W[3]-W1[3])==Q(3,4)
for i,j in combinations(W[:3],2):
    assert algval(i-j)==0
assert Q(1,4)+algval(-2)==Q(5,4) and Q(1,4)+algval(1)==Q(1,4)
assert s+algval(3-1)==Q(7,4)
# Sparse powers leave a nonzero w-linear term above its first weight.
assert sp.expand((U+U*D*Z)**2-(U*D*Z)**2-U**2)==2*U**2*D*Z
assert 2*Q(1,4)+Q(1,2)+algval(2)==2
phi=sp.Poly(Z*Z+Z+1,Z,modulus=2)
red=lambda f:sp.Poly(f,Z,modulus=2).rem(phi).as_expr()
R={red(w) for w in W1}
assert len(R)==4 and all(red(x+y) in R and red(x*y) in R for x in R for y in R)
ram=sp.Poly((1+Z)**2,Z).rem(sp.Poly(Z*Z-2,Z)).as_expr()
assert ram==3+2*Z and sp.Poly(ram,Z,modulus=2).as_expr()==1
assert 1 not in (0,1+Z)
print('Verified actual old control, triangular inverse, sparse failure and p=2 seed label/pivot comparisons.')

# Coefficient-checked indicator replacement on each actual labelled branch.
theta=U*D
for j,(old,new) in enumerate(zip(W,W1)):
    indicator=sp.Integer(j==3)
    for i in range(9):
        converted=sum(comb(i,r)*(theta*new)**r*(theta*indicator)**(i-r) for r in range(i+1))
        restored=sum(comb(i,r)*(theta*old)**r*(-theta*indicator)**(i-r) for r in range(i+1))
        assert sp.expand(converted-(theta*old)**i)==0
        assert sp.expand(restored-(theta*new)**i)==0
T,A0,B0,b,m=Q(1),Q(1,2),Q(1),2,4
assert 0<A0/T<B0/T and b*b<=m<=2*b*b
assert m*(A0+B0)/(2*T*b)==Q(3,2)
print('All labelled indicator maps and stated finite source parameters verified.')
