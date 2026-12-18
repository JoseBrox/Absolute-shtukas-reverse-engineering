#!/usr/bin/env python3
"""Exact controls for fixed scalar, both-anchor and two-polar receiver."""
from itertools import product
from sympy import Matrix, ZZ, diag, eye, kronecker_product, zeros
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form

T0=Matrix([[-1,1],[0,1]])
T1=Matrix([[1,0],[1,-1]])
T=(T0,T1)
I=eye(2)
H=diag(1,-1)
X=Matrix([[0,1],[0,0]])
Y=Matrix([[0,0],[1,0]])
D=(H,X,Y)
J0=Matrix([[1,-2],[2,-1]])
g=Matrix([1,1]); v=Matrix([1,-1]); e2=I[:,1]
assert all(t*J0==-J0*t for t in T)
assert J0*g==-v and J0*v==3*g
def dvec(M): return Matrix([M[0,0],M[0,1],M[1,0]])
R=[Matrix.hstack(*(dvec(t*A*t) for A in D)) for t in T]
Q=Matrix([[1,-1,1],[-1,2,-1],[1,-1,2]])
assert Q.det()==1 and all(Q*r.T==r*Q for r in R)
F=Matrix.hstack(*D)
Gt=Matrix.hstack(*(sum((Q[i,j]*D[i] for i in range(3)),zeros(2)).T for j in range(3)))
G=Gt.T
P=eye(8); P[:2,2:]=F; P[2:,:2]=G; P[2:,2:]=eye(6)+G*F
Pd=P.inv().T
assert P.det()==1 and Pd[:2,:2]==eye(2)+(F*G).T and Pd[:2,2:]==-Gt
for t,r in zip(T,R):
    A=diag(t,kronecker_product(r,t))
    assert A*P==P*A and A.T*Pd==Pd*A.T

# Minimal graph row observer in each private lane. An exact unit determinant
# using only authentic phase words with primal anchors, but both phase polarities.
V=eye(4)
V[2:,:2]=I+T0
old=Matrix([[1,1,0,0],[0,0,1,1]])
A=old[0,:]*diag(T0,T0)*V.T
B=old[0,:]*diag(T1,T1)*V.inv().T*V
assert [A[1]-A[0],A[3]-A[2]]==[3,2]
assert [B[1]-B[0],B[3]-B[2]]==[2,1]
assert abs(Matrix.vstack(old,A,B).det())==1
u=Matrix([[1,1]])
R0=Matrix.vstack(u,u*T0)
assert R0*g==Matrix([2,1]) and R0*(I+T0)*g==Matrix([3,3])
assert R0.det()==3 and abs(Matrix.vstack(u,u*T0.T).det())==1
for t in T:
    assert all(int(x[1]-x[0])%3==0 for x in (R0*t).tolist())

# Exact source U^7=6, simultaneously Eisenstein at 2 and 3. Use the actual
# inherited generators, actual receiver maps, and no coefficient resaturation.
n=7
U=zeros(n)
for i in range(n-1): U[i+1,i]=1
U[0,n-1]=6
Z=eye(n)
I2=eye(2)
def src(x,a,y,b):return Matrix.hstack(kronecker_product(x,U**a),kronecker_product(y,U**b))
def diag_ideal(a,b):return src(I2[:,0],a,I2[:,1],b)
def column_lattice(A):return hermite_normal_form(A)
def same(A,B):return column_lattice(A)==column_lattice(B)
def copies(M,S):return [kronecker_product(M[i],S) for i in range(len(M))]
def transformed(S,c,dual):
    out=[]
    d0=kronecker_product(eye(2),Z)
    if dual:
        d0 += kronecker_product((F*G).T,U**(2*c))
    out.append(d0*S)
    for i in range(3):
        A=(-Gt[:,2*i:2*i+2] if dual else F[:,2*i:2*i+2])
        out.append(kronecker_product(A,U**c)*S)
    return Matrix.hstack(*out)

def base_length(A,prime,h):
    C=Matrix.hstack(A,prime**h*eye(A.rows))
    ds=smith_normal_form(column_lattice(C),domain=ZZ).diagonal()
    v=0
    for a0 in ds:
        a=abs(int(a0))
        while a%prime==0:a//=prime; v+=1
    return v

a,b,K=5,7,4
J=src(v,a,e2,b)
Pold=diag_ideal(K,K+1)
top=kronecker_product(g,U**(K+4))
count=0
for dual in (False,True):
    for c in (0,1,2,3):
        assert same(transformed(J,c,dual),src(v,a,e2,a+min(c,b-a)))
        count+=1
    assert same(transformed(top,0,dual),diag_ideal(K+4,K+4))
    assert same(transformed(Pold,1,dual),Pold)
    for p,h in product((2,3),(1,2,3,4)):
        assert base_length(J,p,h)-base_length(transformed(J,0,dual),p,h)==2
        assert base_length(J,p,h)-base_length(transformed(J,1,dual),p,h)==1
        assert base_length(Pold,p,h)==base_length(transformed(Pold,1,dual),p,h)
        count+=3
print("exact two-polar authentic graph words, equivariant unimodular dual,",
      count,"common U^7=6 branch/depth checks")
