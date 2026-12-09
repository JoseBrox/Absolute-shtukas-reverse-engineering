"""Reproduce the two explicit prime certificates in the note."""
from test_stencil import stencil
import json
import subprocess

p=37
k=4
roots=[]
for r in range(1,10):
    roots.append(k)
    a=stencil(p,k,r+1)//p**r
    b=stencil(p,k+(p-1)*p**(r-1),r+1)//p**r
    assert (b-a)%p==16 and a%p!=0
    k+=(-a*pow(b-a,-1,p)%p)*(p-1)*p**(r-1)
text="""const {intrinsic}=require('../check_unsmoothed_moment_A31.js');const fs=require('fs');JSON.parse(fs.readFileSync(0,'utf-8')).forEach((k,i)=>{if(intrinsic(37,k,i+3)!==i+1)throw Error('wrong order')});"""
subprocess.run(['node','-e',text],input=json.dumps(roots),text=True,check=True)
print('p=37',roots)
# Printed sample row from https://people.reed.edu/~jpb/bernoulli/ .
p=32012327
rows=((11016400,15703970,13838375),(12596980,21688583,20692880),
      (15062986,28632266,24230253),(15329230,3834460,10374401),
      (19631338,15465672,6561073),(27353368,24891973,10272561),
      (28255946,10489245,1763271))
res=[]
for m,s,t in rows:
    assert pow(2,m,p)!=1
    d=s*pow(t-s,-1,p)%p
    assert d>1 and ((d+1)*s-d*t)%p==0
    res.append(d*(p-1)-m)
assert min(res)==122287474126870
print('p=32012327',res)
