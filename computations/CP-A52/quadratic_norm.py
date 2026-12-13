from fractions import Fraction as Q
from itertools import product
import sympy as sp
S=(2,3,5,7,17,43)
lam=Q(96,215); mu=1-lam
# F=Q(r), r²=lam. Elements represented by a+b*r.
def vp(a,p):
 a=Q(a)
 if not a: raise ValueError('zero')
 v=0
 while a.numerator%p==0: a/=p;v+=1
 while a.denominator%p==0: a*=p;v-=1
 return v,a

def mod(a,p):
 a=Q(a);return a.numerator*pow(a.denominator,-1,p)%p

def hil(a,b,p):
 if p==0:return int(a<0 and b<0)
 v,u=vp(a,p);w,z=vp(b,p)
 if p==2:
  u=mod(u,8);z=mod(z,8)
  return ((u-1)//2*((z-1)//2)+v*(z*z-1)//8+w*(u*u-1)//8)%2
 return (v*w*((p-1)//2)+v*(pow(mod(z,p),(p-1)//2,p)==p-1)+w*(pow(mod(u,p),(p-1)//2,p)==p-1))%2

def norm(x):a,b=x;return a*a-lam*b*b
# At ramified odd p, use pi = r if v_p(lam)=1, and 1/r if -1.
# Leading residue as (ord_pi, unit). rational p/pi² is unit 1/(lam/p) or lam*p.
def ramval(x,p):
 a,b=x;vl,_=vp(lam,p);assert abs(vl)==1
 vs=[]
 for i,t in enumerate((a,b)):
  if not t:continue
  e,u=vp(t,p);v=2*e+i*vl
  # p = pi²*C; r=pi^vl
  C=Q(p,1)/lam if vl==1 else p*lam
  vs.append((v,mod(u*C**e,p)))
 assert len(vs)==1 or vs[0][0]!=vs[1][0]
 return min(vs)

def splitval(x,p,r0):
 # lam is a p-adic unit here; r0 simple root mod p. Lift by Hensel.
 a,b=x;va=vp(a,p)[0] if a else 1000;vb=vp(b,p)[0] if b else 1000
 m=min(va,vb); a/=Q(p)**m;b/=Q(p)**m
 R=r0;md=p
 for j in range(1,20):
  nmd=md*p; d=mod(lam-R*R,nmd);assert d%md==0
  R+=md*((d//md)*pow(2*R,-1,p)%p);md=nmd
  n=mod(a+b*R,md)
  if n:
   v,u=vp(n,p);return m+v,mod(u,p)
 raise ValueError('precision')

def split_hil(x,y,p,r0):
 v,u=splitval(x,p,r0);w,z=splitval(y,p,r0)
 return (v*w*((p-1)//2)+v*(pow(z,(p-1)//2,p)==p-1)+w*(pow(u,(p-1)//2,p)==p-1))%2

def ram_hil(x,y,p):
 v,u=ramval(x,p);w,z=ramval(y,p)
 return (v*w*((p-1)//2)+v*(pow(z,(p-1)//2,p)==p-1)+w*(pow(u,(p-1)//2,p)==p-1))%2

b0=(Q(1),Q(1)); ts=[(Q(0),Q(-1)),(Q(1),Q(-1)),(Q(-1),Q(-1))]
assert norm(b0)==mu
places=[]
# At 2 b0=1+r square by v_w(r)=5 > 2v_w(2)=4.
places.append(('2',lambda q:[hil(q,norm(t),2) for t in ts]))
for p in S[1:]:
 v,_=vp(lam,p)
 if v%2:
  ref=[ram_hil(b0,t,p) for t in ts]
  places.append((str(p),lambda q,p=p,ref=ref:[(x+hil(q,norm(t),p))%2 for x,t in zip(ref,ts)]))
 else:
  roots=[i for i in range(p) if i*i%p==mod(lam,p)];assert len(roots)==2
  for R in roots:
   ref=[split_hil(b0,t,p,R) for t in ts]
   places.append((f'{p}:{R}',lambda q,p=p,R=R,ref=ref:[(x+split_hil((Q(q),Q(0)),t,p,R))%2 for x,t in zip(ref,ts)]))
places.append(('real+',lambda q:[int(q<0),0,int(q<0)]))
places.append(('real-',lambda q:[0,0,int(q<0)]))
# Mask q modulo squares of Q, not F; duplicate by lambda harmless.
Q0=[(-1)**b[0]*sp.prod(p**e for p,e in zip(S,b[1:])) for b in product((0,1),repeat=7)]
Q0=list(map(int,Q0)); left=Q0[:]
print('places:',[p for p,f in places]); print('target norm:',mu)
for p,f in places:
 left=[q for q in left if f(q)==[0,0,0]]
 print(p,len(left),left if len(left)<=16 else '')
print('survivors:',left)
# Exact linear obstruction: each constraint is an affine equation on 7 bits.
# Print matrix using basis -1,2,3,5,7,17,43.
for p,f in places:
 const=f(1);m=[[a^b for a,b in zip(f(q),const)] for q in (-1,*S)]
 print(p, 'rhs',const, 'rows',list(map(list,zip(*m))))
