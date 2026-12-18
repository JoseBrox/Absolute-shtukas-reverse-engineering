#!/usr/bin/env python3
"""The fixed numeric 207 near-retiming path/star source prices with varying gaps."""
from pathlib import Path
import runpy
b=runpy.run_path(Path(__file__).with_name("check_frozen_m_modulated_payload_optimum.py"))
Q,S,I,Add,Sub,Abs,Sc,data,zmax,mu=[b[k] for k in ("Q","S","I","Add","Sub","Abs","Sc","data","zmax","mu")]
def cert(s0,zlo,zhi,hupper):
    s=Q(s0); theta=Q(zlo),Q(zhi)
    assert 0<theta[0]<theta[1]<zmax[0]
    assert data(s,I(theta[0]))[0][0]>0
    assert data(s,I(theta[1]))[0][1]<0
    slope,_,lam,o,k,A,B,q=data(s,theta)
    assert A[1]<B[0] and k[0]>0 and lam[0]>0 and Abs(o)<2*lam[0]
    Hmid=data(s,I(sum(theta)/2))[1]
    eps=Q(2,3)*Abs(slope)*(theta[1]-theta[0])/2
    assert Hmid[1]+eps<Q(hupper)
    return s,Q(hupper)
# The star PSD determinant is equivalent to the completed-square estimate.
a,b,x=S.symbols("a b x")
assert S.expand(a*(a+3*b)-(a+3*x)**2-3*(a*(b-2*x)-3*x*x))==0
for name,s0,zlo,zhi,hupper,amin,active in [
    ("path",".01888",".00012681",".00012686",".00005350",".1",".0024"),
    ("star",".018861",".00011768",".00011774",".00005596",".1",".0016"),
    ("path at exact-M nearby retiming",".0191",".00023415",".00023420",".000023929",".066",".0024"),
    ("star at exact-M nearby retiming",".0191",".00023415",".00023420",".000023929",".0645",".0016"),
]:
    s,h=cert(s0,zlo,zhi,hupper)
    rhs=2*(s+mu)-Q(1,16)
    lhs=3*Q(".0012")+Q(active)+3*h/Q(amin)**2
    assert lhs<rhs,(name,lhs,rhs)
    print(name,"s >=",s,"amplitude >=",amin,"certified excess minimum",float(rhs-lhs))
