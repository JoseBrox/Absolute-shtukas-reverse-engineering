#!/usr/bin/env python3
"""AS exact finite pair-law and quantile controls. Not an actual global AP20d model."""
from itertools import permutations
from math import factorial
from fractions import Fraction as F
from sympy import Matrix, eye, zeros, kronecker_product as kron

def kronecker_product(a,b):
    return kron(a,b) if a.cols and b.cols else zeros(a.rows*b.rows,0)

def cat(xs):
    return Matrix.hstack(*xs)

# Native outer zero chart and inner three-amplitude obstruction block.
E, A = eye(2), eye(3)
ell = [E[:,0], E[:,1], E[:,0]+E[:,1]]
ee = [A[:,i] for i in range(3)]
w = [sum((ee[j] for j in range(3) if j!=i),zeros(3,1)) for i in range(3)]
plane = [cat([ee[j] for j in range(3) if j!=i]) for i in range(3)]
B = [[A,plane[i],w[i],zeros(3,0)] for i in range(3)]
L = [[zeros(3,0),w[i],plane[i],A] for i in range(3)]

def integral_coordinates(M,X):
    R=M.inv()*X
    assert all(x.q==1 for x in R)
    return R
def same_lattice(M,X,Y):
    X,Y=integral_coordinates(M,X),integral_coordinates(M,Y)
    assert X.cols==Y.cols
    if Y.cols:
        coords=Y.gauss_jordan_solve(X)[0]
        assert all(x.q==1 for x in coords)
        assert abs(coords.det())==1

tables=0
for i,j in permutations(range(3),2):
    k=3-i-j
    Mi=cat([w[j],ee[k],w[i]])  # positive on i; negative on j
    Mj=cat([w[i],ee[k],w[j]])  # positive on j; negative on i
    basis=cat([kronecker_product(Mi,ell[i]),kronecker_product(Mj,ell[j])])
    assert abs(Mi.det())==abs(Mj.det())==abs(basis.det())==1
    for c in range(4): # threshold intervals, never place a finite threshold at an atom
        d_i=kronecker_product(B[i][c],ell[i])
        d_j=kronecker_product(B[j][c],ell[j])
        p_i=cat([kronecker_product(A,ell[i]),kronecker_product(L[i][c],ell[j])])
        p_j=cat([kronecker_product(A,ell[j]),kronecker_product(L[j][c],ell[i])])
        for X,Y in (
                (d_i,basis[:,c:3]),(d_j,basis[:,3+c:]),
                (p_i,basis[:,:3+c]),(p_j,cat([basis[:,3:],basis[:,:c]]))):
            same_lattice(basis,X,Y)
            tables+=1
        assert abs(cat([p_i,d_j]).det())==abs(cat([p_j,d_i]).det())==1
        # A true band (different thresholds in one opposite frame).
        for z in range(c,4):
            same_lattice(basis,kronecker_product(Mi[:,c:z],ell[i]),basis[:,c:z])
            same_lattice(basis,kronecker_product(Mj[:,c:z],ell[j]),basis[:,3+c:3+z])
            tables+=2

def common_rank(mats):
    normals=[v for M in mats for v in M.T.nullspace()]
    return mats[0].rows-cat(normals).rank() if normals else mats[0].rows

assert [common_rank([B[i][c] for i in range(3)]) for c in range(4)]==[3,0,0,0]
assert [common_rank([L[i][c] for i in range(3)]) for c in range(4)]==[0,0,0,3]
s12=Matrix([[0,1],[1,0]])
s23=Matrix([[1,-1],[0,-1]])
for perm,g in [((1,0,2),s12),((0,2,1),s23)]:
    T=cat([A[:,perm[i]] for i in range(3)])
    for i in range(3):
        assert cat([g*ell[i],ell[perm[i]]]).rank()==1
        for c in range(4):
            for coll in (B,L):
                assert cat([T*coll[i][c],coll[perm[i]][c]]).rank()==coll[i][c].cols
print(tables,"original typed pair grid checks; all six ordinary split determinants are units")

checks=0
for n in (1,2,3,7,19,100):
    total=3*n
    for a in range(total+1):
        for b in range(a,total+1):
            # Quantile points are cell midpoints; cut bounds are cell endpoints.
            count=max(0,min(n,b-2*n)-max(0,a))
            assert 3*count==max(0,3*(b-a)-2*total)
            checks+=1
print(checks,"equally spaced quantile rank checks; exact common-core lower/attainment")

# Rigorous Gaussian constants, no floating point. Taylor with signed remainder.
def int_exp_poly(a,b,degree):
    return sum((-1)**k*(b**(2*k+1)-a**(2*k+1))
               / (2**k*factorial(k)*(2*k+1)) for k in range(degree+1))
def exp_poly(x,degree):
    return sum((-x)**k/factorial(k) for k in range(degree+1))
# Phi(t2)=3/4. The inequalities phi(0)<2/5 and phi(0)>199/500
# follow from Archimedes' bounds 223/71<pi<22/7.
assert F(223,71)>F(25,8)
assert 2*F(22,7)*F(199,500)**2<1
assert F(2,5)*int_exp_poly(F(0),F(2,3),2)<F(1,4)
assert F(199,500)*int_exp_poly(F(0),F(7,10),1)>F(1,4)
assert F(199,500)*exp_poly(F(9,32),3)>F(3,10)
assert F(199,500)*exp_poly(F(1,2),3)>F(6,25)
assert (F(3,4)-F(21,40))*F(3,10)+(1-F(3,4))*F(6,25)==F(51,400)
assert F(51,400)-F(1,8)==F(1,400)

# Uniform upper on the half-normal mass of every [a,b] with b<3a.
# The unique maximum for b=3a is at a^2=log(3)/4 in standard units.
lo,hi=F(131,250),F(21,40)
Llog=sum(2*F(1,2)**(2*k+1)/(2*k+1) for k in range(5))
Ulog=Llog+2*F(1,2)**11/(11*(1-F(1,4)))
assert 4*lo**2<Llog<Ulog<4*hi**2
assert F(4,5)*int_exp_poly(lo,3*hi,6)<F(1,2)
print("exact Gaussian constants: cone band mass <1/2; W center t2 certificate >51/400")
