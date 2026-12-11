import a39 as A
from a39 import *
# replace global shadow projection, four chars + new E
old=A.shadow
def sh(y,gs,dyadic=False):
 z=old(y,gs,dyadic);out=0
 for j,g in enumerate(gs):
  v=y[5*j:5*j+5];em=g[0][1]//2%4
  e=v[3]%2 if dyadic else (v[3]-em)//2%2
  out|=(((z>>(4*j))&15)+(16*e))<<(5*j)
 return out
A.shadow=sh

def newrows(m):
 rows=[]
 for p in (3,5,7,17,43,0):
  vals=odd(p,1,m)|odd(p,3,m) if p else real(m)
  print('odd E',m,p,len(vals))
  for mask,bit in affine(vals,10 if p else 5):
   r=sum(1<<(7*j+i) for j in range(5) for i,u in enumerate(U) if parity(sum((local(u,p)[t]<<(5*t+j)) for t in range(2 if p else 1))&mask))
   rows.append(r|(bit<<35))
 # global Bockstein of correction from A218. The correction residual d1=D,d3=E.
 # w2=A+B+R+baseR+D+E; baseR=2mu.
 for p in (2,3,5,7,17,43,0):
  for a,t,js in [(1290,0,(0,1,3,2)),(25585,0,(0,1,3,4)),(-1,1,(0,1,3,2,4))]:
   row=0
   for j in js:
    for i,u in enumerate(U):row^=hilp(a,u,p)<<(7*j+i)
   if t:
    for i,u in enumerate(U):row^=hilp(25585,u,p)<<(14+i);row^=hilp(1290,u,p)<<(28+i)
   bit=hilp(a,2*25585,p);rows.append(row|(bit<<35))
 return rows

def red(rows,n):
 piv={}
 for row in rows:
  while row&((1<<n)-1):
   j=(row&((1<<n)-1)).bit_length()-1
   if j in piv:row^=piv[j]
   else:piv[j]=row;row=0;break
  assert row==0
 return piv

def sols(piv,n):
 free=[i for i in range(n) if i not in piv];out=[]
 for s in range(1<<len(free)):
  x=sum(((s>>j)&1)<<i for j,i in enumerate(free))
  for i in sorted(piv):x|=(parity(piv[i]&x)^((piv[i]>>n)&1))<<i
  out.append(x)
 return out

def dyad_char_new(x,c):
 out=0
 for j in range(5):
  mask=(x>>(7*j))&127;d=1
  for i,u in enumerate(U):
   if mask>>i&1:d*=u
  if j==3:d*=2
  v,u=vp(d,2);s=int(u%4==3);w=int(u%8 in (3,5));
  for t,b in enumerate((s,w,(v+w*(1+c))%2)):out|=b<<(5*t+j)
 return out
if __name__=='__main__':
 for m in (64,128,256):
  piv=red(newrows(m),35);s=sols(piv,35);print('rank',len(piv),'solutions',len(s),'d',set(parity(x&dmask(2,1)) for x in s));good=set()
  for c in range(m//2):
   pat,d=dyad(c,m);good|={x for x in s if dyad_char_new(x,c) in pat}
  print('dyad ext survivors',len(good),'d',set(parity(x&dmask(2,1)) for x in good));print('D,E=0',sum(1 for x in good if not (x&(127<<14|127<<28))),set(parity(x&dmask(2,1)) for x in good if not (x&(127<<14|127<<28))))

def coset_certificate():
 s=sols(red(newrows(256),35),35)
 def mask(u):return sum((int(u<0) if p==-1 else vp(u,p)[0]%2)<<i for i,p in enumerate(U))
 def pair(a,b):return mask(a)|(mask(b)<<7)
 T=span([pair(25585,1),pair(-1,1),pair(1290,25585),pair(1,-1),pair(1,1290)])
 C=[pair(1,-1190),pair(-34,1),pair(1,-714),pair(-510,1)]
 I=span(list(T)+C[2:]);assert len(I)==128
 expected={r^v for r in I for v in [pair(1,1),pair(15,1),pair(1,15),pair(15,15)]}
 found={}
 for x in s:
  t=(x>>14&127)|((x>>28&127)<<7)
  assert t not in found
  found[t]=x
  c=[]
  for n in range(16):
   v=0
   for j,w in enumerate(C):
    if n>>j&1:v^=w
   if t^v in T:c.append(n)
  assert len(c)==1 and parity(c[0]&3)==parity(x&dmask(2,1))
 assert set(found)==expected
 print('four cosets, 128 shadows each, d equals c1+c2 of D,E')
 # Strict dual witness (15,1): first local invariant boundary at every place.
 for p in (2,3,5,7,17,43,0):
  def bs(u):return [hil(u,-1),hil(u,2),hil(u,5)] if p==2 else local(u,p)
  def val(a,b):return sum(x<<i for i,x in enumerate(bs(a)+bs(b)))
  assert val(15,1) in span([val(25585,1),val(-1,1),val(1290,25585),val(1,-1),val(1,1290)])
 print('strict dual witness (15,1) checked at all seven places')
if __name__=='__main__':coset_certificate()
