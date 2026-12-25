#!/usr/bin/env python3
"""Exact controls for DB triangular two-block lifts, not an original W word model."""
from itertools import product
from fractions import Fraction as Q
import sympy as sp

def mod(x,m):
    r=Q(x)
    return r.numerator*pow(r.denominator,-1,m)%m
def redmat(A,m): return [[mod(x,m) for x in row] for row in A.tolist()]
def vset(M,h):
    return {tuple((sum(a*x for a,x in zip(row,v))%(3**h)) for row in redmat(M,3**h))
            for v in product(range(3**h),repeat=M.cols)}
def area_error(width):
    # Integral of t on [0,b/2] and b-t on [b/2,b].
    return width**2/4

cases=0; rawextra=0
for H in (2,3,4):
  P=3**H
  for k,s in product((1,2),(-2,-1,1,2)):
    U=sp.Matrix([[2,1],[0,1]])
    V=sp.Matrix([[2,1,s],[0,1,1],[0,0,1]])
    Ua=U+P*sp.Matrix([[k,s],[1,0]])
    Va=V+P*sp.Matrix([[0,s,0],[1,k,0],[0,0,1]])
    D=sp.Matrix([[3,0,0],[0,9,0]])
    A=U.inv()*D*V.inv()
    At=Ua.inv()*D*Va.inv()
    assert redmat(A,P)==redmat(At,P)
    B=(sp.Matrix([[s,1,1],[1,2,0]])*V.inv())
    BB=sp.Matrix([[s+P,1,1],[1,2+P*s,P]])*Va.inv()
    assert redmat(B,P)==redmat(BB,P)
    assert (At*Va[:,2])==sp.zeros(2,1)
    assert BB*Va[:,2]==sp.Matrix([1,P])
    # Positive common denominator clearing scale equal to 1 mod3^H.
    denom=sp.ilcm(*[x.q for M in (At,BB) for x in M])
    m=denom*pow(int(denom),-1,P)
    T=sp.eye(7); T[:2,4:7]=m*At; T[2:4,4:7]=m*BB
    assert all(x.q==1 for x in T) and T.det()==1
    assert redmat(T[:2,4:7],P)==redmat(A,P) and redmat(T[2:4,4:7],P)==redmat(B,P)
    for h in range(1,H+1):
        m0=3**h
        assert redmat(V[:,2],m0)==redmat(Va[:,2],m0)
        assert redmat(T[2:4,4:7]*Va[:,2],m0)==[[1],[0]]
        cases+=1
    # Fresh trim at first depth need not be reduction of ordinary kernel.
    assert redmat(T[:2,4:7],3)==[[0,0,0],[0,0,0]]
    assert any(v[0] for v in vset(V[:,2],1)) or int(V[2,2])%3!=0
    assert len(vset(V[:,2],1))==3<27
    rawextra+=1
cells=0
for k in range(1,6):
    for ns in product(range(1,4),repeat=k):
        ws=[Q(a,sum(ns)) for a in ns]
        assert sum(area_error(w) for w in ws)>=Q(1,4*k)
        cells+=1
print(f"{cases} exact native-coordinate congruence controls through H; {rawextra} ordinary-vs-fresh trim controls.")
print(f"{cells} exact separate-slot tensor-boundary area controls; actual word incidence/normalized counts not simulated.")
