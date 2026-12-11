#!/usr/bin/env python3
"""Exact CP-H03 Frey shadow-grid checks; Python stdlib only."""
from math import gcd
import argparse
from fractions import Fraction

def rad_sieve(H):
    rad=[1]*(H+1)
    for p in range(2,H+1):
        if rad[p]==1:
            for i in range(p,H+1,p):rad[i]*=p
    return rad

def effective(n,rad):
    if n%2:return rad[n]
    k=(n&-n).bit_length()-1
    assert k>=4
    return rad[n]*(2 if k==4 else 4) # 4 or 8 times odd radical

def signed_frey(x,y):
    h=x+y
    if x%2==0:a,b=y,x
    elif y%2==0:a,b=x,y
    else:a,b=-x,h
    if a%4!=3:a,b=-a,-b
    return a,b,a+b

def crt_primitive(x,y,rad):
    a,b,c=signed_frey(x,y)
    mod0=effective(abs(b),rad)*rad[abs(a)]
    mod1=rad[abs(c)]
    m0=mod0*((-a*pow(mod0,-1,mod1))%mod1) if mod1>1 else 0
    return a,b,c,m0,mod0*mod1

def check(H):
    rad=rad_sieve(H)
    total=necessary=interior=interior_count=0
    by_denom={}
    for h in range(2,H+1):
        for x in range(1,h//2+1):
            y=h-x
            if gcd(x,h)!=1:continue
            even=h if h%2==0 else x if x%2==0 else y
            if even%16:continue
            total+=1
            a,b,c,m0,M=crt_primitive(x,y,rad)
            roots=sorted((0,a,-b)); e3,e2,e1=roots
            L=e2-e3;R=e1-e2
            assert L+R==h and {L,R}=={x,y}
            dh,dl,dr=(effective(n,rad) for n in (h,L,R))
            D=h//dh
            assert h==dh*D and gcd(dl*dr,h)==1
            assert M==dh*dl*dr
            u0=(-m0-e3)%M
            assert u0%(dh*dl)==0 and (h-u0)%(dh*dr)==0
            # Independently solve the positive shadow equation in j.
            j0=dl*((D*pow(dl,-1,dr))%dr) if dr>1 else 0
            assert u0==dh*j0
            first=j0 or dl*dr
            num=max(0,(D-1-first)//(dl*dr)+1)
            first_u=u0 or M
            num2=max(0,(h-1-first_u)//M+1)
            assert num==num2
            necessary+=int(D>=dl+dr)
            if num:
                assert D>=dl+dr
                interior+=1;interior_count+=num
                for j in range(first,D,dl*dr):
                    fr=Fraction(j,D);P,Q=fr.numerator,fr.denominator
                    assert D%Q==0 and P%dl==0 and (Q-P)%dr==0
                    assert Q>=dl+dr and 2*P!=Q
                    by_denom[Q]=by_denom.get(Q,0)+1
    print('H',H,'semistable Frey unordered primitive triples',total)
    print('D >= dL+dR',necessary,'actual interior progressions',interior,'interior lifts',interior_count)
    print('minimum shadow denominator',min(by_denom) if by_denom else None)
    print('smallest denominator counts',sorted(by_denom.items())[:12])
    for x,y,m in [(1,512,-56),(243,1805,-528),(625,2048,-200)]:
        if x+y>H:continue
        a,b,c,m0,M=crt_primitive(x,y,rad);e3,e2,e1=sorted((0,a,-b));h=x+y
        L,R=e2-e3,e1-e2;dh,dl,dr=(effective(n,rad) for n in (h,L,R))
        u=-m-e3
        assert (m-m0)%M==0 and 0<u<h
        print('certified H02 example',x,y,'L,R',L,R,'dH,dL,dR',dh,dl,dr,'D',h//dh,'u',u,'shadow',Fraction(u,h))

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--H',type=int,default=4096);check(ap.parse_args().H)
