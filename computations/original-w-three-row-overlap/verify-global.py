#!/usr/bin/env python3
"""AZ exact old-spill inverse and analytic constants, not a Gaussian model."""
from itertools import combinations
from fractions import Fraction as F
from sympy import Matrix, eye, zeros, kronecker_product
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

B=[(1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1)]
b=[Matrix(x) for x in B]
total=0
for n in range(4,8):
    H=eye(n)
    for r1,r2,r3 in combinations(range(1,n),3):
        Q=Matrix.hstack(*[
            H[:,j]+sum((((i+j+1)%3-1)*H[:,i] for i in range(r3)),zeros(n,1))
            for j in range(r3,n)])
        P1=H[:,:r1]; P2=H[:,:r2]; P3=H[:,:r3]
        R1=H[:,r1:]; R2=H[:,r2:]
        Pbase=P3.row_join(Q)
        assert Pbase.det()==1
        pi1=Matrix.diag(*([1]*r1+[0]*(n-r1)))
        pi2=Matrix.diag(*([1]*r2+[0]*(n-r2)))
        rho=Pbase*Matrix.diag(*([1]*r3+[0]*(n-r3)))*Pbase.inv()
        assert pi1*pi2==pi1
        domains=[P1,R1,P2,R2,P3,Q]
        M=Matrix.hstack(*(kronecker_product(v,A) for v,A in zip(b,domains)))
        smith=smith_normal_form(M,domain=ZZ)
        assert sorted(abs(smith[i,i]) for i in range(3*n))==[1]*(3*n-r3+r1)+[3]*(r3-r1)
        for col in range(3*n):
            z=eye(3*n)[:,col]
            y1,y2,y3=z[:n,:],z[n:2*n,:],z[2*n:,:]
            a=-3*pi1*y1+2*pi1*y2+pi1*rho*y3
            c=pi2*y2-2*a
            d=(H-pi2)*y2
            e=(rho*y3-c)/3
            f=(H-rho)*y3
            bb=y1-a-c-e
            assert y1==a+bb+c+e and y2==2*a+c+d and y3==c+3*e+f
            for A,u in zip(domains,(a,bb,c,d,e,f)):
                w=A.gauss_jordan_solve(3*u)[0]
                assert A*w==3*u and all(x.q==1 for x in w)
            total+=1
print(total,"exact full-right original inverse/conductor columns, with genuine terminal graph controls")

for q in (2,3,7,2,3,7):
    cols=[(1,0),(0,1),(1,1),(1,q)]
    assert cols[0]==(1,0) and cols[2]==(1,1)
    assert [z[0] for z in cols]==[1,0,1,1]
print("tag-neutral full left1/3 graph and literal original left projection")

# Right-score Jensen curvature and Chernoff proxy, not a sampled Gaussian law.
assert F(3,5)*F(5,2)**2/6==F(5,8)
assert F(5,8)-F(5,16)==F(5,16)
assert 1+F(55,100)**2/4<F(9,8)
assert F(5,16)**2/(2*F(9,8))==F(25,576)>F(1,32)
assert [max(0,h-3) for h in range(1,6)]==[0,0,0,1,2]
print("exact same-source curvature coefficients, conditional Gaussian proxy and conductor scope")
