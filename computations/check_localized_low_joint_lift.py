#!/usr/bin/env python3
"""Exact matrix and lattice controls for the CP262 localized private low lift."""
from collections import Counter
import sympy as s
from sympy.matrices.normalforms import hermite_normal_form as hnf, smith_normal_form as smith
I=s.eye
Z=s.zeros
D=s.diag
M=s.Matrix
T=M([[-1,1],[0,1]])
Q=M([[1,0],[1,-1]])
assert Q*T==M([[0,-1],[-1,0]])*Q
x,y,z,w=s.symbols('x y z w')
K=M([[x,y],[z,w]])
assert K+T*K*T==M([[2*x-z,-x+z+w],[0,2*w+z]])
assert M([[2,0],[3,-1]])+T*M([[2,0],[3,-1]])*T==I(2)
assert M([[0,0],[-1,1]])+T*M([[0,0],[-1,1]])*T==I(2)

def smith_factors(A):
    B=smith(A,domain=s.ZZ)
    return sorted(abs(int(B[i,i])) for i in range(min(B.shape)) if B[i,i])
def monomial_pivots(B):
    piv=[]
    for i in range(B.rows):
        vals=[abs(int(v)) for v in B.row(i) if v]
        assert len(vals)==1
        piv.append(vals[0])
    return piv
def monomial_membership(B,A):
    return all(int(x)%p==0 for i,p in enumerate(monomial_pivots(B)) for x in A.row(i))
def apery(d,L,M):
    seen={}
    n=0
    while len(seen)<d:
        if any((n-r*L)%M==0 for r in range(n//L+1)):
            seen.setdefault(n%d,n)
        n+=1
    return sorted(seen.values())
def powmat(r,m,b):
    e=len(b);where={u%e:i for i,u in enumerate(b)}
    out=Z(e)
    for j,u in enumerate(b):
        i=where[(u+r)%e]
        delta=u+r-b[i]
        assert delta>=0 and delta%e==0
        out[i,j]=m**(delta//e)
    return out
cases=0
for k in range(1,6):
    m=3*2**k
    for Mx,Ly,e in [(2,3,1),(2,3,2),(2,3,3),(10,3,1)]:
        n=Mx*Ly
        # The strict exponent-e refinement is free of rank e^2 over the
        # old pair, so an old Cart quotient repeats e^2 times.
        xsmall=M([[0,m],[1,0]])
        # Independent Cartesian residual slots have identical matrices;
        # verify one slot and use the exact n-fold direct decomposition.
        XX=xsmall
        S=D(I(2),XX)
        qS=D(XX,I(2))
        ZI=I(4)
        TT=s.kronecker_product(T,ZI)
        assert hnf(M.hstack(S,qS))==ZI
        assert hnf(M.hstack(D(S,qS),TT*D(S,qS)))==D(ZI,hnf(qS))
        B=hnf(M.hstack(qS,3*ZI))
        assert sorted(v//w for v,w in zip(monomial_pivots(qS),monomial_pivots(B)))==[1]*3+[2**k]
        fix=s.kronecker_product(M([[2,0],[3,-1]]),ZI)
        new=D(ZI,B)
        assert monomial_membership(new,fix*new)
        assert not monomial_membership(D(ZI,qS),fix*D(ZI,qS))
        assert fix+TT*fix*TT==I(8)
        # Exact selected image and its minimum number of generators
        # over the complete local dyadic order, using the maximal
        # ideal (2,w^Mx,w^Ly). The global integer HNF gives it.
        q=2*e*n
        A=apery(q,Mx,Ly)
        u=powmat(e*n,m,A)
        assert smith_factors(u)==[1]*(e*n)+[m]*(e*n)
        ideal=hnf(M.hstack(2*I(q),u))
        assert smith_factors(ideal)==[1]*(e*n)+[2]*(e*n)
        maxprod=hnf(M.hstack(2*ideal,powmat(Mx,m,A)*ideal,powmat(Ly,m,A)*ideal))
        nmin=1 if k==1 else 2
        assert Counter(v//w for v,w in zip(monomial_pivots(maxprod),monomial_pivots(ideal)))[2]==nmin
        # The three allowed generators K (whose z entry is 0 or X)
        # have exactly the maximal aggregate quotient image.
        eye=I(q); null=Z(q)
        A0=M.vstack(M.hstack(2*eye,-eye),M.hstack(null,null))
        A1=M.vstack(M.hstack(null,eye),M.hstack(null,2*eye))
        Au=M.vstack(M.hstack(-u,u),M.hstack(null,u))
        assert hnf(M.hstack(A0,A1,Au))==D(eye,ideal)
        cases+=1
print(cases,'exact mixed-prime low-lift, global least addition, Apéry image, local generator and strict-refinement cases')
