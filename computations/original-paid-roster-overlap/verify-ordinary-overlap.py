#!/usr/bin/env python3
"""FO ordinary overlap bound on the two original paid name rosters."""
from fractions import Fraction as F
from collections import Counter
from itertools import combinations
from functools import lru_cache
from math import gcd,lcm,prod
import hashlib,sys,subprocess
ROOT=sys.argv[1] if len(sys.argv)>=2 else '.'
assert len(sys.argv)==3
if hasattr(sys, 'set_int_max_str_digits'):
 sys.set_int_max_str_digits(0)
REF='d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e'
Q=14; primes=(2,7,2221)
def sha(x):return hashlib.sha256(x if isinstance(x,bytes) else x.encode()).hexdigest()
stock=subprocess.check_output(['git','-C',ROOT,'show',REF+':computations/three-original-pattern-blocks/verify.js'])
assert sha(stock)=='80571d6e80b3860f414114492dea08ca07c07ae821c02c2e1538416a657351e6'
assert b'const W=["LL","HL","LK","HK","MH","KH","MM","KM"]' in stock
assert b'words=N(512).map(n=>[n&7,(n>>3)&7,n>>6])' in stock
assert b's?tp(L(b,0),L(a,1)):tp(L(a,0),L(b,1))' in stock
W='LL HL LK HK MH KH MM KM'.split()
name={i:tuple(W[i>>k&7]for k in (0,3,6))for i in range(512)}
grade={i:sum(c in 'LM'for w in ww for c in w)for i,ww in name.items()}
assert sum(grade.values())==1536

# Ordinary integer changes between actual raw generators and the sheet bases.
extra=(14,4,49,14)
qa=[tuple(14 if j==i else 0 for j in range(4))for i in range(4)]
Pa=((14,0,0,0),(0,14,0,0),(0,0,14,0),(0,4,7,14))
Pb=((196,0,0,0),(56,2,0,0),(98,0,7,0),(0,0,0,14))
def add(*terms):return tuple(sum(a*v[j]for a,v in terms)for j in range(4))
assert Pa[3]==add((1,extra),(-1,qa[0]),(-3,qa[2]))
assert extra==add((1,Pa[3]),(1,qa[0]),(3,qa[2]))
assert add((14,qa[3]))==add((14,Pa[3]),(-4,qa[1]),(-7,qa[2]))
assert Pb[1]==add((4,extra),(-1,qa[1]),(-14,qa[2]),(-4,qa[3]))
assert Pb[2]==add((7,extra),(-2,qa[1]),(-24,qa[2]),(-7,qa[3]))
assert extra==add((-4,Pb[0]),(2,Pb[1]),(7,Pb[2]),(1,Pb[3]))
assert qa[1]==add((7,Pb[1]),(-2,Pb[0])) and qa[2]==add((2,Pb[2]),(-1,Pb[0]))
assert all(prod(C[j][j]for j in range(4))==Q**4 for C in (Pa,Pb))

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
  h=solve((Pa,Pb)[b],v)
  a,c,d,e=v
  stocknum=(14*a,14*c-4*e,14*d-7*e,14*e) if b==0 else (a-28*c-14*d,98*c,28*d,14*e)
  assert tuple(q*Q**2 for q in h)==stocknum
  local[b,w]=(v,h)
@lru_cache(None)
def offer(i,s):
 norm=(1,);rel=(F(Q**grade[i]),)
 for j,w in enumerate(name[i]):
  v,h=local[s>>j&1,w];norm=tp(norm,v);rel=tp(rel,h)
 m=lcm(*(x.denominator for x in rel))
 return norm,rel,m
