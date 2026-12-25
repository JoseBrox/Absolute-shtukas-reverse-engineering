from itertools import product,combinations
from random import Random
from functools import lru_cache
from math import gcd
R=Random(170431)
n=12
Z=(0,)*n
specs=[(a,b,c,d,e,f) for a,b in product(range(3),repeat=2) for c,d in product(range(3,5),repeat=2) for e,f in product(range(5,8),repeat=2)]
basis=[tuple((1 if j==i else ((3*i+2*j+1)%5-2 if j<i else 0)) for j in range(n)) for i in range(n)]
for i in (8,10):basis[i]=tuple((1 if j==2 else -1 if j==3 else v) for j,v in enumerate(basis[i]))
def sub(x,y,m):return tuple((a-b)%m for a,b in zip(x,y))
def add(x,y,m):return tuple((a+b)%m for a,b in zip(x,y))
def sm(c,x,m):return tuple(c*a%m for a in x)
def span(xs,m):
 S={Z}
 for x in xs:
  S={add(v,sm(c,x,m),m) for v in S for c in range(m)}
 return S
def rho(y,f,m):
 z=y
 for i in range(n-1,f,-1):
  z=sub(z,sm(z[i],basis[i],m),m)
 return z
def ends(F):
 return tuple((min if i%2==0 else max)(f[i] for f in F) for i in range(6))
@lru_cache(None)
def Himg(m,a,b,e,f):
 return {v for v in span([tuple(3*z%m if a<j<=b else 0 for j,z in enumerate(basis[i]))
                          for i in range(f+1,e+1)],m)}
def gates(F,yy,m):
 a,b,c,d,e,f=ends(F)
 y1,y2,y3=yy
 Y2=tuple(s if j<=d else 0 for j,s in enumerate(y2))
 W=rho(y3,f,m)
 U=any(Y2[i] for i in range(c+1,n))
 V=any(W[i] for i in range(e+1,n))
 A=tuple((3*y1[i]-2*Y2[i]-W[i])%m if a<i<=b else 0 for i in range(n))
 K=tuple((W[j]-Y2[j])%m for j in range(b+1,min(e,f)+1) if not b<j<=a and not d<j<=c)
 return (not U,not V,not any(k%gcd(3,m) for k in K),A in Himg(m,a,b,e,f)),A

checked=alltriples=glued=0
for mod in (2,3,4,5,7,9):
 for k in range(1200):
  # Four distinct extremizers with separated early/middle groups and two nonempty terminal horns.
  F=[(a,b,R.randint(5,6),R.randint(5,6),e,f)
       for a,b,e,f in zip((1,4,3,3),(0,3,1,1),(10,10,8,10),(7,7,7,9))]
  Y=tuple(tuple((R.randint(0,mod-1) if R.randrange(5)==0 else 0) for i in range(n)) for j in range(3))
  if k==0:Y=(tuple((1 if j==2 else mod-1 if j==3 else 0) for j in range(n)),Z,Z)
  pairg=[gates(pair,Y,mod)[0] for pair in combinations(F,2)]
  if not all(all(g) for g in pairg):continue
  gs,D=gates(F,Y,mod)
  a,b,c,d,e,f=ends(F)
  al,bl,cl,dl,el,fl=ends([F[0],F[1],F[3]])
  ar,br,cr,dr,er,fr=ends([F[0],F[1],F[2]])
  assert (a,b)==(al,bl)==(ar,br)
  M=Himg(mod,a,b,e,f)
  L=Himg(mod,a,b,el,fl)
  U=Himg(mod,a,b,er,fr)
  assert M<=L and M<=U and all(gs[:3])
  G=[gates(tr,Y,mod)[0] for tr in combinations(F,3)]
  if all(all(g) for g in G):
   assert D in L & U
   assert all(gs)==(D in M)
   if mod==3:assert all(gs)
   alltriples+=1
  glued+=int(all(gs));checked+=1

# Pure-face exact quotient formula including non-divisible moduli.
# I_−,I_+ below are two possible literal split-control images; these are tests of the recovery,
# never claims about the Gaussian W overlap.
qtests=0;ep=[]
for r in (2,3,4,5,7,9,25,27,49):
 for variant in (0,1,2):
  ca=lambda a,b:((3*a)%r,(3*b)%r)
  xy=list(product(range(r),repeat=2))
  M={ca(i,0) for i in range(r)} if variant==2 else {(0,0)}
  C0=[(0,i) for i in range(r)] if variant!=2 else xy
  C1=[(i,0) for i in range(r)] if variant==0 else [(0,i) for i in range(r)] if variant==1 else [(i,(i+j)%r) for i,j in xy]
  carry={ca(*u):u for u in C0}
  I0=set(carry)
  I1={ca(*u) for u in C1}
  assert M<=I0 and M<=I1
  A=I0&I1
  sums={((v[0]+w[0])%r,(v[1]+w[1])%r) for v in I0 for w in I1}
  assert len(A)*len(sums)==len(I0)*len(I1)
  pure={ca(i,j) for i,j in xy if ca(i,j) in A}
  assert pure==A
  for d in A:
   # Real code uses 3H k from the carried side: exact alternative preimage, no multiplication inverse.
   z=carry[d]
   assert z in C0 and ca(*z)==d
  if r==3: assert len(A)==len(M)==1
  qtests+=1

from fractions import Fraction as Q
import itertools
margin=0
for E,err,safe in itertools.product((Q(1,100),Q(1,1000),Q(1,16384)),
                                      (Q(-1,384),Q(0),Q(1,384)),(False,True)):
 r=E/4
 ell=r*(1+err) # -tau; same physical error for every family
 aa=[-3*r/2,3*r/2,-r/8,r/8]
 tt=[-r/8,r/8,-3*r/2,(3 if safe else Q(3,2))*r]
 def hole(F):return (min(aa[i] for i in F)+ell,max(aa[i] for i in F)-ell)
 def T(F):return (max(tt[i] for i in F)-ell,min(tt[i] for i in F)+ell)
 aa_F=hole(range(4));t_F=T(range(4))
 assert aa.index(min(aa))==0 and aa.index(max(aa))==1 and tt.index(min(tt))==2 and tt.index(max(tt))==3
 assert aa_F[0]<aa_F[1] and t_F[0]>t_F[1]
 aleft=hole((1,2,3));aright=hole((0,2,3))
 assert aleft[0]>aleft[1] and aright[0]>aright[1]
 tl=T((0,1,3));tr=T((0,1,2))
 assert tr[0]<tr[1] and ((tl[0]>tl[1])==safe)
 assert T((0,1))[0]<T((0,1))[1]
 assert max(abs(i) for i in aa)/3+Q(23,60)*max(abs(i) for i in tt)<Q(17,30)*E
 margin+=1
print(checked,"exact actual-type selector algebra controls after pair eligibility;",alltriples,"also passing all triples.")
print(qtests,"direct finite pure-output quotient and nondivision recovery controls.")
print(margin,"exact rational four-selector and transparent-subclass endpoint tests.")
