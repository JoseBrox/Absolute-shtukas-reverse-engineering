"""CP-A45: five projected reference cochains and the next marked bits.
Exact finite matrix and local-affine calculations on the pinned A210/A242
inputs. The new d/2 boundary is not evaluated. This is not a full F8 lift.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'CP-A41'))
from local_scalar import *
from collections import deque
from math import comb
E=np.eye(5,dtype=np.int64);P=np.array([1,4,6,4,1],dtype=np.int64)
@lru_cache(None)
def dual(g,m):
 h=inv(g,m);return pow(det(h,m),-1,m)*rho(h,m).T%m

def p16(g):
 q=det(g,8);return [0,12*(g[1]//2%2),8*((g[1]//4+(g[3]-1)//4+int(q in (3,5)))%2)]
rows=[E[0],E[4],P]
# project e3 component (mod4 representative).
@lru_cache(None)
def defect(g):return np.array([(row@dual(g,32))[3]-row[3] for row in rows])%32
G=[(1,0,2,1),(31,0,0,1),(5,0,0,1),(1,0,0,5),(1,2,0,1)]

from itertools import product
# append the two odd coordinates modulo8. Use modulus32 uniformly,
# multiply by4 for rows that are only read modulo8.
R=[E[0],E[4],P,4*E[1],4*E[3]]
@lru_cache(None)
def low(g):return np.array(p16(g)+[0,4*eps6(g)[2]],dtype=np.int64)
@lru_cache(None)
def df(g):return np.array([(row@dual(g,32))[3]-row[3] for row in R])%32

def reference():
 pvs={};pivs=[{} for _ in R];bad=[0 for _ in R];q=deque([(1,0,0,1)]);pvs[q[0]]=[0]*len(R)
 while q:
  g=q.popleft();a=pvs[g]
  for i,h in enumerate(G):
   gh=mm(g,h,32);raw=(low(g)+low(h)+df(g)*eps6(h)[2]-low(gh))%32
   assert np.all(raw%16==0),(g,h,raw)
   z=[a[j]^(1<<i)^(int(raw[j]//16)<<5) for j in range(len(R))]
   if gh not in pvs:pvs[gh]=z;q.append(gh)
   else:
    for j in range(len(R)):
     x=z[j]^pvs[gh][j];piv=pivs[j]
     while x&31:
      k=(x&31).bit_length()-1
      if k in piv:x^=piv[k]
      else:piv[k]=x;x=0;break
     if x:bad[j]+=1
 print('vertices',len(pvs),'ranks',[len(x) for x in pivs],'contradictions',bad,flush=True)
 assert not any(bad)
 sols=[]
 for piv in pivs:
  s=0
  for k in sorted(piv):s|=((piv[k]&s).bit_count()%2^((piv[k]>>5)&1))<<k
  sols.append(s)
 print('generator high-bit masks',sols,flush=True)
 def p(g):
  g=tuple(x%32 for x in g);return (low(g)+16*np.array([(v&(s|32)).bit_count()%2 for v,s in zip(pvs[g],sols)]))%32
 for g in pvs:
  assert all(int(x)%8==0 for x in df(g))
  if g[1]==0 and g[0] in (1,31):assert low(g).tolist()==[0,0,0,0,0]
  for h in G:assert np.array_equal(p(mm(g,h,32)),(p(g)+p(h)+df(g)*eps6(h)[2])%32)
 return p

U=(-1,2,3,5,7,17,43)
M=256

def local_gens(p,sw):
 if p:
  B=mm(PLACES[p][1],(1,0,0,sw),M)
  gs=[mm(mm(inv(B,M),g,M),B,M) for g in ((p,0,0,1),(1,2,0,1))]
  return [tuple((-a if g[3]%4==3 else a)%M for a in g) for g in gs]
 return [(M-1,0,0,1)]

def local_affine(p,sw,ref):
 gs=local_gens(p,sw);n=len(gs)
 if p:
  f,i=[dual(g,M) for g in gs];ip=E.copy();ss=0*E
  for _ in range(p):ss=(ss+ip)%M;ip=ip@i%M
  A=np.hstack([E-ip,f-ss])%M
 else:A=(E+dual(gs[0],M))%M
 rows=list(A);base=[0]*5
 for j,g in enumerate(gs):
  for i in range(5):
   rr=np.zeros(5*n,dtype=np.int64);rr[5*j:5*j+5]=E[i]*(M//4)
   rows.append(rr);base.append((eps6(g)[2] if i==3 else 0)*(M//4))
  for row,b in zip(R,ref(g)):
   rr=np.zeros(5*n,dtype=np.int64);rr[5*j:5*j+5]=row*(M//32)
   rows.append(rr);base.append(int(b)*(M//32))
 rows=np.array(rows);base=np.array(base);out=set()
 # full affine bit equations; 1024 combinations each odd frame
 for x in range(1<<(len(R)*n)):
  rhs=base.copy()
  for j in range(n):
   for i in range(len(R)):rhs[5+j*(5+len(R))+5+i]+=((x>>(len(R)*j+i))&1)*(M//2)
  v,err=solve(rows,rhs,M)
  if v is not None:
   assert np.array_equal(rows@v%M,rhs%M);out.add(x)
 return out

def loc(a,p):
 if p==0:return [int(a<0)]
 f,i=kodd(Q(a),p,PLACES[p][0]);return [f%2,i%2]
def hil(a,b,p=2):
 if p==0:return int(a<0 and b<0)
 v,x=vp(a,p);w,y=vp(b,p)
 if p==2:
  x,y=modfrac(x,8),modfrac(y,8);return ((x-1)//2*((y-1)//2)+v*(y*y-1)//8+w*(x*x-1)//8)%2
 x,y=modfrac(x,p),modfrac(y,p);return (v*w*((p-1)//2)+w*int(pow(x,(p-1)//2,p)==p-1)+v*int(pow(y,(p-1)//2,p)==p-1))%2

def rad(m):
 a=1
 for i,u in enumerate(U):
  if m>>i&1:a*=u
 return a

def affine(vals,n):
 a=next(iter(vals));return [(r,(r&a).bit_count()%2) for r in range(1,1<<n) if all((r&(a^v)).bit_count()%2==0 for v in vals)]

def solve_binary(rows,n):
 piv={};mask=(1<<n)-1
 for row in rows:
  while row&mask:
   j=(row&mask).bit_length()-1
   if j in piv:row^=piv[j]
   else:piv[j]=row;row=0;break
  assert row==0
 free=[i for i in range(n) if i not in piv];out=[]
 print('global rank',len(piv),'free',len(free),flush=True)
 for s in range(1<<len(free)):
  x=sum(((s>>j)&1)<<i for j,i in enumerate(free))
  for i in sorted(piv):x|=((piv[i]&x).bit_count()%2^((piv[i]>>n)&1))<<i
  out.append(x)
 return out

def run():
 ref=reference();rows=[];pat={}
 for p in (3,5,7,17,43,0):
  n=2 if p else 1;allowed=local_affine(p,1,ref)|local_affine(p,3,ref);pat[p]=allowed
  cs=affine(allowed,5*n)
  print('p',p,'patterns',len(allowed),'affine',sum(all((x&r).bit_count()%2==b for r,b in cs) for x in range(1<<(5*n))),flush=True)
  for r,b in cs:
   row=sum(1<<(7*j+i) for j in range(5) for i,u in enumerate(U) if (sum(v<<(5*k+j) for k,v in enumerate(loc(u,p)))&r).bit_count()%2)
   rows.append(row|(b<<35))
 sol=solve_binary(rows,35)
 # retain exact frame-union patterns
 sol=[x for x in sol if all(sum(v<<(5*k+j) for j in range(5) for k,v in enumerate(loc(rad(x>>(7*j)&127),p))) in pat[p] for p in pat)]
 print('actual necessary shadow count',len(sol),flush=True)
 # Provide the exact global functional for the next b bit and check its
 # span independently of enumerating all affine solutions.
 target=sum(hil(u,v)<<(7*j+i) for j,v in ((0,-10),(2,-5),(3,10)) for i,u in enumerate(U))
 piv={}
 for r in rows:
  v=r
  while v&((1<<35)-1):
   j=(v&((1<<35)-1)).bit_length()-1
   if j in piv:v^=piv[j]
   else:piv[j]=v;v=0;break
  assert v==0
 v=target
 while v&((1<<35)-1):
  j=(v&((1<<35)-1)).bit_length()-1
  assert j in piv;v^=piv[j]
 print('b/2 character functional',hex(target),'forced global bit',v>>35,flush=True)
 assert v>>35 in (0,1)
 global_b_bit=v>>35
 # dyadic normalized toric-first basis swapped: global marked action lower triangular.
 # Choose representative of the index-two coset and actual t with exponent 85 mod128.
 # local characters evaluated on generators by actual squareclasses of -1,2,5.
 g2=[(-1,0,0),(5,1,0),(1,2,0),(1,0,1)]
 def localchar(a):
  v,u=vp(a,2);r=modfrac(u,8);return [int(r%4==3),v%2,0,int(r in (3,5))]
 from collections import Counter
 stats=Counter();examples={}
 for x in sol:
  a=[rad(x>>(7*j)&127) for j in range(5)]
  for sw in (1,3):
   B=mm((0,1,1,0),(1,0,0,sw),32)
   gs=[mm(mm(inv(B,32),(g,2*(u+85*v),0,1),32),B,32) for g,u,v in g2]
   gs=[tuple((-z if g[3]%4==3 else z)%32 for z in g) for g in gs]
   # ref projections are divisible16 on this local subgroup; ref odd rows /16
   # give Y_1/4,Y_3/4 mod2. The binary local chars from these evaluations.
   refs=np.stack([ref(g) for g in gs]);assert not np.any(refs%16),refs
   bits=refs//16
   assert not np.any(bits[2]) # third generator lies in kernel of binary characters
   ra=[(-1)**int(bits[0,j])*2**int(bits[1,j])*5**int(bits[3,j]) for j in range(5)]
   ref_bit=hil(ra[0],-10)^hil(ra[2],-5)^hil(ra[3],10)
   assert ref_bit==global_b_bit
   if x==sol[0]:print('dyadic frame',sw,'reference classes',ra,'reference b bit',ref_bit,flush=True)
   aa=[a[j]*ra[j] for j in range(5)]
   # V=Y/4, local CB76 computation. Inverse swap here gives the actual first marked top.
   w=hil(aa[0],-10)^hil(aa[2],-5)^hil(aa[3],10)
   d=hil(aa[1],2)
   stats[(w,d)]+=1;examples[(w,d)]=a
 print('next digits necessary possibilities',stats,'examples',examples,flush=True)
 assert set(stats)=={(0,0),(0,1)}
 return ref,sol

# Pure constraints and reference cochains determine an actual F3 representative.
# Remaining mod8 coordinates differ from it by included binary odd classes.
def ref8(g,ref):
 c=eps6(g)[2]%2
 # 6 Y2 mod16 = 8(r0+chi2) - 12*c - 4*eps_mu
 # only the multiple of 4 residue mod8 is needed.
 y2=4*((g[3]-1)//4+eps6(g)[0])%8
 return np.array([0,ref(g)[3]//4,y2,ref(g)[4]//4,4*c],dtype=np.int64)%8

def mask(a):return sum((int(a<0) if p==-1 else vp(a,p)[0]%2)<<i for i,p in enumerate(U))
def pair(a,b):return mask(a)|(mask(b)<<7)
def span(xs):
 s={0}
 for x in xs:s|={x^y for y in s}
 return s
C=[pair(1,-1190),pair(-34,1),pair(1,-714),pair(-510,1)]
T0=[pair(25585,1),pair(-1,1),pair(1290,25585),pair(1,-1),pair(1,1290)]
I5=span(C+T0);I7=span([C[0]^C[1]]+C[2:]+T0);Iinf=span(C[2:]+T0)

def check():
 ref,sol=run()
 # full F3 cocycle verified on all generator edges in actual G32.
 q=[(1,0,0,1)];seen=set(q);coc={}
 for g in q:
  x=ref8(g,ref);coc[g]=x
  for h in G:
   gh=mm(g,h,32);assert np.array_equal(ref8(gh,ref),(x+dual(g,8)@ref8(h,ref))%8)
   if gh not in seen:seen.add(gh);q.append(gh)
 assert len(q)==32768
 print('full reference F3 cochain edges',len(q)*5)
 # Project five-shadow system to the odd residual correction pair.
 # d/2 equals the Hilbert functional on second pure high bit (dyadic reference trivial).
 data={}
 for s in sol:
  r=s>>21;d=hil(rad(s>>7&127),2)
  data.setdefault(r,set()).add(d)
 print('odd pair count',len(data),'ambiguities',sum(len(v)>1 for v in data.values()))
 base=pair(2,15);assert base in data and data[base]=={0}
 coset={v^base for v in data}
 assert coset==I5 and len(data)==512 and all(len(v)==1 for v in data.values())
 print('affine I5 coset base',base,'squareclasses',(2,15))
 # exact match for each norm-coordinate coset, all 512 patterns.
 tors=span(T0)
 for n in range(16):
  z=0
  for j in range(4):
   if n>>j&1:z^=C[j]
  for t in tors:assert data[base^z^t]=={(n&3).bit_count()%2}
 print('d next bit functional mask 3, constant 0 on base (2,15)')
 print('reference F3 generator values',[(g,ref8(g,ref).tolist()) for g in G])
 return data
if __name__=='__main__':check()
