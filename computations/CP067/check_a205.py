"""Independent Python replay of the literal A205 compact-support table.
Uses the pinned local-frame/trace formulas, not a reconstruction of global Galois cochains.
"""
from fractions import Fraction
from math import comb
from itertools import product

def vp(a,p):
 a=int(a); v=0
 assert a
 while a%p==0:a//=p;v+=1
 return v,a

def split_q(q,p):
 q=Fraction(q);a,u=vp(q.numerator,p);b,v=vp(q.denominator,p)
 return a-b,u*pow(v,-1,p)%p

def sym(g,M):
 a,b,c,d=g
 return [[sum(comb(4-j,s)*comb(j,i-s)*a**(4-j-s)*c**s*b**(j-i+s)*d**(i-s)
              for s in range(5-j) if 0<=i-s<=j)%M for j in range(5)] for i in range(5)]
def mv(A,x,M):return [sum(a*b for a,b in zip(row,x))%M for row in A]
def act(g,M):
 A=sym(g,M);d=g[0]*g[3]-g[1]*g[2];return [[d*x%M for x in row] for row in A]

def root(d,p,r,N):
 m=p;r%=p;assert (r*r-d)%p==0
 for j in range(1,N):
  cand=[r+i*m for i in range(p) if ((r+i*m)**2-d)%(m*p)==0]
  assert len(cand)==1;r=cand[0];m*=p
 return r

def root2(d,N):
 vals=[1];m=2
 for j in range(1,N):
  vals=[r+i*m for r in vals for i in range(2) if ((r+i*m)**2-d)%(2*m)==0];m*=2
 return next(r for r in vals if r%4==1)

def log5(a,n):
 m=2**(n+2);return next(j for j in range(2**n) if pow(5,j,m)==a%m)
def dyad(a,n):
 v,u=vp(a,2);s=int(u%4!=1);return s,v,log5((-1)**s*u,n)
def nome2(N):
 # lambda/16=6/215, theta quotient, actual half-nome valuation one.
 m=2**N
 hit=[]
 for t in range(2,m,4):
  f=(1+sum(pow(t,j*(j+1),m) for j in range(1,N)))%m
  g=(1+2*sum(pow(t,j*j,m) for j in range(1,N)))%m
  if (t*pow(f,4,m)*pow(pow(g,4,m),-1,m)-6*pow(215,-1,m))%m==0:hit.append(t)
 assert len(hit)==1;return hit[0]

d=-119
# A205.1, in the chosen marked basis; its frame-compatible local norm evaluations.
def beta(k,rad):
 c=k(rad)%2
 return [k(d)+2*k(64715),8*c,8*c+4*k(1290),0,2*k(540)]

cases={3:(Fraction(96,3440),(0,1,1,0)),5:(Fraction(215,1536),(0,1,1,-1)),
       7:(Fraction(119,3440),(1,0,0,1)),17:(Fraction(119,3440),(1,0,0,1)),43:(Fraction(215,1536),(0,1,1,-1))}
