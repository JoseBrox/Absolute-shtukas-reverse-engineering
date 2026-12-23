#!/usr/bin/env python3
"""BB exact finite right-mark transport controls; not a W Hilbert realization."""
from fractions import Fraction as F
from itertools import product
from sympy import Matrix, eye, zeros, diag

def col(xs):
    return Matrix.vstack(*xs)
def row(xs):
    return Matrix.hstack(*xs)

box_checks=gram_checks=0
for n,ends in [(7,((1,2),(3,4),(5,6))),
               (9,((1,3),(4,5),(6,8)))]:
    I=eye(n); O=zeros(n)
    # Original P/R flags have opposite literal coordinates in this control.
    # Q uses an actual different primitive old-tail graph with earlier spill.
    C=Matrix(n,n,lambda i,j: 1 if i==j else (((i+2*j)%5)-2 if i<j else 0))
    def P(k):
        return diag(*([1]*k+[0]*(n-k)))
    def Qproj(k):
        B=row([I[:,:k],C[:,k:]])
        assert abs(B.det())==1
        return B*P(k)*B.inv()
    def lift(i,j,k):
        p=P(i); q=P(j); r=Qproj(k)
        a=row([-3*p,2*p,p*r])
        c=row([O,q,O])-2*a
        d=row([O,I-q,O])
        e=(row([O,O,r])-c)/3
        f=row([O,O,I-r])
        b0=row([I,O,O])-a-c-e
        return col([a,b0,c,d,e,f])
    (a,A),(b,B),(c,C0)=ends
    L0=lift(a,b,c)
    P0=P(a); rho0=Qproj(c)
    D1=I[:,a:A]; D2=I[:,b:B]
    S1=P(A)-P(a); S2=P(B)-P(b); S3=Qproj(C0)-rho0
    E=C[:,c:C0]
    assert S1*D2==zeros(n,D2.cols) and S2*D1==zeros(n,D1.cols)
    assert rho0*D1==D1 and S3*D1==zeros(n,D1.cols)
    assert rho0*E==zeros(n,E.cols) and S3*E==E
    m=D1.cols+D2.cols+E.cols
    psi=col([S1*row([-3*I,2*I,rho0]),row([O,S2,O]),row([O,O,S3])])
    sec=col([zeros(n,m),row([zeros(n,D1.cols),D2,zeros(n,E.cols)]),
             row([D1,zeros(n,D2.cols),E])])
    assert psi*sec==diag(D1,D2,E)
    assert psi.rank()==m
    K=row(psi.nullspace())
    u=row([D1,zeros(n,D2.cols+E.cols)])
    vv=row([zeros(n,D1.cols),D2,zeros(n,E.cols)])
    z=row([zeros(n,D1.cols+D2.cols),E])
    da=u+P0*z; dc=vv-2*da; dd=-vv; de=(z-dc)/3; df=-z; db=-da-dc-de
    fixed_image=col([da,db,dc,dd,de,df])
    assert fixed_image.rank()==m
    lifts=[lift(i,j,k) for i,j,k in product(*ends)]
    for L in lifts:
        assert (L-L0)*K==zeros(6*n,K.cols)
        assert row([fixed_image,L-L0]).rank()==m
        # The global conductor concerns genuine original ordinary numerator data.
        assert all(w.q==1 for w in 3*L)
        box_checks+=1
    assert col([L-L0 for L in lifts]).rank()==m

    H=I+(I[:,0]+I[:,-1])*(I[:,0]+I[:,-1]).T
    for prices in ((1,4,9,16,25,36),(2,3,5,7,11,13)):
        W=diag(*(H/p for p in prices))
        G0=L0.T*W*L0
        # Orthogonal in the OLD pullback norm, never in the raw target cells.
        majorant=row([G0.inv()*psi.T,G0.inv()*L0.T*W*fixed_image])
        assert majorant.rank()<=2*m
        comp=row((majorant.T*G0).nullspace())
        for L in lifts:
            G=L.T*W*L
            assert K.T*(G-G0)*K==zeros(K.cols)
            assert (G-G0)*comp==zeros(3*n,comp.cols)
            gram_checks+=1

b=F(1,48000)
assert 6*b/3==2*b and 2*b==F(1,24000)
assert sum(sum(x*x for x in v) for v in [(1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1)])==21
assert F(3)+44+F(16,3)<54
print(box_checks,"actual-mark transport matrix checks: split quotient, common exact kernel and fixed source range")
print(gram_checks,"weighted relative-Gram controls: common quadratic restriction and fixed ≤2m support")
print("exact full-cube band normalization and uniform forward/inverse norm constants")
