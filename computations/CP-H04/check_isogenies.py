#!/usr/bin/env python3
"""Exact rational degree-2/3 maps for the 16 size overlaps; SymPy required."""
from fractions import Fraction as F
from math import gcd,isqrt,comb
from pathlib import Path
import ast,re,sys
import sympy as sp
from cert_scan import eff,intervals,S

def signed(L,R):
    H=L+R
    if L%2==0:a,b=R,L
    elif R%2==0:a,b=L,R
    else:a,b=-L,H
    if a%4!=3:a,b=-a,-b
    return a,b,a+b

def modulus(T):
    L,R,H=T;return eff(L)*eff(R)*eff(H)

def check_lift(T,u):
    L,R,H=T;dl,dr,dh=map(eff,T)
    assert 0<u<H and u% (dl*dh)==0 and (H-u)%(dr*dh)==0
    D=H//dh;j=u//dh;j0=dl*((D*pow(dl,-1,dr))%dr) if dr>1 else 0
    f,scale=intervals(L,R);v=scale*(f-F(j,D)).abs()
    assert v.hi<S and all(v.hi<(scale*(f-F(jj,D)).abs()).lo for jj in range(j0 or dl*dr,D,dl*dr) if jj!=j)
    return v

def check2(src,tgt,u0,u1):
    # Try all orientations and both directions, with the source gaps s²-r²,r².
    for X,Y,U,V in [(src,tgt,u0,u1),(tgt,src,u1,u0)]:
        H=X[2];s=isqrt(H)
        if s*s!=H:continue
        for L,R,u in [(X[0],X[1],U),(X[1],X[0],H-U)]:
            r=isqrt(R)
            if r*r!=R or r<=0 or gcd(r,s)!=1 or (r-s)%2==0:continue
            l2=(s-r)**2;r2=4*r*s;h2=(s+r)**2
            if tuple(sorted((l2,r2,h2)))!=Y:continue
            v=2*u-L
            if l2>r2:v=h2-v
            if v!=V:continue
            assert modulus(X)==modulus(Y)
            return X,Y,r,s,u,v
    return None

THREE=[((448,609725,610173),(351232,453125,804357),3364,-169128),((6125,334611,340736),(132651,588245,720896),12100,-400136),((53,492075,492128),(148877,421875,570752),676,75816)]

def check3(src,tgt,t,h0,u,v):
    a,b,_=signed(src[0],src[1]);a1,b1,_=signed(tgt[0],tgt[1]);A=b-a;B=-a*b;f=lambda x:x**3+A*x**2+B*x
    assert 3*t**4+4*A*t**3+6*B*t*t-B*B==0 and f(t)!=0
    k=2*(3*t*t+2*A*t+B);l=k*t+4*f(t)
    x=sp.symbols('x');X=x+k/(x-t)+4*f(t)/(x-t)**2
    G=lambda X:X**3+A*X**2+(B-5*k)*X-4*A*k-7*l
    assert sp.cancel(G(X)-f(x)*sp.diff(X,x)**2)==0
    assert sp.expand(G(x+h0)-x*(x-a1)*(x+b1))==0
    # Compare source/target actual raw primitive lifts in signed Weierstrass frames.
    e3,e2,e1=sorted((0,a,-b));u=u if e2-e3==src[0] else src[2]-u
    e31,e21,e11=sorted((0,a1,-b1));v=v if e21-e31==tgt[0] else tgt[2]-v
    m=-u-e3;m1=-v-e31
    assert m1==3*m+2*t+h0 and modulus(src)==modulus(tgt)
    return m,m1

# Symbolic degree-two map, derivative and exact-differential relation.
x,A,B=sp.symbols('x A B');X=x+A+B/x;f=x*(x*x+A*x+B)
assert sp.cancel(X*(X*X-2*A*X+A*A-4*B)-f*sp.diff(X,x)**2)==0
assert sp.cancel((sp.diff(f,x)*x-2*f)/x**2-(x-B/x))==0

def main(path):
    lines=Path(path).read_text().splitlines();over=ast.literal_eval(lines[0].split('asserted) ',1)[1]);rows={}
    for line in lines[3:-2]:
        a=line.split();L,R,H=map(int,a[:3]);u=F(a[3])*H;assert u.denominator==1;rows[L,R,H]=u.numerator
    n2=n3=0
    for src,tgt in over:
        u,v=rows[src],rows[tgt];vv=check_lift(src,u);ww=check_lift(tgt,v)
        assert vv.lo<=ww.hi and ww.lo<=vv.hi
        r=check2(src,tgt,u,v)
        if r:
            print('degree 2',r);n2+=1;continue
        case=[c for c in THREE if {c[0],c[1]}=={src,tgt}];assert len(case)==1
        X,Y,t,h0=case[0];m,m1=check3(X,Y,t,h0,rows[X],rows[Y]);print('degree 3',X,Y,t,h0,m,m1);n3+=1
    assert (n2,n3)==(13,3);print('all 16 overlapping pairs explained by exact maps: 13 degree 2, 3 degree 3')
    # Local endpoint coefficient valuations for literal reduced ordinary coordinates.
    def val(n,p):
        assert n;v=0
        while n%p==0:v+=1;n//=p
        return v
    for p in (3,5,7,11,13,17,19):
        for e in range(1,5):
            for j in range(1,p+1):
                assert val(comb(p,j),p)+1-j==(2-j if j<p else 1-p)
                w=val(comb(p,j),p)+(e-1)*j-e
                assert w>=0 if e>=2 else w==(0 if j<p else -1)
    print('endpoint coefficient valuation formulas checked at 7 odd primes and 4 depths')
if __name__=='__main__':main(sys.argv[1])
