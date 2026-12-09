from functools import cache
from math import comb
from fractions import Fraction
import sympy as sp
import subprocess, json

@cache
def moment(m,p):
    return Fraction(sp.bernoulli(m)) * (1-p**(m-1)) / m

def residue(x,p,r):
    return x.numerator * pow(x.denominator,-1,p**r) %p**r

def stencil(p,k,r):
    m=(-k)%(p-1)
    assert m
    d=(k+m)//(p-1)
    a=[(-1)**j*comb(d+j-1,j) for j in range(r)]
    val=sum(moment(m+i*(p-1),p)*sum(a[j]*comb(j,i)*(-1)**(j-i) for j in range(i,r)) for i in range(r))
    return residue(val,p,r)

if __name__=="__main__":
    v=[]
    for p in (5,7,11,13,17,19,23,29,31,37,41,43,59,67,101):
        for k in range(2,2*p+25,2):
            if k%(p-1)==0: continue
            c=next(c for c in range(2,p) if pow(c,k,p)!=1)
            for r in range(1,5):
                v.append([p,k,r,c,stencil(p,k,r)])
    js="""const {smoothed}=require('../check_unsmoothed_moment_A31.js');const fs=require('fs'); const rows=JSON.parse(fs.readFileSync(0,'utf-8')); for (const [p,k,r,c,s] of rows){let M=BigInt(p)**BigInt(r),u=BigInt(c)**BigInt(k),z=smoothed(p,k,r,c); if ((z*u-(u-1n)*BigInt(s))%M!==0n){console.log([p,k,r,c,s,Number(z)]);process.exit(1)}} console.log(rows.length);"""
    subprocess.run(['node','-e',js], input=json.dumps(v),text=True,check=True)