def crt(w):
 mod=prod(primes)
 return sum(a*(mod//p)*pow(mod//p,-1,p) for a,p in zip(w,primes))%mod

ROLES=('76627567527062455445544516011301756775623440347354465746765746573443312310514001706770673223622361236240205110511002130132130223372031232537706713011004522334253123322026011061100213015213044516612604044554150446521676577637756776340445547534465726765726377562756231756440574654404357765775677562614562405146574040021661644031732031205116011062022332133423347320011051765740573213322332203723106415011301150102263243322332267667763710041301321302237537266764150445544304257657766710011501544504455425544676677657','76547667547054456225544516011301766776643420347354455745765746673223312310514001706770673243542351436440206110611004130132130223374031234537706713011002622332263123322045011051100213016213022516514602042562150445541576677637766776320445547532255725765746377664756231756220574554404367765775677652514554405126674020041561544031734031206115011052022332133223327320011051756720573213344332203723105415011301160102263443324334257667763710041301321302237637466754150445622304257667765710011601544502265446644576677567','77636576645173455326523617001300557655734340246253356727755646663232212301514001607750773423624450237321305011610114030033121422464030244725506613011003722324464124243126101061001403116412143517604602044654071325731555575646775756330326727742475527777545366562555430775440572554404356766676677652602663417145563121021751543021532031207005110064124223034433427330110050757631764403443224203623106416010210151113352444324243276775554710121301240202235726457773161235643304275775667710010711634613266426632777576655')

assert len(ROLES)==3 and all(len(z)==512 for z in ROLES)
assert tuple(map(sha,ROLES))==(
 '03434502c3f1438bf552ee2be4ecf42ce5b6f86e71783bc220c85f45e1136f30',
 'c41649203df23d059c85c4bff1281b423e66c37bbc79236fd0f05f4a716b67cc',
 '2fa1feaf0368efc9ca867f30fdb666e7ea899797d0645cc143689755f72f32a7')
R=tuple(tuple(map(int,z)) for z in ROLES)
BLOCKS=((0,1),(2,3,4),(5,6,7))
OWN={s:B for B in BLOCKS for s in B}
MARK={436:1,438:0,439:1}
IE={B:[i for i in name if OWN[R[0][i]]==B] for B in BLOCKS}
assert all(OWN[R[0][i]]==OWN[R[1][i]]==OWN[R[2][i]] for i in name)
assert sorted(i for I in IE.values() for i in I)==list(range(512))

# Reconstruct the frozen FJ coefficients to pin its allocation and all marked
# physical integer rows. We do not use that mixed graph as an all-prime witness.
old={}
for B,I in IE.items():
 assert len(I)==64*len(B) and sum(grade[i] for i in I)==192*len(B)
 for i in I:
  a={s:offer(i,s)[2]*crt(tuple(int(S[i]==s) for S in R)) for s in B}
  d=gcd(*a.values())
  assert d>0 and gcd(d,prod(primes))==1
  a={s:x//d for s,x in a.items()}
  assert all(x%offer(i,s)[2]==0 for s,x in a.items())
  old[i]=tuple(a.get(s,0) for s in range(8))
literal='\n'.join(str(i)+':'+','.join(map(str,old[i])) for i in range(512))+'\n'
assert sha(literal)=='ce8ed15a8c57fc73c51d67399c4f5d02d8f1f291ac40d08a01e54f1c4f17db27'
assert all(old[i]==tuple(int(s==d) for s in range(8)) for i,d in MARK.items())
assert all(offer(i,s)[2]==1 for i,s in MARK.items())



def rankmod(a,p):
 a=[[x%p for x in v] for v in a]
 m=len(a);i=0
 for j in range(len(a[0])):
  z=next((k for k in range(i,m) if a[k][j]),None)
  if z is None:continue
  a[i],a[z]=a[z],a[i]
  pivot=pow(a[i][j],-1,p)
  for k in range(i+1,m):
   x=a[k][j]*pivot%p
   if x:a[k][j:]=[(b-x*c)%p for b,c in zip(a[k][j:],a[i][j:])]
  i+=1
  if i==m:break
 return i


import json
from collections import Counter
old_stock=json.loads(stock.decode().split('const P = ',1)[1].split(';\n\nfunction verifyPaid',1)[0])
OB={}
for D in old_stock:
 for i,j in enumerate(D['pay']):
  if j!='.':
   assert i not in OB
   assert int(j) in D['B']
   OB[i]=tuple(D['B'])
assert len(OB)==512
oldB=tuple(tuple(D['B']) for D in old_stock)
D={i:tuple(s for s in OWN[R[0][i]] if s in OB[i]) for i in name}
def val(x,p):
 n,d=abs(x.numerator),x.denominator;k=0
 while n%p==0:n//=p;k+=1
 while d%p==0:d//=p;k-=1
 return k
def delta(i,s,p):
 return min(val(x,p) for x in offer(i,s)[1] if x)
def seat(i,s,p):
 a,=[j for j,x in enumerate(offer(i,s)[0])if x%p]
 return a
al={(i,p):tuple(s for s in OWN[R[0][i]] if delta(i,s,p)==0 and (i not in MARK or s==MARK[i])) for i in name for p in (2,7)}

import itertools as it
def word(i):
 return name[i]
rname=dict(zip(W,[0,0,2,2,1,1,3,3]));cname=dict(zip(W,[0,1,0,1,3,2,3,2]))
def gs(i):
 return sum((rname[w]&1)<<j for j,w in enumerate(name[i]))
def qseat(i,p):
 g=rname if p==2 else cname
 return sum(g[w]<<(2*j)for j,w in enumerate(name[i]))
def pot(I,p,B):
 out={}
 for i in I:out.setdefault(qseat(i,p),[]).append(i)
 return [[tuple(zip(J,S))for S in it.permutations(B)if all(s in al[i,p]for i,s in zip(J,S))]for J in out.values()]
def variants(I,p,B,additional=frozenset()):
 idx={i:j for j,i in enumerate(I)}
 raw=pot(I,p,B)
 G={}
 for ss in it.product(*raw):
  assignments=dict(x for S in ss for x in S)
  mm=sum(1<<idx[i]for i,s in assignments.items()if s not in D[i] and i not in additional)
  if mm not in G:G[mm]=assignments
 return G
def bareiss(a):
 a=[v[:] for v in a]; n=len(a); d=sign=1
 assert n>0 and all(len(v)==n for v in a)
 for k in range(n-1):
  z=next((i for i in range(k,n) if a[i][k]),None)
  if z is None:return 0
  if z!=k:a[k],a[z]=a[z],a[k];sign=-sign
  t=a[k];pivot=t[k]
  for i in range(k+1,n):
   u=a[i];b=u[k]
   for j in range(k+1,n):
    if not(u[j] or b and t[j]):continue
    q,r=divmod(pivot*u[j]-b*t[j],d)
    assert r==0
    u[j]=q
   u[k]=0
  d=pivot
 return sign*a[-1][-1]

def pure(i,s):
 _,v,m=offer(i,s)
 out=[m*x for x in v]
 assert all(x.denominator==1 for x in out)
 return [int(x) for x in out]


from pathlib import Path
FM=Path(sys.argv[2]).read_bytes() if sys.argv[2]!='-' else sys.stdin.buffer.read()
assert len(FM)==15115 and sha(FM)=='ef16d32ed4aff7b7bc73b7025740701ad1e3395364fa4f26c955ef629ab123c4'
FM2={}
for i,line in enumerate(FM.decode().splitlines()):
 z,aa=line.split(':')
 assert i==int(z)
 FM2[i]=tuple(map(int,aa.split(',')))
 assert len(FM2[i])==8 and gcd(*FM2[i])==1
 assert all(not x or s in OWN[R[0][i]]for s,x in enumerate(FM2[i]))
assert len(FM2)==512
assert all(FM2[i]==tuple(int(s==d)for s in range(8))for i,d in MARK.items())
tables=[[sum(OB[i]==o and OWN[R[0][i]]==b for i in name)for o in oldB]for b in BLOCKS]
assert tables==[[54,13,61],[57,67,68],[17,112,63]]
counts=tuple(sum(any(FM2[i][s]for s in B if s not in D[i])for i in IE[B]) for B in BLOCKS)
assert counts==(75,147,103)
assert all(d in D[i] for i,d in MARK.items())
print('FO exact old and new paid allocation table (new x old)',tables,'fixed rows stay in overlap.')
print('FO actual paid FM outside-address counts',counts,'total',sum(counts))

# Check the actual complete residue chamber decompositions on the native tensors.
for B in BLOCKS:
 for i in IE[B]:
  for s in B:
   for p in (2,7):
    n=seat(i,s,p)
    rr=0
    for j in range(3):
     t=n>>(4-2*j)&3
     if s>>j&1:t=(0,2,1,3)[t]
     t=(0,2,1,3)[t]   # legal little-endian first letter index
     rr|=t<<(2*j)
    assert rr==qseat(i,p)
assert tuple(sum(not D[i]for i in IE[B])for B in BLOCKS)==(13,0,17)
for B,p in it.product(BLOCKS,(2,7)):
 for g in range(8):
  I=[i for i in IE[B] if gs(i)==g]
  assert len(I)==8*len(B)
  a=Counter(qseat(i,p) for i in I)
  assert len(a)==8 and set(a.values())=={len(B)}
  assert all(pot(I,p,B))
total=[]
for B in BLOCKS:
 mins=[];uniq=[];forced=0
 for g in range(8):
  I=[i for i in IE[B] if gs(i)==g]
  A,P=(variants(I,p,B)for p in (2,7))
  U=set(a|b for a in A for b in P)
  m=min(x.bit_count()for x in U)
  mins.append(m);uniq.append(sum(x.bit_count()==m for x in U))
  intersection=(1<<len(I))-1
  for x in U:intersection&=x
  forced+=intersection.bit_count()
 total.append((sum(mins),forced,prod(uniq)))
 print('FO block',B,'eight exact joint two-prime minima',mins,
       'mandatory rows',forced,'minimum-mask count',prod(uniq))
assert total==[(33,33,1),(44,39,32),(42,42,1)]
print('FO opposite two-prime seat witness lower',sum(t[0]for t in total))

CERT=[{"B":[0,1],"M":[11,26,28,30,31,43,69,73,81,103,108,109,111,116,122,131,133,149,170,171,175,183,198,206,208,214,232,265,279,303,313,314,319,336,341,365,373,396,398,403,407,408,442,468,481,482,487],"selectors":["01011010110100100100110110010110010101100100110110010110110010101001010001101010110110010011010101010110110101001011010010011010","11011001011100110100101010000110100101110101010010010010110001100011110101001010100111010011111101001110010111001010010010011000","11110010010100100110110110010100100101100100010110010110111010011001110001001010100110010011010101001110110101001011010111011000","11110100010100100100100110010110010101100101010110010110111011000011010001101010100110010011010101010110110011001011010111011000"],"details":[[2,"f4f7c27a77cca54f35aaf65733cb3c4a4e3b0f016e11c13b512299ce7506a1d7"],[2221,"0181ec0801763f7dc56149dfa4bb4e1c803611413f3ab057aa267c62eeeead28"],[3,"47bdb8c79583a0fe4721f173eeffaf467ded85055b7f1fd5b6172f7bf773dce9"],[11,"fa692080d8eecb172a9915eea4177088ff540a1789507ec45b775bd366d3e6a3"]]},{"B":[2,3,4],"M":[13,17,21,29,41,42,44,45,47,54,64,65,67,68,88,90,93,94,99,115,117,128,130,135,136,157,158,160,165,179,187,190,196,199,201,202,205,210,222,231,246,254,263,269,295,298,312,315,324,343,345,352,353,354,359,372,377,380,382,388,390,409,412,414,417,419,437,440,441,445,465,466,490,493,497,502],"selectors":["444444443434234344443223323232232234322223323223323232332223324323322243432224444444334444322443443424444324444442223343222233233423323243233223322323432234233223322323323223324444432444444444","444424443432434344443223323232232434322243323223323234332223322323322223432242444444334444322443423224444344444424223343242233233223323223233223322323432234433423322323323223324444432444444444","443424344433342244344324223222433434422244323223243243332223334223342243422332322424433444322342443324444322444422222343244233234433322233434233322433433224433322322322443423324443232443342442","442444244432423344343223423222233334222243323223323232332223323323342223422232234444233444322444423324444323444424224343234233234443324243432243322333434244433424322323323223324442232444343444","444444242432233244242423323232234334222233323223323242332223324223332243422332243434232444322344443424444344444444224343244233233243324243434243322333432234333224322324343223324442332443242443"],"details":[[2,"2f74064301aa752fb12ebb0610161c78a6c60a440ce1cb5243b8ae7b1deef402"],[7,"97ed5779a036c04c2863714b23037359aeb165ebb44886541a008f48fa116c83"],[2221,"58655a7c3a25a75a8263672316c6028381e5c226d0ba5d48471d4dba008dcfb8"],[3,"2ff4dd910eeb7d6fabd56709f298e0e056af26f7f5d093e2ed563b95be862df6"],[11,"0d560d9f066fcfe5dbd659eb12ad723a9bd927248fa1e7e4fff443a2c4a0ccce"]]},{"B":[5,6,7],"M":[5,10,12,19,25,32,35,36,53,59,61,74,86,87,92,106,110,129,140,142,152,159,169,194,223,236,238,243,247,250,255,267,268,273,283,287,289,304,317,342,358,366,369,370,371,375,389,405,424,425,426,431,448,456,474,475,508],"selectors":["756756767655555675677567555757667667576776766655757767555655665565556766776776677556755576766767756756756575567765775677566565557656756675766767765556756775775766765555766776676655555576677667","765756757556556575677657566757657567575776755556767767665566665565556766776775677655756675766767765756755675567766775677655555667565755575756757755665766776776756755566766776676555566576677667","766776765755756755665567556657556767576777665556757567776665676655565755776576577667557577767756756755777565556756677677656667557755755655776656666556677775556756776565767576675666666575576657","765776756655555755656567666657667767776775755557567677576566565555555755776675677656756677766767765766766555566766776677555566557756765776775755765765566775776756776665765775675555665575676667","755766757755655775676567666657666757776775755556567677557566665655565755776675677656556677766757765766766555566766776677555567557756765776775755766565566775776756776665766775675555655575576667","766776767656756676567557555767567567676777666576757667666555665555555755775676577667766576767765755765767666557755776577665666557755755675777755755555766775675755756656765576676665666676575557"],"details":[[2,"b0248c393c211cb2f1a4a8c7804585b6d1c5b89db7a41dc52daf22729b36a6b0"],[7,"96511cee9c7f0916e678199545afc43a24cf0b8d9971f91a6a08799959a40584"],[2221,"5dc240fa2df4d494e1d0bd4e39478b033e230704c5088d75b20837c9e3f08194"],[3,"4eb25703b02d07775edeedda1cd39c4f226fa44b09842129fde246353e8f020e"],[5,"42b93f9e6b2c723a690765c5e9ef9d9666042edf3920ceb10cacc2a6f9b7f104"],[11,"4487b2526f386a8515f8101ed1fc7ad1db3aa9990cb223b829550db29566bb2d"]]}]
assert [tuple(z['B']) for z in CERT]==list(BLOCKS)
all_sizes=[]
for z in CERT:
 B=tuple(z['B']);I=IE[B];J=set(I)
 M=set(z['M'])
 assert len(M)==len(z['M']) and M<=J and not M&set(MARK)
 assert all(D[i] or i in M for i in I)
 ds=[]
 for (p,h),role in zip(z['details'],z['selectors']):
  S=list(map(int,role))
  assert len(S)==len(I) and len(set(S))==len(B) and set(S)==set(B)
  assert all(sel in D[i]or i in M for i,sel in zip(I,S))
  assert all(s==MARK[i] for i,s in zip(I,S) if i in MARK)
  blocks=[]
  for s in B:
   V=[pure(i,s)for i,sel in zip(I,S)if sel==s]
   assert len(V)==64
   blocks.append(bareiss(V))
  sign=(-1)**sum(a>b for a,b in it.combinations(S,2))
  d=sign*prod(blocks)
  assert d%p and sha(str(d))==h
  ds.append(d)
 assert len(ds)==len(z['selectors'])==len(z['details'])
 assert len(set(z['selectors']))==len(ds)
 assert gcd(*ds)==1
 all_sizes.append(len(M))
 print('FO ordinary support block',B,'outside permissions',len(M),'signed coefficients digits',[len(str(abs(d))) for d in ds])
 print('  literal coefficient SHA-256:',*(h for _,h in z['details']))
 chain=[gcd(*ds[:k])for k in range(1,len(ds)+1)]
 assert chain[-1]==1
 print('  successive exact gcd digits:',[len(str(x))for x in chain],'final',chain[-1])
 print('  GCD-chain SHA-256:',sha(','.join(map(str,chain))))
assert all_sizes==[47,76,57]
print('FO exact ordinary support upper',sum(all_sizes),'all blocks determinant content one; not a new real-price claim.')
I=IE[BLOCKS[0]]
active=[i for i in I if grade[i]>=5 and any(offer(i,s)[0][-1] for s in BLOCKS[0])]
read=lambda i,s:Q0**(grade[i]-5)*offer(i,s)[0][-1]
Q0=14
clip=tuple(tuple(int(MARK[i]==s)*read(i,s)for s in BLOCKS[0])for i in active)
target=tuple(gcd(*(offer(i,s)[2]*read(i,s)for i in active))for s in BLOCKS[0])
assert active==sorted(MARK) and clip==((0,2),(14,0),(0,-31087)) and target==(14,1)
assert gcd(*(a*d-b*c for (a,b),(c,d) in it.combinations(clip,2)))==prod(target)
print('FO actual frozen integral clip',clip,'own axis factors',target,'relative minor gcd=1.')