primitives={2:(16,32,0,32,16),3:(16,48,0,32,16),5:(0,16,0,0,0),7:(16,24,0,0,0),17:(3,8,0,0,0),43:(0,0,0,32,16)}
expected={2:['00000','00110','00000','01010'],3:['01100','00110'],5:['00000','01110'],7:['10100','01100'],17:['00101','01100'],43:['11100','01110']}
qtab={};kum={}; edges=0
for p in (2,3,5,7,17,43):
 if p==2:
  t=nome2(10); h=log5(t//2,7);assert (t,h)==(1002,85)
  r=root2(d,20); rad=2*(71+r); assert vp(rad,2)[0]+6<20
  G=[(-1,0,0),(5,1,0),(1,2,0),(1,0,1)];B=(0,1,1,0)
  def ar(g,M):a,b,c=g;return act((a,2*(b+h*c),0,1),M)
  def coc(g):
   a,b,c=g
   def k(x):s,v,i=dyad(x,4);return (s*(a-1)//2+v*b+i*c)%16
   return mv(sym(B,16),beta(k,rad),16)
  for g,a,b in product(range(1,32,2),range(16),range(16)):
   if a%2!=((g*g-1)//8)%2:continue
   v=(g,a,b);cv=coc(v)
   for u in G:
    w=(g*u[0]%32,(a+g*u[1])%16,(b+g*u[2])%16)
    assert coc(w)==[(a+b)%16 for a,b in zip(cv,mv(ar(v,16),coc(u),16))]
    edges+=1
 else:
  t,B=cases[p];vt,ut=split_q(t,p);assert vt==1
  g=next(g for g in range(2,p) if len({pow(g,i,p) for i in range(p-1)})==p-1)
  logs={pow(g,i,p):i for i in range(p-1)}
  def k(x,j):
   v,u=split_q(x,p);return v if j else logs[u*pow(ut,-v,p)%p]
  if p in (7,17):rad=71-2*root(1290,p,-24,9)
  else:
   n=k(d,0);assert n%2==0 and k(d,1)==0
   rad=2*(71+root(d,p,pow(g,n//2,p),9))
  assert vp(rad,p)[0]<8
  G=[0,1]
  def ar(j,M):return act((p,0,0,1) if j==0 else (1,2,0,1),M)
  def coc(j):return mv(sym(B,16),beta(lambda x:k(x,j)%16,rad),16)
  kum[p]=(ut,logs)
  # tame cocycle relation F tau=tau^p F
  F=ar(0,16);I=ar(1,16);v=coc(0);w=coc(1);wP=[0]*5
  for _ in range(p):
   wP=[(a+b)%16 for a,b in zip(wP,w)];w=mv(I,w,16);v=mv(I,v,16)
  assert [(a+b)%16 for a,b in zip(coc(0),mv(F,coc(1),16))]==[(a+b)%16 for a,b in zip(wP,v)]
  edges+=1
 a,b,c,e=B;back=sym((e,-b,-c,a),2);q=[]
 for g in G:
  x=primitives[p];vals=coc(g);actx=mv(ar(g,256),x,256)
  defect=[(16*z-y+w)%256 for z,y,w in zip(vals,actx,x)]
  assert all(v%128==0 for v in defect)
  q.append(mv(back,[v//128 for v in defect],2))
 assert [''.join(map(str,v)) for v in q]==expected[p],(p,q)
 qtab[p]=q
print('A205 literal primitives and quadratic columns verified:',len(qtab),'places;',edges,'cocycle edges/relations')

def hilbert2(a,b):
 v,x=vp(a,2);w,y=vp(b,2)
 return (((x-1)//2)*((y-1)//2)+v*((y*y-1)//8)+w*((x*x-1)//8))%2

def pair(p,c):
 q=qtab[p];val=0
 if p==2:
  for j in range(2):
   i=1+2*j;rad=(-1)**q[0][i]*2**q[1][i]*5**q[3][i]
   val+=hilbert2(c[j],rad)
 else:
  ut,logs=kum[p]
  for j in range(2):
   i=1+2*j;v,u=split_q(c[j],p);F=logs[u*pow(ut,-v,p)%p]
   val+=F*q[1][i]+v*q[0][i]+(p%4==3)*v*q[1][i]
 return val%2
norms=[(1,-1190),(-34,1),(1,-714),(-510,1)];tors=[(25585,1),(-1,1),(1290,25585),(1,-1),(1,1290)]
for p in qtab:print(p, ''.join(str(pair(p,c)) for c in norms))
def finite(c):return sum(pair(p,c) for p in qtab)%2
real=[finite(tors[1]),finite(tors[3])];assert real==[0,0]
assert [finite(c) for c in tors]==[0]*5
assert [finite(c) for c in norms]==[0,1,0,0]
print('A205 pairing on norm basis 0100; torsion rows 00000')
