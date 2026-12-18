#!/usr/bin/env python3
"""Exact low-amplitude cohort source prices within the fixed numerical 207."""
from pathlib import Path
import runpy
b=runpy.run_path(Path(__file__).with_name("check_modulated_path_star_retiming.py"))
Q,S,I,Add,Sub,Sc,cert,mu=[b[k] for k in ("Q","S","I","Add","Sub","Sc","cert","mu")]
c=runpy.run_path(Path(__file__).with_name("check_resonant_frozen_m_retiming.py"))
Sqrt,Sq,Sc,Add,Sub=[c[k] for k in ("Sqrt","Sq","Sc","Add","Sub")]
p,qq,DD,UU=[c[k] for k in ("P","qO","DO","UO")]
for case,s0,zlo,zhi,hupper,lo,hi,route,active in [
    ("path",".01885",".00011241",".00011246",".00005738",".0971",".1140",8,".0024"),
    ("star",".01882",".00009806",".00009812",".00006123",".09165",".1143",6,".0016"),
]:
    s,h=cert(s0,zlo,zhi,hupper);t=mu-s; amin,ahi=Q(lo),Q(hi)
    # Reconstruct the reference exact-M half-rich resonance to establish
    # nonvacuity of the stated amplitude ranges. Other realizations satisfying
    # the same interval/mass hypotheses need not have this amplitude palette.
    a=Sc(Q(1,3),Add(Sub(Sqrt(Sc(1/s,UU)),Sc(2,p)),Sc(8,qq)))
    bb=Sub(Sc(2/t,Sub(qq,Sc(s,a))),Sc(2,a))
    hh=Sqrt(Sub(Sc(2,Sub(Sc(1/t,Sub(DD,Sc(s,Sq(a)))),Sc(2,Sq(a)))),Sq(bb)))
    low,high=Sub(bb,hh),Add(bb,hh)
    arms=low,a,Sc(2,a),high
    assert amin<low[0]<low[1]<ahi
    assert all(ahi<v[0] for v in arms[1:])
    for v in arms:
        gap=Add(Sub(Sc(2,p),Sc(8,qq)),Sc(3,v))
        assert gap[0]>2*p[1] and gap[1]<6*p[0]
    for i,ai in enumerate(arms):
        for j,aj in enumerate(arms):
            if (i,j)==(1,2):continue
            u=Sc(2,ai);assert u[1]<aj[0] or aj[1]<u[0]
    wk=route*t/4
    src=3*h/(ahi*ahi)+(1-(amin/ahi)**2)*wk
    lhs=3*Q(".0012")+Q(active)+src
    rhs=2*(s+mu)-Q(1,16);assert lhs<rhs
    print(case,"rare cohort","s >=",s,"floors",(lo,hi),"raw phase bins",[(float(x),float(y)) for x,y in arms],"exact positive mass margin",float(rhs-lhs))
