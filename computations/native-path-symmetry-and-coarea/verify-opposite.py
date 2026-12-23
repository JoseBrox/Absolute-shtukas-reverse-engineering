#!/usr/bin/env python3
"""Exact original-triad linear controls; no Gaussian Hilbert model is supplied."""
from itertools import product, permutations
from sympy import Matrix, Rational as F, eye, zeros, kronecker_product as K

I=eye(2); e1,e2=I[:,0],I[:,1]
lines=[e1,e2,e1+e2]
G=Matrix([[1,-F(1,2)],[-F(1,2),1]])
S=-Matrix([[0,1],[1,0]])
T=Matrix([[-1,1],[0,1]])
assert S**2==T**2==I and (S*T)**3==I
group=[I,S,T,S*T,T*S,S*T*S]
assert len({tuple(x) for x in group})==6
assert all(x.T*G*x==G and abs(x.det())==1 for x in group)
def label(x):
    return next(i for i,z in enumerate(lines) if Matrix.hstack(x,z).det()==0)
assert len({tuple(label(C*l) for l in lines) for C in group})==6

def proj(A,H):
    return A*(A.T*H*A).inv()*A.T*H
def quotient_sq(A,D,H):
    # one-dimensional D, target quotient by span A
    P=proj(A,H)
    return (D.T*H*(eye(H.rows)-P)*D)[0]/(D.T*H*D)[0]

# Actual zero graph control and known unitary action ρ=C⊗C on it.
H=K(G,G)
zero=[K(l,I) for l in lines]
assert sum((proj(A,H) for A in zero),zeros(4))==F(3,2)*eye(4)
for i,j in permutations(range(3),2):
    assert (proj(zero[i],H)*proj(zero[j],H)).trace()==F(1,2)
u=Matrix.vstack(*(K(C,C)-eye(4) for C in (S,T))).nullspace()[0]
v=H*u
H2=H+v*v.T  # same original labels and same numerical group action, different form
assert all(K(C,C).T*H2*K(C,C)==H2 for C in group)
assert sum((proj(A,H2) for A in zero),zeros(4))!=F(3,2)*eye(4)

# Marked positive controls with identical pair complements.
B=e1; L=e2; HH=K(G,I)
Dtw=[K(l,l) for l in lines]
Ptw=[(K(l,I)).row_join(K(I,l)) for l in lines]
Dal=[K(l,B) for l in lines]
Pal=[K(l,I).row_join(K(I,L)) for l in lines]
for DA,PA,h,expect in ((Dtw,Ptw,H,F(9,16)),(Dal,Pal,HH,F(3,4))):
    PA=[Matrix.hstack(*p.columnspace()) for p in PA]
    for i,j in permutations(range(3),2):
        assert abs(PA[i].row_join(DA[j]).det())==1
        assert quotient_sq(PA[i],DA[j],h)==expect
    a=[proj(d,h) for d in DA]
    b=[eye(4)-proj(p,h) for p in PA]
    x=[a[i]-b[i] for i in range(3)]
    y=[a[i]+b[i] for i in range(3)]
    def f(X):return (X*X).trace()  # self-adjoint in the declared metric
    m=1
    lhs=9*m-2*sum((a[j]*b[i]).trace() for i,j in permutations(range(3),2))
    rhs=(f(sum(x,zeros(4)))+sum(f(y[i]-y[j]) for i in range(3) for j in range(i+1,3)))/2
    assert lhs==rhs
assert Matrix.hstack(*Dtw).rank()==3 and Matrix.hstack(*Dal).rank()==2

# One prescribed involution preserved while its two graph lines approach
# an invariant complement, NOT orthogonalizing either relative to P.
N=e1+2*e2
assert T*N==N and T*e1==-e1
F0=Matrix.hstack(e1,N)
for eps in (F(1,2),F(1,7),F(1,100)):
    g=F0.inv().T*Matrix.diag(eps**2,1)*F0.inv()
    assert T.T*g*T==g
    assert (e2.T*g*(e1+e2))[0]==(1-eps**2)/4

# Exact normalized native W center floor, if S3 is realized unitarily.
Rmass=1-F(2,3)+1-F(3,4)+1-F(5,6)
Lmass=sum(1-F(a,480)+1-F(2,3) for a in (408,404,400))
assert (Rmass+Lmass/2)/6==F(119,480)
print("zero tight actual-graph controls, same finite unitary action not forcing equality")
print("12 finite positive pair complement/angle checks; twisted versus aligned")
print("single invariant-complement gauge; exact native center signed coarea coefficient")
