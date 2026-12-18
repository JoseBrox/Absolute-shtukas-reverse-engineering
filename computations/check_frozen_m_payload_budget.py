#!/usr/bin/env python3
"""Frozen-M payload budget: exact incidence inverse, losses and endpoint cap."""
from pathlib import Path
from fractions import Fraction as Q
import runpy
import sympy as S
from itertools import combinations
b=runpy.run_path(Path(__file__).with_name("check_resonant_frozen_m_retiming.py"))
I,Add,Sub,Mul,Sc,Sq,Sqrt=[b[k] for k in ("I","Add","Sub","Mul","Sc","Sq","Sqrt")]
E=list(combinations(range(4),2)); B=S.Matrix([[int(j in e) for j in range(4)] for e in E])
assert B.rank()==4 and len(B.T.nullspace())==2
P,Q0,G0,mu=[b[k] for k in ("P","qO","GO","mu")]
assert mu==b["ss"]+b["tt"]
def Inv(a):
    assert a[0]>0
    return I(1/a[1],1/a[0])
def C(q):
    return Add(Add(Sc(4*mu,Sq(P)),Sc(12-32*mu,Mul(P,q))),Sc(64*mu-24,Sq(q)))
# Same-edge and adjacent covariance losses determine U,V, and hence X.
d=Mul(P,Sub(Sc(5,P),I(2)))
U=Add(d,Sc(5,G0));V=Sub(d,G0);X=Add(U,V)
sstar=Sc(mu,Mul(U,Inv(X)))
qstar=Sc(1/(3-8*mu),Sub(Sqrt(Sc(mu,X)),Sc(2*mu,P)))
Hmax=Sc(S.Rational(2,3),Sub(C(qstar),C(Q0)))
assert Q(1747,10**7)<Hmax[0]<Hmax[1]<Q(1748,10**7)
assert Q(17067,10**6)<sstar[0]<sstar[1]<Q(17069,10**6)
assert (12-32*mu)*P[0]-2*(24-64*mu)*Q(4,1000)>0
assert 4*mu*Q(3,1000)/(6-16*mu)<Q(4,1000)**2*4
print("exact site Gram and old selector implications")
print("max per-site ordinary variance enclosure",tuple(float(v) for v in Hmax))
print("maximizing ordinary mass enclosure",tuple(float(v) for v in sstar))

