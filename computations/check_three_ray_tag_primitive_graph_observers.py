#!/usr/bin/env python3
"""Exact tests of the actual rank-three ray-tag observer."""
from itertools import product
from sympy import BlockMatrix, Matrix, ZZ, diag, eye, kronecker_product, symbols, expand, zeros
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form

C=Matrix([[0,-1],[1,-1]])
h=Matrix([[0,-1],[-1,0]])
c=Matrix([[0,0,1],[1,0,0],[0,1,0]])
ref=eye(3)[:,[0,2,1]]
G=kronecker_product(c,C)
H=kronecker_product(ref,h)
charts=[eye(6),G,G**2,H,G*H,G**2*H]
K=Matrix([[0,0,1,0,0,0],[0,0,0,0,0,1],[1,0,0,0,0,0],[1,0,0,0,-1,1],[0,1,1,-1,0,0],[0,1,0,0,0,0]])
s=Matrix([1,-1,1,2,-2,-1])
r=[Matrix([[int(j//2==i) for j in range(6)]]) for i in range(3)]
def sm(M):
    return tuple(abs(int(a)) for a in smith_normal_form(M,domain=ZZ).diagonal() if a)
assert K*K==eye(6) and all(K*g==g*K and g*s==s for g in charts)
fixed=Matrix.vstack(*(g-eye(6) for g in charts))
assert sm(fixed)==(1,)*5 and fixed*s==zeros(fixed.rows,1)
L=Matrix.vstack(r[0],r[0]*G,r[0]*G**2,r[0]*K,r[0]*K*G)
assert L*s==zeros(5,1) and abs(Matrix.vstack(L,r[0]*G.T).det())==1
assert (r[0]*G.T*s)[0]==-1
assert K.T*s-3*s==4*Matrix([0,0,-1,-1,1,1])
assert (r[0]*G*K.T*s)[0]==-4
assert sm(Matrix.vstack(L,r[0]*G*K.T))==(1,)*5+(4,)
for j in range(3):
    R=Matrix.vstack(*(r[j]*g for g in charts))
    assert sm(R)==((1,)*3 if not j else (1,)*3+(3,)*3)
    assert sm(Matrix.vstack(R,R*K))==((1,)*5 if not j else (1,)*5+(3,))
    if j: assert abs((r[j]*K.T*s)[0])==1
rays=[Matrix([1,0]),Matrix([0,1]),Matrix([1,1])]
for i,j in product(range(3),repeat=2):
    if i==j: continue
    E=Matrix.hstack(rays[i],rays[j]); Pi=E*diag(1,0)*E.inv()
    section=kronecker_product(eye(3),rays[i])
    assert sm(L*section)==(1,1,1)
    assert any(int(x)%3 for x in L*kronecker_product(eye(3),Pi)*s)
for j in range(3):
    E=eye(6)[:,[2*j,2*j+1]]
    assert sm(L*E)==(1,1)
    assert any(int(x)%3 for x in L*E*E.T*s)

# Genuine old cross block on the isolated physical middle reads each
# coordinate, so actual cyclic movement of tags gives three unit blocks.
X=eye(6)[:2,:]
assert abs(Matrix.vstack(X,X*G,X*G**2).det())==1
assert abs(Matrix.vstack(X,X*G.T,X*(G.T**2)).det())==1

def stationary(A0,A1):
    A2=h*A1*h
    return BlockMatrix([[C**i*[A0,A1,A2][(j-i)%3]*C**(-i)
                         for j in range(3)] for i in range(3)]).as_explicit()
p,q,a,b,c0,d=symbols('p q a b c0 d')
A0=Matrix([[p,q],[q,p]])
A1=Matrix([[a,b],[c0,d]])
M=stationary(A0,A1)
assert M*G==G*M and M*H==H*M
z=(M.T*s).applyfunc(expand)
D=(z-z[0]*s).applyfunc(expand)
assert D.subs({q:0,b:0,c0:0})==4*(d-a)*Matrix([0,0,1,1,-1,-1])
E=eye(2)
N=stationary(zeros(2),Matrix([[0,0],[1,0]]))
assert stationary(zeros(2),diag(1,0))==K
assert (N.T*s)[3]-2*(N.T*s)[0]==1
assert (K.T*s)[3]-2*(K.T*s)[0]==-4

# Base-2/3 local checks on U^7=6; exact truncated quotient images, no
# assertion that K+U*N is a global unit at unrelated primes.
U=zeros(7)
for i in range(6):U[i+1,i]=1
U[0,6]=6
I=eye(7)
def same_at(A,B,p,h0):
    R=(p**h0)*eye(A.rows)
    return hermite_normal_form(Matrix.hstack(A,R))==hermite_normal_form(Matrix.hstack(B,R))
W=kronecker_product(Matrix([[0,1],[1,0]]),U)
BT=eye(14)+W
P0=diag(U**4,U**5); P1=diag(U**5,U**4); section_on=diag(U**5,U**5)
def lengths(A,p,h0):
    s=sm(hermite_normal_form(Matrix.hstack(A,(p**h0)*eye(A.rows))))
    count=0
    for a in s:
        while a%p==0: a//=p;count+=1
    return count
for p0,h0 in product((2,3),(1,2,3,4)):
    assert all(same_at(BT*J,J,p0,h0) for J in (P0,P1,section_on))
    assert lengths(Matrix.hstack(4*I,U),p0,h0)==(1 if p0==2 else 0)
    assert lengths(4*I,p0,h0)==(7*min(2,h0) if p0==2 else 0)
print("exact primal/dual row and section profiles, six equivariant blocks, 40 common U^7=6 receiver tests")
