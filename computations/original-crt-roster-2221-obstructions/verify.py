#!/usr/bin/env python3
"""FI: independent integer certificates on the two frozen actual FH charts."""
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


COVER2221=(
 '1121211288181288222818122111122122121118228182222211282181221121212122122282111812112822112212221228811812221118821111222221',
 '404300033343400304400440333003030404433330400003340444330334400433304433300300430330040340034304404334433443300340443430433434040003044444384040033303044003443408333330440034404034440004330430',
 '757756566676755657755775666586565757756665755555675777765665755766657766675765765665575875567657657867566776675675776765766767575556577767677575566676577586776757867665885567557766775557665755',
 '00101001880801001118080810000110118110081100811011001010111100101010011111810100100010100001018000100101188001080811810101101',
 '444422233343432324422442333243232424433332432223342444432334422433324433322332432332242342234324424334443443322342443432233434242223244444334242233343244223443424234332322234224233422224332422',
 '757755566676757658755775668586565757756665755556675777765667755766667766658665865665575675567657857867766776655675776765766767575556577767677575566576577586776658867665855567557568775557667755',
)

DETS=(
 (2,'234244444344233424443324323423232233224343223223323322243443343233223234244344442222324444243332323444443244444444422323422332233233242323232323322332342244423322332234334324344432334244442224',1003,'ab3fb4e0014c781cceb41d578ab11f7386b4713925bdb7d10875ccc3701a253a'),
 (7,'234444444324433244443322323243434433424323223223323324223223323233223432242322424442324444243334323244443444444242442343222332233233224323434343322332322424443322332234332322344434332422224444',888,'8da29ea0e1e6e9906f7edc0a8d911f93b897141abd33f5e8cee2ed610abf8032'),
 (2221,'444422233343432324422442333243232424433332432223342444432334422433324433322332432332242342234324424334443443322342443432233434242223244444334242233343244223443424234332322234224233422224332422',908,'7fb7a4a17c0aeec971026b13e1ea2e0f66897db2a82edd2a6613d70b39989ba9'),
 (4409,'332334423242244432343423424342424243342433242432422233432324344343342233322223343422424244243443434242433323342424242423443332222433323344334233234334322222224343422443323442233424332344244222',919,'1eee249cfd9f6ef1a8c7eb535d158b40ea3dbcbfafd49fbdc74b33df7af68261'),
 (4441,'222333244344222344422342344223434233422443344442343422332243424333422344343442342234424243343424243333432444233233332232323344422342442432344224332224322443323224423423232443234242322334333222',871,'6b7845cc46cdb9e069abf691e81e41c726d4bc81919102810fcca84ca83e89f4'),
 (3,'442343444333233233423433423444244224232423442332222243342442433234223432233423243243224344324242232242434343343433443342434332422423433223244432324222324223223242244324324343223334243442343423',941,'92dfb7af6a2185e8baa71e7db8638dfdc76c48453004c50757ab7618fbd74684'),
 (11,'444242333334332242324223323333442423223222432422322343242443224343344342344342423423442423434224244324243323342433422334242423323423334342424244432423443442343224324342224234333222243424333233',874,'97c56c822fa8d4d9569567c99ce56ae707da31df9115ce47a4e190edf4336869'),
)

p=2221
assert all(p%d for d in range(2,48))
PA={1,2,5,6}
def code(i):
 return sum((W.index(w) not in PA)<<j for j,w in enumerate(name[i]))
def dims(P):
 # Type of the exclusive tensor positions (all other positions are shared rank-two).
 total=0
 for cut in range(8):
  total+=2**(3-cut.bit_count())*len({a&cut for a in P})
 return total

# Both true word-band hyperplanes after removing the literal site transpose at p.
assert beta['K'][1]%p==alpha['K'][1]
def flat(w):return tp(alpha[w[0]],alpha[w[1]])
ell=[(14,-4,-49,0),(0,-49,-4,14)]
aa=[flat(w)for j,w in enumerate(W)if j in PA]
bb=[flat(w)for j,w in enumerate(W)if j not in PA]
assert all(sum(a*b for a,b in zip(v,l))%p==0 for A,l in zip((aa,bb),ell)for v in A)
assert rank(aa,p)==rank(bb,p)==3 and rank(aa+bb,p)==4 and rank(ell,p)==2

def values(i,s):
 return offer(i,s)[1]
def raw(i,s):
 _,h,m=offer(i,s)
 return tuple(int(m*x)for x in h)
def pad(v,s,B):
 j=B.index(s)
 return (0,)*(64*j)+tuple(v)+(0,)*(64*(len(B)-1-j))
def row(i,B,ct):
 out=[c*x for s,c in zip(B,ct)for x in values(i,s)]
 assert all(x.denominator==1 for x in out)
 return tuple(map(int,out))
