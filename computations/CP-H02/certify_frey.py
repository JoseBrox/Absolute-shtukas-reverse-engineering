#!/usr/bin/env python3
"""Exact rational certificate for selected CP-H02 Frey near-splittings.
Uses CP-H01/certify.py in sibling directory (stdlib only).
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'CP-H01'))
from certify import I,F,PI,eisen,gcd

def rad(n):
    n=abs(n);r=1;p=2
    while p*p<=n:
        if n%p==0:
            r*=p
            while n%p==0:n//=p
        p+=1
    return r*n

def v2(n):
    n=abs(n);return (n&-n).bit_length()-1

def check(a,b,bracket):
    c=a+b;k=v2(b);assert gcd(a,b)==1 and a%4==3 and k>=4
    a1,a2,a3,a4,a6=1,(b-a-1)//4,0,-a*b//16,0
    assert 4*a2==b-a-1 and 16*a4==-a*b
    b2=1+4*a2;b4=2*a4;b6=0;b8=-a4*a4
    C4=b2*b2-24*b4;C6=-b2**3+36*b2*b4
    D=-b2*b2*b8-8*b4**3
    assert C4==a*a+a*b+b*b and D==F((a*b*c)**2,256)
    N=rad(a*b*c)//(2 if k==4 else 1);assert gcd(C4,N)==1
    # actual minimal basis, independent CRT from each node in the minimal equation
    R=0;M=1;p=2
    ns=N
    primes=[]
    while p*p<=ns:
        if ns%p==0:primes.append(p);ns//=p
        p+=1
    if ns>1:primes.append(ns)
    assert all(N%p==0 for p in primes)
    for p in primes:
        x=0 if p==2 or a*b%p==0 else (a*pow(4,-1,p))%p
        # node ordinate from 2Y+X=0; in char2 only node (0,0)
        y=0 if p==2 else (-x*pow(2,-1,p))%p
        assert (y*y+x*y-x**3-a2*x*x-a4*x)%p==0
        assert (y-3*x*x-2*a2*x-a4)%p==0 and (2*y+x)%p==0
        R+=M*(((-x-R)*pow(M,-1,p))%p);M*=p
    assert M==N
    # use raw invariants and raw m=4m_min, to check scan independently
    c4=16*C4;c6=64*C6;b2raw=4*(b-a);disc=4096*D
    j=F(c4**3,disc)
    lo,hi=map(F,bracket)
    def f(q):return (j-1728)*eisen(q,4)**3-j*eisen(q,6)**2
    assert f(lo).sign()*f(hi).sign()==-1
    q=I(lo,hi);e2,e4,e6=(eisen(q,l) for l in (2,4,6));assert e4.sign()==1 and e6.sign()!=0
    ytau=-q.log()/(2*PI);om2=4*PI**2*(e4/c4).sqrt();A=om2*ytau
    alpha=-(1 if c6>0 else -1)*e6.sign()*PI**2/(3*om2)*(e2-3/(PI*ytau))-F(b2raw,12)
    r,Mraw=4*R,4*N
    mm=[r+Mraw*l for l in range(-10,11) if (alpha+r+Mraw*l).abs().b < F(Mraw,2)]
    assert len(mm)==1
    m=mm[0];defect=(alpha+m).abs();assert defect.a>0
    S=A/PI*defect;h=-(4*A).log()/2
    print('a,b,c,k',a,b,c,k,'minimal model', (a1,a2,a3,a4,a6),'Delta',D,'N',N,'r_min',R,'m_min',m//4,'r_raw',r,'m_raw',m)
    for label,v in [('alpha_raw',alpha),('A_raw',A),('defect_raw',defect),('exp(s)',S),('s',S.log()),('h_F',h)]:print(label,v.report())

if __name__=='__main__':
    check(-1,-512,('0.0000000148721087876920367824','0.0000000148721087876920367825'))
    check(243,-2048,('0.0000623040106667212268277119','0.0000623040106667212268277120'))
    check(-625,-2048,('0.0002768883811457741945993212','0.0002768883811457741945993213'))
