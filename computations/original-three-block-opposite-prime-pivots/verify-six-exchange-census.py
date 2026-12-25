#!/usr/bin/env python3
"""FF: exact six-exchange obstruction in the original AP26J.3/AP26M.3b stock."""
from collections import Counter, defaultdict
from itertools import product,combinations
from math import gcd
from fractions import Fraction as F
import hashlib,json,sys,subprocess
ROOT = sys.argv[1] if len(sys.argv)==2 else '.'
REF='d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e'
Q=14; W='LL HL LK HK MH KH MM KM'.split(); S=(1,3)
def git(path):return subprocess.check_output(['git','-C',ROOT,'show',REF+':'+path]).decode()
src=git('computations/three-original-pattern-blocks/verify.js')
assert hashlib.sha256(src.encode()).hexdigest()=='80571d6e80b3860f414114492dea08ca07c07ae821c02c2e1538416a657351e6'
records=json.loads(src.split('const P = ',1)[1].split(';\n\nfunction',1)[0])
record,=[r for r in records if r['B']==[1,3]]
name={i:''.join(W[i>>k&7]for k in(0,3,6))for i in range(512)}
T={i for i in name if record['pay'][i]!='.'}
row2={i:sum((x in 'MK')<<j for j,x in enumerate(word)) for i,word in name.items()}
col7={i:sum((x in 'MH')<<j for j,x in enumerate(word)) for i,word in name.items()}
grade={i:sum(x in 'ML'for x in w)for i,w in name.items()}
assert len(T)==128 and sum(grade[i] for i in T)==384
def tp(a,b):return tuple(x*y for x in a for y in b)
def local(w,b):
 vals0={'L':(1,0),'M':(0,1),'H':(7,2),'K':(2,7)}
 vals1={**vals0,'K':(2,-31087)}
 a,b0=(w[::-1]if b else w)
 v=tp(vals0[a],vals1[b0])
 a,c,d,e=v
 n=(a-28*c-14*d,98*c,28*d,14*e)if b else(14*a,14*c-4*e,14*d-7*e,14*e)
 return v,n
