#!/usr/bin/env python3
"""FP exact native score controls and independently checked coefficient algebra."""
from fractions import Fraction as F
import hashlib
from itertools import combinations
import subprocess
import sys

repo=sys.argv[1]
obj='a15c06d1d6b1f96e61b7942ed9d9d34381403875'
path='research/foundations-rebuild/ordinary-clocks-on-a-nonfactorized-prime-aperture.md'
data=subprocess.check_output(['git','-C',repo,'show',obj+':'+path])
assert hashlib.sha256(data).hexdigest()==(
    '23500ac643ad78f3c61a31a877abf1d0883812a22057a87634ac421b3f22a8b1')
assert all(s.encode() in data for s in ('h=(-','<129w','actual unpadded image',
   'sigma\\sqrt{2\\pi}(8/7)','alpha_L=','right strict cutoff'))
k=F(1,16); ua_lo=F(9,100); ua_hi=F(2,15); ut_hi=F(23,60); du_min=F(17,30)
vmin=ua_lo-k*ut_hi; vmax=(ua_hi+k*ut_hi)/du_min
assert vmin==F(317,4800) and vmax==F(151,544)
assert 2*vmin>k and vmax+k<1
t_gap=1-F(1,256)-F(1,128)
assert t_gap==F(253,256)
assert 2*t_gap>(ua_hi/du_min)/8
assert F(3,2)*129*3*F(2,5)==F(1161,5)<233
print('FP native balance slopes: regular u motion (317/4800,151/544); special terminal comparison 253/256.')
# Literal right words, grouped by signed counts on ordered six real tags.
# Negative u-coefficient is possible only for these five signed exceptions.
def vec(r,N):
    x=[0]*6;x[2]=N
    if r is not None:x[2]-=1;x[r]+=1
    a=x[0]-x[1]; b=x[2]-x[3]; t=x[4]-x[5]
    return -a,N-2-b,-1-t
for N in (20,21,24,80,4000):
    assert [vec(r,N) for r in (None,0,1,3,4,5)]==[
        (0,-2,-1),(-1,-1,-1),(1,-1,-1),(0,0,-1),(0,-1,-2),(0,-1,0)]
for n in range(9,301):
    for t in (1,2,min(3,(n-1)//2),(n-1)//2):
        l,k0=t-1,n-t+1
        V={('C+',t),('C-',n-t)}|{(j,i)for j in 'LR'
           for i in [*range(t),*range(k0,n+1)]}
        X={('C+',t),('C-',n-t),('L',0),('R',0),('L',n),('R',n),('R',l),('L',k0)}
        assert X<=V and (X==V)==(t==1)
        assert all(min(abs(i-h) for j2,h in X if j2==j)<=t-1 for j,i in V)
print('FP true live-vertex subset checked: all four ordinary cohort endpoints and special extrema; t=1 exact.')
print('FP original right thresholds equal wordwise; only native left collar, width <233*d_s per-site.')

def tr(A):return [list(z) for z in zip(*A)]
def mul(A,B):return [[sum(x*y for x,y in zip(a,b)) for b in tr(B)] for a in A]
def eye(n):return [[F(i==j) for j in range(n)]for i in range(n)]
def add(A,B,c=1):return [[x+c*y for x,y in zip(a,b)]for a,b in zip(A,B)]
def inv_det(A):
    n=len(A); D=[list(map(F,row))+eye(n)[i]for i,row in enumerate(A)]; d=F(1)
    for j in range(n):
        pos=next((i for i in range(j,n)if D[i][j]),None)
        if pos is None:return [],F(0)
        if pos!=j:D[pos],D[j]=D[j],D[pos];d=-d
        v=D[j][j]; d*=v;D[j]=[x/v for x in D[j]]
        for k in range(n):
            if k!=j:
                w=D[k][j];D[k]=[x-w*y for x,y in zip(D[k],D[j])]
    return [r[n:] for r in D],d
M=[list(z) for z in zip((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))]
Q,d=inv_det(mul(M,tr(M))); assert d>0
K=add(eye(6),mul(mul(tr(M),Q),M),-1)
count=0
for k in range(1,4):
    for A in combinations(range(6),k):
        keep=[i for i in range(6)if i not in A]
        M1=[[r[i]for i in keep]for r in M]
        Q1,b=inv_det(mul(M1,tr(M1)))
        if not b:continue
        C=[[K[i][j]for j in A]for i in A]
        Ci,c=inv_det(C)
        J=[x for i,x in enumerate(mul(tr(M),Q))if i in A]
        assert c>0 and d*c==b
        assert Q1==add(Q,mul(mul(tr(J),Ci),J))
        count+=1
print('FP exact least-Gram/angle determinant on',count,'literal DJ coefficient subcontrols, without assigning W cut ranks or norms.')
