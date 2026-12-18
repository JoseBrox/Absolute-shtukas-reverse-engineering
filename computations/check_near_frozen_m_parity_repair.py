#!/usr/bin/env python3
"""Exact frozen-numeric-M near-retiming exclusion for both defects."""
from fractions import Fraction as Q
from pathlib import Path
import runpy
b=runpy.run_path(Path(__file__).with_name("check_frozen_m_payload_budget.py"))
I,Add,Sub,Mul,Sc,Sqrt=b["I"],b["Add"],b["Sub"],b["Mul"],b["Sc"],b["Sqrt"]
mu=b["mu"];s=Q(19,1000);t=mu-s
assert b["sstar"][1]<s
T=Add(Sqrt(Sc(s,b["U"])),Sqrt(Sc(t,b["V"])))
qstar=Sc(1/(3-8*mu),Sub(T,Sc(2*mu,b["P"])))
H=Sc(Q(2,3),Sub(b["C"](qstar),b["C"](b["Q0"])))
assert H[1]<Q(335,10**7)
trace=Q(1,2)-Q(64,3)*mu
boundary=6*trace/4
native_source=4*trace
ordinary_source=300*Q(335,10**7)
need=2*(s+mu)-Q(1,16)
assert boundary==Q(12,10000) and native_source==Q(32,10000)
assert 3*boundary+native_source+ordinary_source==Q(1685,100000)<need==Q(223,10000)
print("near-original fixed numeric M: .01685 capacity < .0223 required")

def maxvar(s):
    t=mu-s
    q1=Sc(1/(3-8*mu),Sub(Add(Sqrt(Sc(s,b["U"])),Sqrt(Sc(t,b["V"]))),Sc(2*mu,b["P"])))
    return Sc(Q(2,3),Sub(b["C"](q1),b["C"](b["Q0"])))
for name,s,w in [("path",Q(18885,1000000),2),("star",Q(1844,100000),1)]:
    assert b["sstar"][1]<s
    H=maxvar(s)[1]
    demand=2*(s+mu)-Q(1,16)
    defect=3*boundary+w*2*trace+w*150*H
    assert defect<demand
    print(name,"threshold ordinary mass",s,"certified excess demand", float(demand-defect))
H=maxvar(Q(191,10000))[1]
demand=2*(Q(191,10000)+mu)-Q(1,16)
for w,amp in [(2,Q(58,1000)),(1,Q(39,1000))]:
    assert 3*boundary+w*2*trace+Q(3*w,2)*H/(amp*amp)<demand
print("at s=.0191 magnitude floor .058 (path), .039 (star) already suffices")

# Central path edge carries the only two-descendant routing price; assign
# each borrowed recipient plane its maximal incident price at most once.
s=Q(18685,1000000)
H=maxvar(s)[1]
demand=2*(s+mu)-Q(1,16)
assert 3*boundary+3*trace+200*H<demand
assert 3*boundary+3*trace+2*maxvar(Q(191,10000))[1]/Q(46,1000)**2<2*(Q(191,10000)+mu)-Q(1,16)
print("central-edge-only sharp routing: path threshold s=",s,"excess",float(demand-(3*boundary+3*trace+200*H)))