PATS=((1,2),(0,2,3,4,6),(5,6,7),(0,1),(),(5,6,7))
EXPECTED=((100,42,80,120,108),(173,57,171,192,190),(142,45,135,192,185),
          (85,36,69,128,112),(0,0,0,192,192),(147,45,135,192,180))
PART=(((1,2),(0,3,4),(5,6,7)),((0,1),(2,3,4),(5,6,7)))
JPOS=None
for j,(rt,Bs,C)in enumerate(zip((ROSTER0,ROSTER1),PART,({439:(8,7),446:(7,8)},{}))):
 a,b=tuple(tuple(map(int,x))for x in rt)
 baseline=cover(Bs,a,b,C)
 for k,B in enumerate(Bs):
  L=baseline[B];J=sorted(L);key=3*j+k
  same=sorted(scored&set(J))if not k else []
  fixed_rows=[row(i,B,L[i])for i in same]
  assert rank(fixed_rows,p)==len(fixed_rows)
  JF=sorted(set(J)-set(same))
  P=PATS[key];S=[i for i in JF if code(i)in P]
  assert all(code(i)in P for i in same)
  C0=[pad(raw(i,s),s,B)for i in S for s in B]
  reldim=rank(fixed_rows+C0,p)-len(fixed_rows)
  cap=dims(P)*len(B)-len(fixed_rows)
  assert cap==reldim
  span=rank(fixed_rows+[pad(raw(i,s),s,B)for i in JF for s in B],p)
  ceiling=reldim+len(JF)-len(S)+len(fixed_rows)
  opts={i:int(g)for i,g in zip(JF,COVER2221[key])if g!='8'}
  assert len(COVER2221[key])==len(JF) and all(t in B for t in opts.values())
  c=len(fixed_rows)+len(opts)
  assert rank(fixed_rows+[pad(raw(i,s),s,B)for i,s in opts.items()],p)==c
  assert c==ceiling
  assert (len(S),dims(P),reldim,span,c)==EXPECTED[key]
  # Exercise the actual integer CRT, not merely the mod-2221 pure lower selector:
  # raw target coordinates stay unchanged at 2 and 7 even when m is not a unit.
  lifted={}
  for i in J:
   if i in same:lifted[i]=L[i];continue
   zz=[]
   for ct,s in zip(L[i],B):
    m=offer(i,s)[2]
    q0,rem=divmod(ct,m);assert rem==0
    q1=q0+14*(((opts.get(i,-1)==s)-q0)*pow(14,-1,p)%p)
    zz.append(m*q1)
   assert any(zz)
   lifted[i]=tuple(zz)
  U=[row(i,B,lifted[i])for i in J]
  O=[row(i,B,L[i])for i in J]
  assert all((u-v)%14==0 for x,y in zip(U,O)for u,v in zip(x,y))
  assert tuple(rank(U,t)for t in (2,7,p))==(len(J),len(J),c)
  if not k:
   assert all(lifted[i]==L[i]for i in same)
   assert clipped(lifted,B)[1:3]==((1,1)if j==0 else (14,1),1)
  if (j,k)==(1,1):JPOS=J
  print('FI',j,B,'blocker / dimension / quotient / enlarged / sharp:',len(S),dims(P),reldim,span,c)

def det_bareiss(rows):
 a=[list(r)for r in rows];sign=1;prev=1
 n=len(a)
 for k in range(n-1):
  z=next((x for x in range(k,n)if a[x][k]),None)
  if z is None:return 0
  if z!=k:a[k],a[z]=a[z],a[k];sign=-sign
  h=a[k][k]
  for i in range(k+1,n):
   f=a[i][k]
   for j in range(k+1,n):
    x=a[i][j]*h-f*a[k][j]
    a[i][j],r=divmod(x,prev)
    assert r==0
   a[i][k]=0
  prev=h
 return sign*a[-1][-1]

B=(2,3,4);g=0;chain=[]
for t,S,nd,sha in DETS:
 assert len(S)==len(JPOS) and set(S)<=set('234')
 coef=1
 for b in B:
  V=[raw(i,b)for i,c in zip(JPOS,S)if int(c)==b]
  assert len(V)==64
  coef*=abs(det_bareiss(V))
 hx=hashlib.sha256(str(coef).encode()).hexdigest()
 assert len(str(coef))==nd and hx==sha and coef%t
 g=gcd(g,coef);chain.append(len(str(g)))
 print('FI actual relative determinant coefficient',t,nd,hx)
assert g==1
print('FI triple {2,3,4} exact successive gcd digit counts:',chain,'final gcd',g)
print('FI simultaneous ordinary all-prime completion on that precise triple only; both complete FH allocations fail at 2221.')
