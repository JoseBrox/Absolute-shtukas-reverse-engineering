#!/usr/bin/env python3
"""Exact retraction bundles and free mixed-restriction defect on three pure rays."""
from itertools import permutations,product
import sympy as S
from sympy.matrices.normalforms import smith_normal_form,ZZ

V=(S.Matrix([1,0]),S.Matrix([0,1]),S.Matrix([-1,-1]))
I=S.eye(2)
def basis(i,j):return S.Matrix.hstack(V[i],V[j])
Q={}
for i,j in permutations(range(3),2):
    A=basis(i,j)
    assert abs(A.det())==1
    Q[i,j]=V[i]*A.inv()[0,:]
    assert Q[i,j]**2==Q[i,j] and Q[i,j]*V[i]==V[i] and Q[i,j]*V[j]==S.zeros(2,1)
for g in permutations(range(3)):
    eps=(-1)**sum(g[i]>g[j] for i in range(3) for j in range(i+1,3))
    for T in (basis(g[0],g[1]),eps*basis(g[0],g[1])):
        for i,j in Q:
            assert T*Q[i,j]*T.inv()==Q[g[i],g[j]]
for i,j,k in permutations(range(3)):
    read=S.Matrix.vstack(basis(i,j).inv()[0,:],basis(i,k).inv()[0,:])
    assert abs(read.det())==1
    assert read*V[i]==S.ones(2,1)
    assert S.Matrix([[1,-1]])*read==basis(i,j).inv()[1,:]
    assert smith_normal_form(S.kronecker_product(read,read),domain=ZZ)==S.eye(4)
T=S.Matrix([[-1,1],[0,1]])
L=S.Matrix([[1,0],[1,-1]])
assert L*T*L.inv()==S.Matrix([[0,-1],[-1,0]])
assert S.kronecker_product(L,L)*S.kronecker_product(T,T)*S.kronecker_product(L,L).inv()==S.kronecker_product(L*T*L.inv(),L*T*L.inv())
# Three-ray obstruction: either pair spans W and has zero intersection
# integrally and after all coefficient changes since each determinant is +/-1.
for i,j,k in permutations(range(3)):
    assert all(abs(basis(r,s).det())==1 for r,s in ((i,j),(i,k),(j,k)))
    q=basis(j,i).inv()[1,:] # quotient by J kills J, sends I to 1
    assert (q*V[j])[0]==0
    assert (q*V[i])[0]==1 and abs((q*V[k])[0])==1
print("all equivariant ray port matrices unit; tensor rank 4; arbitrary pure mixed restriction has free rank-one defect")


diag1=S.diag(1,0);diag2=S.diag(0,1)
E12=S.Matrix([[0,1],[0,0]]);E21=S.Matrix([[0,0],[1,0]])
assert Q[0,1]==diag1 and Q[1,0]==diag2
assert Q[0,2]-Q[0,1]==-E12 and Q[1,2]-Q[1,0]==-E21
blocks=(diag1,E12,E21,diag2)
A=S.Matrix.hstack(*(S.kronecker_product(u,v).reshape(16,1) for u,v in product(blocks,repeat=2)))
assert abs(A.det())==1
print("actual admitted ports generate full matrix algebras integrally")
