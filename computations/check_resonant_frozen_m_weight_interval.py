#!/usr/bin/env python3
"""Exact frozen-numeric-M weight interval and small-resonance asymptotic."""
from fractions import Fraction as Q
from pathlib import Path
import runpy
b=runpy.run_path(Path(__file__).with_name("check_resonant_frozen_m_retiming.py"))
I,Add,Sub,Mul,Sc,Sq,Sqrt=[b[k] for k in ("I","Add","Sub","Mul","Sc","Sq","Sqrt")]
def Inv(v):
    assert v[0]>0
    return I(1/v[1],1/v[0])
p,q,G,Delta,mu,s,t=[b[k] for k in ("P","qO","GO","Delta","mu","ss","tt")]
U=Add(Delta,Sc(5,G));V=Sub(Delta,G);X=Add(U,V)
C=Sub(Sc(2,p),Sc(8,q));T=Add(Sc(mu,C),Sc(3,q))
a0=Sqrt(Sc(1/s,U));b0=Sqrt(Sc(1/t,V))
assert a0[1]<b0[0]
l=Mul(Sc(2,T),Inv(X))
x=Sub(Mul(l,Sqrt(U)),Sqrt(I(s)))
y=Sub(Mul(l,Sqrt(V)),Sqrt(I(t)))
assert 0<x[0]<x[1] and 0<y[0]<y[1]
slo=Sq(x);thi=Sq(y)
assert Q(1467,100000)<slo[0]<slo[1]<Q(147,10000)
assert slo[1]<s
# Both conditional RMS scores stay between 1 and 2 at every weight in the interval.
assert U[0]/s>1 and U[1]/slo[0]<4
assert V[0]/thi[1]>1 and V[1]/t<4
assert Sc(Q(1,3),Add(X,I(2*mu)))[1]<T[0]

ordinary,rich=b["Ao"],b["Bo"]
d=Sq(Sub(Sc(2,ordinary),rich))
rate=Mul(Mul(b0,Sub(b0,a0)),Inv(Sc(9*t,d)))
assert 3_120_000<rate[0]<rate[1]<3_125_000
print("fixed-M feasible ordinary mass interval begins in",tuple(float(v) for v in slo))
print("one-sided maximal rich resonance derivative in",tuple(float(v) for v in rate))

