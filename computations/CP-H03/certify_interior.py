#!/usr/bin/env python3
"""Certify all possible e^s<1 through H=4096, with exact intervals.
The grid criterion is exact; AGM uses DLMF 19.8.5-6 with an explicit tail.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'CP-H01'))
from certify import I, PI
from check_grid import rad_sieve,effective

def agm_and_S(t):
    assert 0<t<1
    a=I(1);b=I(1-t).sqrt();S=I(t/2)
    # c_n=(a_(n-1)-b_(n-1))/2 for n>=1, c_0^2=t.
    for n in range(1,13):
        c=(a-b)/2
        S+=2**(n-1)*c.abs()**2
        a,b=(a+b)/2,(a*b).sqrt()
    M=I(b.a,a.b)
    C=(a-b).abs().b/2
    assert C<=b.a and C>=0
    # c_(n+1)<=c_n^2/(4 b_(n-1)); hence c decreases by >=4.
    # omitted term n=13 and all subsequent terms have ratio <=1/8.
    tail=F(8,7)*2**12*C*C
    return M,S+I(0,tail)

def certify(H=4096):
    rad=rad_sieve(H); count=0; negative=[]; bound=[]; other=0
    for h in range(2,H+1):
        for L in range(1,h//2+1):
            R=h-L
            if gcd(L,h)!=1:continue
            even=h if h%2==0 else L if L%2==0 else R
            if even%16:continue
            dh,dl,dr=(effective(n,rad) for n in (h,L,R));D=h//dh
            if D<dl+dr:continue
            j0=dl*((D*pow(dl,-1,dr))%dr) if dr>1 else 0
            js=range(j0 or dl*dr,D,dl*dr)
            if not js:continue
            count+=1
            t=F(L,h);M,S=agm_and_S(t);Mp,Sp=agm_and_S(1-t)
            # Independent Legendre relation S(t)+S(1-t)+2MM'/pi=1.
            ck=S+Sp+2*M*Mp/PI
            assert ck.a<=1<=ck.b
            f=S+M*Mp/PI;scale=PI/(M*Mp)
            assert (scale*f).a>1 and (scale*(1-f)).a>1
            vals=[]
            for j in js:
                val=scale*(f-F(j,D)).abs()
                assert val.a>0 and (val.a>1 or val.b<1)
                vals.append((val,j))
            # Outside lifts have physical norm >1. For a subunit candidate,
            # compare all interior lifts to certify the true minimum.
            v,j=min(vals,key=lambda z:z[0].a)
            if v.b<1:
                assert all(v.b<w.a for w,k in vals if k!=j)
                negative.append((L,R,h,F(j,D),v));bound.append(v.a)
            else:other+=1
    assert negative and count==len(negative)+other
    negative.sort(key=lambda z:z[-1].a)
    assert all(negative[i][-1].b<negative[i+1][-1].a for i in range(len(negative)-1))
    print('H',H,'all interior candidates checked (triples)',count,'strictly negative sizes',len(negative),'all remaining interior triples have e^s>1',other)
    print('L,R,H,nearest shadow P/Q, exp(s), s')
    for L,R,h,q,v in negative:print(L,R,h,q,v.report(),v.log().report())
    print('All subunit sizes nonzero; minimum over entire scan certified by outside-lift bound.')

if __name__=='__main__':certify()
