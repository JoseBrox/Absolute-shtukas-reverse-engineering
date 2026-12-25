#!/usr/bin/env python3
"""Independent full finite certificates for the literal FH chart, no solver dependencies."""
from fractions import Fraction as F
from collections import Counter
from itertools import combinations
from functools import lru_cache
from math import gcd,lcm
import hashlib,sys,subprocess
ROOT=sys.argv[1] if len(sys.argv)==2 else '.'
REF='d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e'
Q=14
stock=subprocess.check_output(['git','-C',ROOT,'show',REF+':computations/three-original-pattern-blocks/verify.js'])
assert hashlib.sha256(stock).hexdigest()=='80571d6e80b3860f414114492dea08ca07c07ae821c02c2e1538416a657351e6'
W='LL HL LK HK MH KH MM KM'.split()
name={i:tuple(W[i>>k&7]for k in (0,3,6))for i in range(512)}
grade={i:sum(c in 'LM'for w in ww for c in w)for i,ww in name.items()}
assert sum(grade.values())==1536

# Stock AP26B generators, and reciprocal integer changes to the paired raw bases.
u=(14,4,49,14)
qa=[tuple(14 if j==i else 0 for j in range(4))for i in range(4)]
Pa=((14,0,0,0),(0,14,0,0),(0,0,14,0),(0,4,7,14))
Pb=((196,0,0,0),(56,2,0,0),(98,0,7,0),(0,0,0,14))
def add(*terms):return tuple(sum(a*v[j]for a,v in terms)for j in range(4))
assert Pa[3]==add((1,u),(-1,qa[0]),(-3,qa[2]))
assert u==add((1,Pa[3]),(1,qa[0]),(3,qa[2]))
assert add((14,qa[3]))==add((14,Pa[3]),(-4,qa[1]),(-7,qa[2]))
assert Pb[1]==add((4,u),(-1,qa[1]),(-14,qa[2]),(-4,qa[3]))
assert Pb[2]==add((7,u),(-2,qa[1]),(-24,qa[2]),(-7,qa[3]))
assert u==add((-4,Pb[0]),(2,Pb[1]),(7,Pb[2]),(1,Pb[3]))
assert qa[1]==add((7,Pb[1]),(-2,Pb[0])) and qa[2]==add((2,Pb[2]),(-1,Pb[0]))
assert all(__import__('math').prod(C[j][j]for j in range(4))==Q**4 for C in (Pa,Pb))

alpha={'L':(1,0),'M':(0,1),'H':(7,2),'K':(2,7)}
beta={**alpha,'K':(2,-31087)}
def tp(a,b):return tuple(x*y for x in a for y in b)
def solve(C,x):
 z=list(map(F,x));out=[F(0)]*4
 for j in range(3,-1,-1):
  a=z[j]/C[j][j];out[j]=a
  z=[b-a*c for b,c in zip(z,C[j])]
 assert not any(z)
 return tuple(out)
local={}
for b in (0,1):
 for w in W:
  x,y=w[::-1]if b else w
  v=tp(alpha[x],beta[y])
  local[b,w]=(v,solve((Pa,Pb)[b],v))
@lru_cache(None)
def offer(i,s):
 norm=(1,);rel=(F(Q**grade[i]),)
 for j,w in enumerate(name[i]):
  v,h=local[s>>j&1,w];norm=tp(norm,v);rel=tp(rel,h)
 m=lcm(*(x.denominator for x in rel))
 return norm,rel,m
def vp(p,x):
 assert x
 num,den=abs(x.numerator),x.denominator
 v=0
 while num%p==0:num//=p;v+=1
 while den%p==0:den//=p;v-=1
 return v
def delta(i,s,p):return min(vp(p,x)for x in offer(i,s)[1] if x)
def seat(i,s,p):
 x,=[j for j,a in enumerate(offer(i,s)[0])if a%p]
 return x
def rank(rows,p):
 piv={}
 for row in rows:
  r=[x%p for x in row]
  for j,a in enumerate(r):
   if not a:continue
   if j in piv:r[j:]=[(b-a*c)%p for b,c in zip(r[j:],piv[j])]
   else:
    ai=pow(a,-1,p)
    piv[j]=[ai*b%p for b in r[j:]]
    break
 return len(piv)

