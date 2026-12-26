#!/usr/bin/env python3
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
import json,sys

s=json.load(sys.stdin)
pins=dict(y="76666e38d0cd480c4d0aa75b61bd82afc607b4147b7b30d1a968d091206d6f71",
f="c768e25f0c9f5680862476e26526669b64a2198d5f2ce1bb6de74cb5908f50d5",
p="570b83b6f894e1bb4f9afce012ad82409385a59ea59446af4b3bf4f526aced58")
assert set(s)==set(pins)
assert all(sha256(s[k].encode()).hexdigest()==v for k,v in pins.items())
assert all(t in s["y"] for t in ("123/592","7\\ell_3-\\ell_4","49/400"))
def tr(M):return list(map(list,zip(*M)))
def mul(M,N):return [[sum(x*y for x,y in zip(r,c)) for c in tr(N)] for r in M]
def add(M,N):return [[x+y for x,y in zip(r,s)] for r,s in zip(M,N)]
def scale(a,M):return [[a*x for x in r] for r in M]
def det(M):return M[0][0]*M[1][1]-M[0][1]*M[1][0]
def inv(M):
 a,b=M[0];c,d=M[1]
 return scale(1/Q(det(M)),[[d,-b],[-c,a]])
def psd(M):return M[0][0]>=0 and M[1][1]>=0 and M[1][0]==M[0][1] and det(M)>=0
I=[[1,0],[0,1]]
R=[[2,0],[0,1]]
Rinv=inv(R)
P=[[1,0],[1,0],[0,1]]
epsilon=Q(1,10)
cases=0
for a,b,c in product(range(-2,3),repeat=3):
 E=[[a,1,b],[1,b,c],[1,-1,0]]
 EP=mul(E,P)
 assert EP[2]==[0,0]
 T=EP[:2]
 C=add(I,mul(mul(T,Rinv),tr(T)))
 V=[[1,a],[0,1]]
 hi=mul(tr(V),V)
 lo=mul(mul(tr(V),inv(C)),V)
 D=inv(add(R,mul(tr(T),T)))
 tail=mul(mul(T,D),tr(T))
 assert add(I,scale(-1,tail))==inv(C)
 assert psd(add(hi,scale(-1,lo)))
 for yy in [[[1],[0]],[[1],[1]],[[0],[1]]]:
  oy=mul(V,yy)
  assert (mul(mul(tr(oy),inv(C)),oy)[0][0]<mul(tr(oy),oy)[0][0])==any(r[0] for r in mul(tr(T),oy))
 A=[[1,Q(1,2)],[Q(1,2),1]]
 while not psd(add(scale(epsilon,add(lo,A)),scale(-1,A))):A=scale(Q(1,2),A)
 qr=add(hi,A);qp=add(lo,A)
 ratio=Q(det(hi)*det(qp),det(lo)*det(qr))
 assert 1<=ratio<=1/(1-epsilon)**2
 cases+=1

v1=(1,0);v3=(1,1);v4=(1,7)
assert tuple(Q(6,7)*a+Q(1,7)*b for a,b in zip(v1,v4))==v3
assert Q(6,7)**2+Q(1,7)**2==Q(37,49)<1
assert 500*Q(33,100)>63 and Q(3)+Q(2,5)>Q(1228,1000)
assert 9*Q(123,592)**(4000-2)<1

print("three exact proof pins; original q7 and forbidden-weight guards")
print(f"{cases} exact conditioned quotients and relative determinant controls")
print("same-output high-only error <= -0.5*log(1-epsilon_N)")
print("nonzero conditioned channel is not a held least-norm gap")
