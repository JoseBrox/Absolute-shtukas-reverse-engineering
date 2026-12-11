#!/usr/bin/env python3
"""Finite approximate Frey scan; only congruences exact. Certified followup separate."""
import argparse, heapq, math
import numpy as np
import scipy
from scipy.special import ellipk, ellipe

def rad_sieve(H):
    rad=[1]*(H+1)
    for p in range(2,H+1):
        if rad[p]==1:
            for i in range(p,H+1,p): rad[i]*=p
    return rad

def signed_frey(x,y):
    c=x+y
    if x%2==0: a,b=y,x
    elif y%2==0: a,b=x,y
    else: a,b=-x,c
    if a%4!=3:a,b=-a,-b
    return a,b,a+b

def residue(a,b,c,rad):
    k=(abs(b)&-abs(b)).bit_length()-1
    assert k>=4
    na,nb,nc=(rad[abs(z)] for z in (a,b,c))
    M=na*nb//2*(4 if k==4 else 8)
    assert nc%2 and math.gcd(M,nc)==1
    r=M*((-a*pow(M,-1,nc))%nc) if nc>1 else 0
    N=M*nc
    assert r%M==0 and (r+a)%nc==0
    return r,N,k

def scan(H,nkeep=12):
    rad=rad_sieve(H); count=0; top=[]
    for C in range(2,H+1):
        rows=[]
        for x in range(1,(C//2)+1):
            y=C-x
            if math.gcd(x,y)!=1:continue
            even=x if x%2==0 else y if y%2==0 else C
            if even%16:continue
            a,b,c=signed_frey(x,y)
            r,M,k=residue(a,b,c,rad)
            es=sorted((0,a,-b)); t=(es[1]-es[0])/C
            rows.append((x,y,a,b,c,r,M,k,es[2],t))
        if not rows:continue
        t=np.array([row[-1] for row in rows]);K=ellipk(t);Kp=ellipk(1-t);E=ellipe(t)
        A=4*K*Kp/C
        alpha=np.array([row[-2] for row in rows])-C*E/K+math.pi/A
        for row,AA,al in zip(rows,A,alpha):
            x,y,a,b,c,r,M,k,e1,t=row
            j=round((-al-r)/M);m=r+M*j; s=AA/math.pi*abs(al+m)
            item=(-s,(x,y,a,b,c,k,r,M,m,float(al),float(AA),float(s)))
            if len(top)<nkeep:heapq.heappush(top,item)
            elif item>top[0]:heapq.heapreplace(top,item)
        count+=len(rows)
    print('scipy',scipy.__version__,'H',H,'primitive unordered triples screened',count)
    print('x,y,a,b,c,k,r,M,m,alpha_raw,A_raw,exp(specific min)')
    for _,row in sorted(top,reverse=True): print(row)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--H',type=int,default=4096);ap.add_argument('--nkeep',type=int,default=12);args=ap.parse_args();scan(args.H,args.nkeep)