scored={i for i in name if grade[i]>=5 and offer(i,0)[0][-1]}
special=(0,1,2,4)
expected={438:((0,),(0,))}
for j,(mh,km) in enumerate(((436,439),(422,446),(310,502))):
 expected[mh]=((1<<j,),(1,2,4))
 expected[km]=((1,2,4),(1<<j,))
assert scored==set(expected)
for i in scored:
 assert tuple(tuple(s for s in range(8)if not delta(i,s,p))for p in (2,7))==expected[i]
 for s in range(8):
  if s.bit_count()>=2:assert offer(i,s)[2]==1
print('FH literal seven scored names: exact full 8-sheet zero tables and actual raw multipliers.')

def pure_read(i,s):
 return Q**(grade[i]-5)*offer(i,s)[0][-1]
def clipped(rows,B):
 allowed=sorted(scored&set(rows));S=tuple(B)
 m=tuple(gcd(*(offer(i,s)[2]*pure_read(i,s)for i in allowed))for s in S)
 cols=[tuple(rows[i][j]*pure_read(i,s)for j,s in enumerate(S))for i in allowed]
 if not all(m):return allowed,m,0,cols
 assert all(not x%m[j] for v in cols for j,x in enumerate(v))
 raw=gcd(*(a*d-b*c for (a,b),(c,d)in combinations(cols,2)))
 assert raw%(m[0]*m[1])==0
 return allowed,m,raw//(m[0]*m[1]),cols
def cover(Bs,role2,role7,custom):
 assert set(map(len,Bs))=={2,3} and sorted(s for B in Bs for s in B)==list(range(8))
 assert len(role2)==len(role7)==512
 joint={}
 for B in Bs:
  domain=[i for i,a in enumerate(role2)if a in B]
  assert domain==[i for i,a in enumerate(role7)if a in B]
  assert len(domain)==64*len(B) and sum(grade[i]for i in domain)==192*len(B)
  data={}; rawrows=[]; ambient={p:[] for p in (2,7)}
  for i in domain:
   a,b=role2[i],role7[i]
   assert delta(i,a,2)==delta(i,b,7)==0
   A=[]
   for s in B:
    m=offer(i,s)[2]
    want=(s==a,s==b)
    c=0 if not any(want) else next(m*t for t in range(1,15) if (m*t%2,m*t%7)==want)
    A.append(c)
   A=tuple(custom.get(i,A))
   assert len(A)==len(B)
   assert all((c%2,c%7)==(s==a,s==b)for s,c in zip(B,A))
   data[i]=A
   row=[]
   for s,c in zip(B,A):
    v,h,m=offer(i,s)
    assert c%m==0
    z=[c*x for x in h]
    assert all(x.denominator==1 for x in z)
    row.extend(int(x)for x in z)
   rawrows.append(row)
   for p,pivot in ((2,a),(7,b)):
    coords=[(s,j)for s,c in zip(B,A) for j,x in enumerate(offer(i,s)[0])if c*x%p]
    assert coords==[(pivot,seat(i,pivot,p))]
    ambient[p].extend(coords)
  tgt={(s,j)for s in B for j in range(64)}
  assert all(len(set(A))==len(A)==len(tgt) and set(A)==tgt for A in ambient.values())
  assert all(rank(rawrows,p)==len(domain)for p in (2,7))
  joint[B]=data
 assert set().union(*(set(z)for z in joint.values()))==set(name)
 return joint

