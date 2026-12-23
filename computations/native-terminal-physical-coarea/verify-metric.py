#!/usr/bin/env python3
"""Finite exact algebra checks for the metric gates, not a Gaussian realization."""
from sympy import Matrix, Rational as F, diag, eye, kronecker_product as K

# Local two-direction control: k, e; D=e−k, E=e. The original source
# sign pattern is all plus on the early coordinate and --- on its quotient.
k,e=Matrix([1,0]),Matrix([0,1])
d=e-k
right=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
phys=(k,d,k,d,k,e)
qs=(2,3,7,2,3,7)
cols=[]; RR=[]
for r,v,q in zip(right,phys,qs):
    b=K(Matrix(r),v)
    RR.append(b)
    cols.extend([K(b,Matrix([1,0])),K(b,Matrix([1,q]))])
FR=Matrix.hstack(*RR)
Full=Matrix.hstack(*cols)
assert abs(FR.det())==1 and abs(Full.det())==1764

Y=Matrix.hstack(*(K(K(Matrix([1,0,0]),e),eye(2)[:,j]) for j in (0,1)))
L=Full.inv()*Y
# Right-minus1 is the second r; the original left factor times those
# two source coefficients gives exactly D with the requested left vector.
assert Matrix([[1,1],[0,qs[1]]])*L[2:4,:]==eye(2)

for eps in [F(1,2),F(1,10),F(1,100),F(1,10**6)]:
    # Preserve the unit determinant of the ambient physical metric; D ⟂ E.
    H=Matrix([[1+eps**2,eps**2],[eps**2,eps**2]])/eps
    assert H.det()==1 and (d.T*H*e)[0]==0
    assert (e.T*H*e)[0]==eps and (d.T*H*d)[0]==1/eps
    Gout=K(K(eye(3),H),eye(2))
    inputGram=diag(*[value for v in phys for value in [(v.T*H*v)[0]]*2])
    Eout=Y.T*Gout*Y
    Epre=L.T*inputGram*L
    assert Eout==eps*eye(2)
    diff=Epre-Eout/(54*eps**2)
    assert diff[0,0]>=0 and diff[1,1]>=0 and diff.det()>=0
    # Genuine chart change fixing k and sending d=e−k to e.
    shear=Matrix([[1,1],[0,1]])
    assert shear*k==k and shear*d==e and shear.T*H*shear!=H

# Two distinct quotient terms: restricted inverse vs inverse compression.
C=Matrix([[F(1,2),F(1,4)],[F(1,4),F(1,2)]])
assert C.inv()[0,0]==F(8,3) and 1/C[0,0]==2
print("fixed-coefficient finite control: 4 unit-covolume metrics, forced inverse coordinate in six coefficient rows, restricted-inverse distinction")
