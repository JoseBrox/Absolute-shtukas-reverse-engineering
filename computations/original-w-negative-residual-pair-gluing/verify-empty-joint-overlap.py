from fractions import Fraction as Q
from itertools import product, combinations
from math import gcd

# The literal W columns on a finite split-frame coefficient control.
cols=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
e=tuple(tuple(int(i==j) for i in range(6)) for j in range(6))
k=tuple(x+y for x,y in zip(e[1],e[4]))
basis=tuple(range(6))
def sc(c,v):return tuple(c*x for x in v)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def synth(tup,m):
 return tuple(tuple(sum(c[i]*t[j] for c,t in zip(cols,tup))%m for j in basis) for i in range(3))
def mod(v,m):return tuple(x%m for x in v)
def in_span_p(v,top,m):return all(v[j]%m==0 for j in range(top+1,6))
def in_r(v,top,m):return all(v[j]%m==0 for j in range(0,top+1))
def in_terminal(v,r,m):
 if r==2:return all(v[j]%m==0 for j in range(5))
 return all(v[j]%m==0 for j in (0,2,3)) and (v[1]-v[4])%m==0
def read(tup,i,m):
 A,B,C,D,E,F=tup
 return (in_span_p(A,(0,2,1)[i],m) and in_r(B,(-1,1,0)[i],m)
   and in_span_p(C,2,m) and in_r(D,2,m) and in_span_p(E,(4,4,5)[i],m)
   and in_terminal(F,i,m))

Z=tuple(0 for _ in basis)
caps=loss=hit=0
for m in (2,3,4,5,7,9,25,27,49):
 for s in range(m):
  y=(sc(s,e[1]),e[3],e[5])
  s12=(Z,sc(-s,e[4]),Z,e[3],sc(s,k),add(e[5],sc(-3*s,k)))
  s13=(Z,sc(s,e[1]),Z,e[3],Z,e[5])
  s23=(sc(-3*s,e[1]),Z,sc(6*s,e[1]),e[3],sc(-2*s,e[1]),e[5])
  for pair,src in zip(combinations(range(3),2),(s12,s13,s23)):
   assert all(read(src,i,m) for i in pair)
   assert synth(src,m)==y
  # The actual columns on the earlier coordinate e1, for arbitrary triple competitors:
  # A,B,D,F have zero e1 by their listed triple ranges; only C and E remain.
  assert all(not read(tup,i,m) for tup,i in (
      ((e[1],Z,Z,Z,Z,Z),0),((Z,e[1],Z,Z,Z,Z),1),
      ((Z,Z,Z,e[1],Z,Z),0),((Z,Z,Z,Z,Z,e[1]),2)))
  got=any(((u+v)%m,u%m,(u+3*v)%m)==(s,0,0)
          for u,v in product(range(m),repeat=2))
  assert got==(3*s%m==0)
  if got:
   src=(Z,Z,Z,e[3],sc(s,e[1]),e[5])
   assert all(read(src,i,m) for i in range(3)) and synth(src,m)==y
   hit+=1
  else:
   loss+=1
  caps+=1
 assert sum(3*s%m==0 for s in range(m))==gcd(3,m)

margins=0
for E0,margin,jit in product((Q(1,100),Q(1,1000),Q(1,16384)),
                            (Q(1,300),Q(1,256),Q(1,225)),(-1,1)):
 r=E0/4
 # One residual throughout each family; exact rational endpoint furniture.
 blur=r*margin*jit
 rr=r+blur
 a=[-3*r/2,3*r/2,Q(0)]
 t=[-r/8,r/8,3*r]
 def gap(ids,x):
  g=[x[i] for i in ids]
  return max(g)-min(g)
 assert gap((0,1),a)>2*rr and gap((0,1),t)<2*rr
 assert all(gap(p,a)<2*rr and gap(p,t)>2*rr for p in ((0,2),(1,2)))
 assert gap((0,1,2),a)>2*rr and gap((0,1,2),t)>2*rr
 assert min(t[:2])+rr>r/2 and max(t[:2])-rr<-r/2
 assert min(a[:2])+rr>-r and max(a[:2])-rr<r
 assert Q(3,8)/3+Q(3,4)*Q(23,60)<Q(17,30)
 margins+=1
print(f'{caps} direct literal all-pair graph controls; {hit} triple survivors and {loss} strict failures.')
print('All-pair ordinary sections use separate original source amplitudes; triple earlier gate detected at depth 9.')
print(f'{margins} exact rational compensated-residual and extrema-pattern controls.')