ROSTER0=(
 (
  '7662766754435445544654467601700276627367544052255446544676077357'
  '3270322310511001135716570223321331756140203140311352100202136213'
  '3720312026312667130213015713022337233226260110041302100252133246'
  '1564703104755445024654464657765710677637544554150446541576577637'
  '7664736252755443574654461657765776677667544554455440544570621302'
  '3123627040011051430213010213022331233223200110011357766162130273'
  '3220372310311601130115020443321332263120100775671301100202253213'
  '7664256754750445572504452667766776312034544564155446574676374657'
 ),
 (
  '7662756754406445544554467631700175627367544052255446544576377367'
  '3273012310521301106715673123322001766243130140321052100132206123'
  '3720312315022657130110026723321337233226150110341001100162230146'
  '2654703204766445014554464567765723677637544554163445542576677507'
  '7664706252766440574554462567765775677667644554465443544573511001'
  '3223527340322351400110010123321002233220230110021067766152103173'
  '3223372310012501100115013443321331263220200775671002130132163223'
  '7664266754760445571534451567766775311304644554265446574576374567'
 ),
)
ROSTER1=(
 (
  '7662736754705245544654451601736176647667542334255440514676577357'
  '3243612310514001705210073273622332755240100110311061460132230223'
  '3723312626672007100110043443341637233223100110011501100234265445'
  '1501753404456415572652252657763726677664544554750243371376572667'
  '7667756731253445514654467357765776677662544554755146574646574001'
  '5440622320311001460110010223322331233240200110317002135232136273'
  '3223312310042001100210045446521332233220700115371004130134135243'
  '7667766754155445321334257657766715677661644504455225072676674657'
 ),
 (
  '7662736754706445544554461601735176627667644332455440514576577367'
  '3223612310512001705410073473544334755240100110311051250132230223'
  '3723312545672007100110023223321637233223100110011501100432255426'
  '1601753202466215674554462567763726677664644554760243371376574567'
  '7667766731253245514554457367766775677664644554755146574526574001'
  '5240542340311001250110010223322331233220400110317002135434135473'
  '3223312310022001100410025446541332233220700116371004130132136223'
  '7667756754165445341332467567766715677661522502265446074576674567'
 ),
)

for j,(Bs,expected_m,active,custom) in enumerate((
 (((1,2),(0,3,4),(5,6,7)),(1,1),[422,436,439,446],{439:(8,7),446:(7,8)}),
 (((0,1),(2,3,4),(5,6,7)),(14,1),[436,438,439],{})
)):
 roles=(ROSTER0,ROSTER1)[j]
 roles=tuple(tuple(map(int,z))for z in roles)
 witness=cover(Bs,*roles,custom)
 acts,m,index,cols=clipped(witness[Bs[0]],Bs[0])
 assert (acts,m,index)==(active,expected_m,1)
 if j==0:assert cols==[(0,2),(2,0),(-248696,49),(49,-248696)]
 if j==1:assert cols==[(0,2),(14,0),(0,-31087)]
 digest=hashlib.sha256(str(sorted((B,sorted(A.items()))for B,A in witness.items())).encode()).hexdigest()
 print('FH complete CRT',Bs,'actual relative ranks at 2,7: 128,192,192')
 print('FH CRT exact ordinary clipped',acts,'coefficients in q^5 units',cols,'target axis factors',m)
 print('FH all 512 integer graph coefficients SHA-256:',digest)

# Independently verify the simple common complete allocation that certifies all six positives.
fixed={i:sum((w in ('LL','HK','MH','KM'))<<j for j,w in enumerate(ww)) for i,ww in name.items()}
for s in range(8):
 J=[i for i,z in fixed.items()if z==s]
 assert len(J)==64 and sum(grade[i]for i in J)==192
 assert all(offer(i,s)[2]==1 for i in J)
 for p in (2,7):
  assert len({seat(i,s,p)for i in J})==64
  assert rank([[int(x)for x in offer(i,s)[1]]for i in J],p)==64
non=Counter()
for B in combinations(range(8),2):
  eligible={i for i in scored if all(set(B)&set(Z)for Z in expected[i])}
  n=sum(s in special for s in B)
  if n==2:
   rows={i:tuple(int(s==z)for s in B)for i,z in fixed.items()if z in B}
   acts,m,index,cols=clipped(rows,B)
   assert (set(acts),m,index)==(eligible,(14,1)if 0 in B else (1,1),1)
  elif n==0:
   assert not eligible
   non['zero']+=1
  elif 0 in B:
   assert eligible=={438}
   non['one']+=1
  else:
   assert len(eligible)==2 and len(eligible&{436,422,310})==1 and len(eligible&{439,446,502})==1
   for i in eligible:
    assert all(offer(i,s)[2]==1 for s in B)
    assert all(pure_read(i,s)%2==(i in {439,446,502}) for s in B)
   non['parity']+=1
assert non=={'zero':6,'one':4,'parity':12}
print('FH all 28 observed pairs: 6 exact by one Cartesian pure allocation; 6 zero, 4 one-line, 12 parity obstructions.')