lcl={(w,b):local(w,b) for w in W for b in (0,1)}
def offer(i,s):
 raw=num=(Q**grade[i],)
 for k in range(3):
  v,n=lcl[(name[i][2*k:2*k+2],s>>k&1)]
  raw=tp(raw,v);num=tp(num,n)
 d=gcd(Q**6,*num)
 return raw,tuple(x//d for x in num),Q**6//d
offers={(i,s):offer(i,s)for i in name for s in S}
allow={i for i in name if gcd(offers[i,1][2],offers[i,3][2])==1}
assert T<=allow
R,C=defaultdict(list),defaultdict(list)
for i in sorted(T):R[row2[i]].append(i)
for i in sorted(allow-T):C[col7[i]].append(i)
BASE={i:tuple(offers[i,s][0][63]//Q**5 for s in S)for i in name if grade[i]>=5 and any(offers[i,s][0][63]for s in S)}
assert BASE=={310:(2,2),422:(2,2),436:(2,2),438:(14,14),439:(-31087,-31087),446:(7,-31087),502:(7,7)}
def enum(d):
 def walk(old,new,rows,cols):
  for x in C[col7[old[-1]]]:
   r=row2[x]
   if len(old)==d:
    if r==row2[old[0]]:yield tuple(old),tuple(new+[x])
    continue
   if r in rows:continue
   for y in R[r]:
    c=col7[y]
    if y>old[0] and c not in cols:
     yield from walk(old+[y],new+[x],rows|{r},cols|{c})
 for y in sorted(T):
  yield from walk([y],[],{row2[y]},{col7[y]})
I={i:1<<j for j,i in enumerate(sorted(BASE))}
def pmask(a):return sum(I.get(i,0)for i in a)
def projected(B):
 rows={i:BASE[i] for i in B&BASE.keys()}
 ds=tuple(gcd(*(v[j]for v in rows.values()))for j in range(2))
 if not all(ds):return False
 # Can use sparse determinant of two distinct named column axes over all residue fields
 # relevant to the coefficientwise gcd; any p not here gives identical support.
 for p in (2,7,4441):
  a,b=[{i for i,v in rows.items()if v[j]//ds[j]%p}for j in range(2)]
  if not(a and b and len(a|b)>=2):return False
 return True
possible={p for p in range(128)if projected({i for i in I if p&I[i]})}
MASK0=pmask(T)

assert len(allow)==344 and sum(grade.values())==1536
assert all(gcd(offers[i,1][2],offers[i,3][2])==1 for i in T)
assert all(offers[i,s][2]==1 for i in BASE for s in S)
# Independent physical reconstruction from the original AP26B generators.
def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def sc(k,a):return tuple(k*x for x in a)
def lin(*a):
 ans=(0,)*len(a[0][1])
 for k,v in a:ans=plus(ans,sc(k,v))
 return ans
Pa=((14,0,0,0),(0,14,0,0),(0,0,14,0),(0,4,7,14))
Pb=((196,0,0,0),(56,2,0,0),(98,0,7,0),(0,0,0,14))
uu=(14,4,49,14)
qa=[tuple(14 if j==i else 0 for j in range(4))for i in range(4)]
assert Pa[3]==lin((1,uu),(-1,qa[0]),(-3,qa[2]))
assert uu==lin((1,Pa[3]),(1,qa[0]),(3,qa[2]))
assert sc(14,qa[3])==lin((14,Pa[3]),(-4,qa[1]),(-7,qa[2]))
assert Pb[1]==lin((4,uu),(-1,qa[1]),(-14,qa[2]),(-4,qa[3]))
assert Pb[2]==lin((7,uu),(-2,qa[1]),(-24,qa[2]),(-7,qa[3]))
assert uu==lin((-4,Pb[0]),(2,Pb[1]),(7,Pb[2]),(1,Pb[3]))
assert qa[1]==lin((7,Pb[1]),(-2,Pb[0])) and qa[2]==lin((2,Pb[2]),(-1,Pb[0]))
def triangular(C,x):
 z=list(map(F,x)); ans=[F(0)]*4
 for j in range(3,-1,-1):
  a=z[j]/C[j][j];ans[j]=a
  z=[t-a*s for t,s in zip(z,C[j])]
 assert not any(z)
 return tuple(ans)
def lcm(*xs):
 n=1
 for x in xs:n=n*x//gcd(x,n)
 return n
for i in name:
 for sh in S:
  sol=(Q**grade[i],)
  for k in range(3):
   b=sh>>k&1; v,n=lcl[(name[i][2*k:2*k+2],b)]
   sol=tp(sol,triangular((Pa,Pb)[b],v))
  m=lcm(*(x.denominator for x in sol))
  assert m==offers[i,sh][2] and tuple(m*x for x in sol)==offers[i,sh][1]
print('FF immutable stock: 1024 independent literal triangular multiplier checks; 216 eligible incoming names.')

bits=lambda ns:sum(1<<i for i in ns)
groups={d:[] for d in range(2,7)}
buck={d:defaultdict(list)for d in groups}
for d in groups:
 for a,b in enum(d):
  A, B=bits(a),bits(b); m=pmask(a)^pmask(b); k=sum(grade[i]for i in b)-sum(grade[i]for i in a)
  x=(A,B,m,k,a,b)
  groups[d].append(x);buck[d][(m,k)].append(x)
assert [len(groups[d])for d in range(2,7)]==[181,424,781,977,572]
def key(a,b):return tuple(sorted(a)),tuple(sorted(b))
def primary_queue():
 for x in groups[6]:
  if x[3]==0 and MASK0^x[2] in possible:yield '12',(x,)
 for d,e in ((2,4),(3,3)):
  for x in groups[d]:
   for w in possible:
    for y in buck[e].get((w^MASK0^x[2],-x[3]),()):
     if d==e and x[:2]>y[:2]:continue
     yield str(2*d)+'+'+str(2*e),(x,y)
 for i,x in enumerate(groups[2]):
  for y in groups[2][i+1:]:
   if x[0]&y[0]or x[1]&y[1]:continue
   for w in possible:
    for z in buck[2].get((w^MASK0^x[2]^y[2],-x[3]-y[3]),()):
     if z[:2]<=max(x[:2],y[:2]):continue
     yield '4+4+4',(x,y,z)
def sets():
 seen=defaultdict(set)
 for phase,args in primary_queue():
  out=in0=mask=delta=0
  for a,b,m,k,X,Y in args:
   if out&a or in0&b:break
   out|=a; in0|=b;mask^=m;delta+=k
  else:
   assert delta==0 and MASK0^mask in possible
   A=sum((x[-2]for x in args),());Y=sum((x[-1]for x in args),())
   assert len(set(A))==len(set(Y))==6
   assert Counter(row2[i]for i in A)==Counter(row2[i]for i in Y)
   assert Counter(col7[i]for i in A)==Counter(col7[i]for i in Y)
   assert projected((T-set(A))|set(Y))
   seen[key(A,Y)].add(phase)
 return seen
seen=sets()
assert len(seen)==339
assert all(len(p)==1 for p in seen.values())
cnt=Counter(next(iter(x))for x in seen.values())
assert cnt=={'4+4+4':167,'4+8':170,'6+6':2}
print('FF simple eligible cycles d=2,3,4,5,6:',*[len(groups[d])for d in range(2,7)])
print('FF distinct charge and new clipped rank-two candidates (12,4+8,6+6,4+4+4):',*[cnt[x]for x in ('12','4+8','6+6','4+4+4')])

def edgeword(index,s,p):
 raw=offers[index,s][0]
 norm=tuple((a//(Q**grade[index]))%p for a in raw)
 non=[j for j,v in enumerate(norm) if v]
 assert len(non)==1
 j=non[0]; out=0
 for k in range(3):
  b=(j>>(4-2*k))&3
  bits=((b>>1)&1,b&1)
  if s>>k&1:bits=bits[::-1]
  out|=bits[0]<<(2*k)|bits[1]<<(2*k+1)
 return out
for p,tab in ((2,row2),(7,col7)):
 for i in name:
  assert all(edgeword(i,s,p)==tab[i] for s in S)
def key(a,b):return tuple(sorted(a)),tuple(sorted(b))
oldrows={r:[] for r in range(64)}; newcols={c:[] for c in range(64)}
for i in T:oldrows[edgeword(i,1,2)].append(i)
for i in allow-T:newcols[edgeword(i,1,7)].append(i)
at={(edgeword(i,1,2),edgeword(i,1,7)):i for i in allow-T}
def row_anchored(d):
 found=set()
 def visit(start,r,old,new,rv,cv):
  for i in oldrows[r]:
   c=col7[i]
   if c in cv:continue
   if len(old)==d-1:
    j=at.get((start,c))
    if j is not None:found.add(key(old+[i],new+[j]))
   else:
    for j in newcols[c]:
     rr=row2[j]
     if rr>start and rr not in rv:visit(start,rr,old+[i],new+[j],rv|{rr},cv|{c})
 for r in oldrows:visit(r,r,[],[],{r},set())
 return found
alt={d:row_anchored(d) for d in range(2,7)}
for d in alt:
 assert alt[d]=={key(a,b)for a,b in enum(d)}

by={d:[(bits(a),bits(b),sum(grade[i]for i in b)-sum(grade[i]for i in a),pmask(a)^pmask(b),a,b)for a,b in sorted(x)]
    for d,x in alt.items()}
# Independent combination: unreduced loops on the already primitive-restricted shapes,
# not the primary complement-mask joins. Bits check edge-disjointness, not vertex-disjointness.
def alt_queue():
 for x in by[6]:yield '12',(x,)
 for x in by[2]:
  for y in by[4]:yield '4+8',(x,y)
 for x,y in combinations(by[3],2):yield '6+6',(x,y)
 for x,y,z in combinations(by[2],3):yield '4+4+4',(x,y,z)
alt_surv=set(); alt_phase=Counter()
for phase,args in alt_queue():
 if sum(x[2]for x in args)!=0:continue
 a=b=m=0
 for x,y,k,z,_,_ in args:
  if a&x or b&y:break
  a|=x; b|=y; m^=z
 else:
  if MASK0^m not in possible: continue
  A=sum((x[-2]for x in args),());Y=sum((x[-1]for x in args),())
  # Evaluate actual projected read, not only the packed mask; same literal stock.
  assert projected((T-set(A))|set(Y))
  alt_surv.add(key(A,Y));alt_phase[phase]+=1
assert alt_surv==set(seen) and alt_phase==cnt
print('FF second physical row anchor and unbucketed cover agree on all 339 candidates.')

def rank(vectors,p):
 piv={}
 for v in vectors:
  x=[a%p for a in v]
  for i,t in enumerate(x):
   if t:
    if i in piv:x[i:]=[(a-t*b)%p for a,b in zip(x[i:],piv[i])]
    else:
     m=pow(t,-1,p)
     piv[i]=[a*m%p for a in x[i:]]
     break
 return len(piv)

certs=[]; rem=[]; intact=[]; seats=Counter(); covered=Counter(); extra=Counter(); ranks=Counter()
for (removed,incoming),partition in sorted(seen.items()):
 B=(T-set(removed))|set(incoming)
 W=[]
 by=defaultdict(list)
 for i in sorted(B):by[edgeword(i,1,7)].append(i)
 assert len(by)==64
 for col,group in sorted(by.items()):
  assert len(group)==2
  for sheet in S:
   div=tuple(offers[i,sheet][2]for i in group)
   if all(a%7==0 for a in div):
    W.append((sheet,col,tuple(group),div));seats[sheet,col]+=1
 assert {x[0] for x in W}=={1,3}
 rr=tuple(rank([offers[i,s][1] for i in B],7) for s in S)
 ranks[rr]+=1
 if rr==(64,64):
  rem.append((removed,incoming))
  if all(rank([offers[i,s][1]for i in B],p)==64 for s in S for p in (2,2221,4409,4441,4801)): intact.append((removed,incoming))
  covered[tuple(sorted(B&BASE.keys()))]+=1
 if (1,62) not in [w[:2]for w in W] or (3,59) not in [w[:2]for w in W]:
  assert (3,58) in [w[:2]for w in W] and any(x[:2]in ((1,46),(1,63)) for x in W)
  extra[next(iter(partition))]+=1
 certs.append((removed,incoming,W))
assert len(rem)==17 and covered=={(310,436):8,(422,436):8,(439,446):1}
assert seats[1,62]==335 and seats[3,59]==335 and extra=={'4+8':2,'6+6':2}
assert Counter(len(W)for _,__,W in certs)=={2:183,3:156}
print('FF normalized mod-7 joint seats fail on both sheets in all 339; 335 have seats (1,62),(3,59), four have the alternate certificate.')
print('FF separate true triangular mod-7 pure span ranks:',sorted(ranks.items()))
assert len(intact)==14
print('FF 17 both-sheet pure spans full mod 7; 14 full separately at all six tested primes; mod-7-pass projected pairs:',sorted(covered.items()))
print('FF complete sorted seat-certificate SHA-256:',hashlib.sha256(json.dumps(certs,separators=(',',':')).encode()).hexdigest())

def val(x,p):
 n=0
 while x%p==0:x//=p;n+=1
 return n
def delta(i,s):
 raw,num,m=offers[i,s]
 return tuple(min(val(x,p) for x in num if x)-val(m,p) for p in (2,7))
localtable={
 'LL':((1,1),(0,0)),'HL':((0,0),(-1,1)),'LK':((0,0),(1,-1)),
 'HK':((-1,-1),(0,0)),'MH':((1,-1),(0,0)),'KH':((0,0),(-1,-1)),
 'MM':((0,0),(1,1)),'KM':((-1,1),(0,0))}
for w in localtable:
 for b in (0,1):
  y=lcl[w,b][1];k=sum(x in 'ML'for x in w)
  assert tuple(min(val(x,p)for x in y if x)+k-2 for p in (2,7))==localtable[w][b]
for i in name:
 a,b=delta(i,1),delta(i,3)
 assert a[0]%2==a[1]%2 and b[0]%2==b[1]%2 and (a[0]-b[0])%2==1
 for s in S:
  assert delta(i,s)==tuple(sum(localtable[name[i][2*j:2*j+2]][s>>j&1][k]for j in range(3))for k in range(2))
tab={i:(delta(i,1),delta(i,3))for i in sorted(BASE)}
assert tab=={310:((2,0),(3,1)),422:((2,0),(1,1)),436:((0,0),(1,1)),
             438:((1,1),(2,2)),439:((0,0),(1,1)),446:((0,2),(1,1)),
             502:((0,2),(1,3))}
preferred={i for i in name if any(delta(i,s)==(0,0)for s in S)}
assert len(preferred)==224 and T<=preferred
assert preferred&BASE.keys()=={436,439} and gcd(2,31087)==1
star=Counter(sum(i not in preferred for i in ((T-set(A))|set(B))) for A,B in seen)
assert star=={2:90,3:163,4:80,5:6}
print('FF independent zero-surplus parity: 512 names checked; only clipped 436 and 439 eligible; both prefer sheet 1.')
print('FF six-census names lacking a coherent zero seat:',sorted(star.items()))
