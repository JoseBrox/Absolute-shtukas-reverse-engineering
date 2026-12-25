#!/usr/bin/env python3
"""Exact coefficient and determinant controls for AP28H's observer bound."""
from fractions import Fraction as F
from itertools import product
from random import Random
from sympy import Matrix, Rational as R, eye, zeros, diag

def native_coefficients():
    # Earlier inner A,B,D are zero in the literal original columns.
    A,B,C,D,E,G = (0,0,0,0,-1,4)
    assert (A+B+C+E,2*A+C+D,C+3*E+G)==(-1,0,1)
    A,B,C,D,E,G = (0,0,0,0,0,1)
    assert (A+B+C+E,2*A+C+D,C+3*E+G)==(0,0,1)
    for x,t in product(range(-19,20),repeat=2):
        got= x*x+(3*x+t)**2-R(1,14)*t*t-R(4,13)*x*x
        assert got==R(13,14)*(t+R(42,13)*x)**2
    assert (14*Matrix([[10,3],[3,1]])-eye(2)).det()==43
    G=Matrix([[4,3,4],[3,6,1],[4,1,11]])
    H=14*eye(3)-G
    assert [H[:j,:j].det() for j in (1,2,3)]==[10,71,51]
    assert 14*R(4,13)==R(56,13)
    # Strictly positive initial trim credit uses exact normalized bounds.
    assert F(4,5)*(F(1,200)+F(1,6400))==F(33,8000)<F(1,100)
    return 39**2, 6

def determinant_checks():
    r=Random(28008); c=R(56,13)
    checks= strict= ampl=0
    for _ in range(160):
        # Algebra-only transverse fixtures; no W rank is inferred here.
        s=r.randint(2,4); k=r.randint(1,3)
        slab=Matrix(s,k,[r.randint(-2,2) for i in range(s*k)])
        W=slab.col_join(eye(k))
        Z=eye(s).col_join(zeros(k,s))
        g=W.T*W
        split=r.randint(1,s-1); d=s-split
        # Rotate one visible/unseen pair by a rational orthogonal transform.
        o=eye(s)
        o[d-1,d-1]=R(3,5);o[d,d]=R(3,5)
        o[d,d-1]=R(4,5);o[d-1,d]=-R(4,5)
        assert o.T*o==eye(s)
        scale=r.choice((R(1),R(3,5),R(5,13)))
        Er=scale*o[:,d:].T
        gam=Er.T*Er
        K=eye(s)-slab*g.inv()*slab.T
        GG=(eye(s)+c*gam).row_join(slab).col_join(slab.T.row_join(g))
        detk=K.det(); detnew=(K+c*gam).det()
        assert detk>0 and GG.det()==detnew*g.det()
        assert detnew>=detk*(eye(s)+c*gam).det()>detk
        assert detnew>=((o.T*K*o)[:d,:d]).det()*(c*scale**2)**split
        M=Z.row_join(W)
        EZ=Er.row_join(zeros(split,k))
        assert (M.T*M+c*EZ.T*EZ).det()/(M.T*M).det()==detnew/detk
        if checks<12:
            for m in (2,3):
                assert diag(*([K+c*gam]*m)).det()/diag(*([K]*m)).det()==(detnew/detk)**m
                ampl+=1
        strict+=int(bool(detnew>detk))
        checks+=1
    return checks,strict,ampl

if __name__=="__main__":
    print("Exact literal early rows/square completions, scalar controls:",*native_coefficients())
    print("Exact algebra-only determinant, strict and tensor-repeat cases:",*determinant_checks())
    print("Native nonzero observer is from the actual AP28B paid-J witness, not these fixtures.")
