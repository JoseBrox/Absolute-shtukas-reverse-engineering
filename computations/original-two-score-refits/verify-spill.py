#!/usr/bin/env python3
"""Native finite graph control: the second pivot's earlier e1 spill is not contained."""
from sympy import eye, Matrix, zeros
from sympy.matrices.normalforms import hermite_normal_form as hnf

n = 18
I = eye(n)
basis = [I[:,j] for j in range(n)]
r = {j:basis[j]+basis[n-1-j] for j in range(10,n)}
r[15] += basis[12]
r[16] += basis[10]
cols = ((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
q = (2,3,7,2,3,7)
def source(t3):
    return [basis[:10], [r[j] for j in range(10,n)],
            basis[:13], [r[j] for j in range(13,n)],
            basis[:t3], basis[t3:]]
def matrix(t3,scale):
    return Matrix.hstack(*(Matrix.vstack(*(s*z*f for z in col))
                           for col,s,leaf in zip(cols,scale,source(t3)) for f in leaf))
S1 = matrix(16,(1,1,1,1,1,1))
S2 = matrix(15,(1,1,1,1,1,1))
M2 = matrix(15,q)
target = Matrix.vstack(zeros(n,1),zeros(n,1),basis[15])
L = hnf(Matrix.hstack(S1,3*eye(3*n)))
assert any(x.q!=1 for x in L.inv()*target)
assert all(x.q==1 for x in S2.inv()*target)
assert all(x.q==1 for x in M2.inv()*(7*target))
Q = I.copy()
for j in range(10,16):
    Q[:,j] = r[j]
exposed = Q.inv()*basis[15]
assert exposed[15]==1 and exposed[12]==-1
assert abs(S1.det())==3**6
print('Literal second minus-3 source projects to e3 r15 with earlier spill -e3 r12.')
print('Its earlier e1-pivot component is not in the first marked raw image mod 3.')
print('The second diagonal pivot has the original charged 7 times that source.')
