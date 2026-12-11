#!/usr/bin/env python3
"""CP-081 pole-height criterion and propagation test on CP-H04 subunit lifts."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys
from cert_scan import eff,pole,pole_class

def main(path):
    n=positive=low=negative=0
    for line in Path(path).read_text().splitlines()[3:-2]:
        a=line.split();L,R,H=map(int,a[:3]);f=F(a[3]);P,Q=f.numerator,f.denominator
        u=f*H;assert u.denominator==1
        X,Y,Z,g=pole(L,R,u.numerator);sL=gcd(L,P);sR=gcd(R,Q-P)
        assert g==H//Q*sL*sR
        assert Z*sL*sR==max(L*(Q-P),R*P)
        if Q>eff(L)*eff(R):continue
        n+=1;assert Z<H
        c=pole_class(X,Y)
        if c.startswith('high-dyadic exterior') or c.startswith('high-dyadic positive'):
            positive+=1
            if positive<=3:print('descent but positive pole',L,R,H,f,'dL*dR',eff(L)*eff(R),'pole',X,Y,Z,c)
        elif c.startswith('high-dyadic negative'):negative+=1
        else:assert c=='low-dyadic';low+=1
    assert (n,positive,low,negative)==(177,114,61,2)
    print('Q<=dL*dR descent stratum',n,'positive poles',positive,'low-dyadic poles',low,'negative poles',negative)
if __name__=='__main__':main(sys.argv[1])
