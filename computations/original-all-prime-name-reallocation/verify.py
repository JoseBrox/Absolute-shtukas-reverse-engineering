#!/usr/bin/env python3
"""FL all-prime content of the exact FJ reallocation. Standard library, read-only."""
from fractions import Fraction as F
from collections import Counter
from itertools import combinations
from functools import lru_cache
from math import gcd,lcm,prod
import hashlib,sys,subprocess
ROOT=sys.argv[1] if len(sys.argv)>=2 else '.'
assert len(sys.argv)==2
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
print('FL exact frozen FJ 512-name allocation and full FJ coefficient digest; marks 436/438/439 unchanged.')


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

ranks5=[]
for B,I in IE.items():
 a=[[old[i][s]*x for s in B for x in offer(i,s)[1]] for i in I]
 assert all(x.denominator==1 for v in a for x in v)
 ranks5.append(rankmod([[int(x) for x in v] for v in a],5))
assert ranks5==[126,191,191]
print('FL unchanged former small FJ graph only, uncut relative ranks mod 5:',ranks5)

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

def coeff(B,I,S):
 assert len(S)==len(I) and set(S)==set(B)
 assert all(S[I.index(i)]==s for i,s in MARK.items() if i in I)
 sheet_det=[]
 for s in B:
  A=[pure(i,z) for i,z in zip(I,S) if z==s]
  assert len(A)==64 and all(len(v)==64 for v in A)
  sheet_det.append(bareiss(A))
 sign=(-1)**sum(a>b for a,b in combinations(S,2))
 return sign*prod(sheet_det)

def egcd(a,b):
 x,y=1,0
 z,w=0,1
 while b:
  q,r=divmod(a,b)
  a,b=b,r
  x,z=z,x-q*z
  y,w=w,y-q*w
 return (a,x,y) if a>=0 else (-a,-x,-y)

EXTRA = [["10100111000010100110001101011101100100011000100101011101001100010001000100110001110001101110011001110000111111101011001111110001","10100111001010100010001101011101010101011000100100011100100000110000000101110011110001101100011001110100111111101011001111110001","01001010000101101001001000111101010010110101011100011111101100001000000000111110011110110100100100001100111111001011011101110001"],["222244222223233322222222333223223332424322233334244232224224233243343322333324422422422223222333333334333333343344333333333334444444222444444222333444334344424444222444442223344444442444444444","222222222242233322322222333222223332232223323334424234422244332444334333434322222222222222223333433343333333343344434444443442244442232424422322333344323334443333444344344442444443344444444434"],["555766775555555557756666676676667777755565655555575756755566555755555555567655666677576667666677565566666555566667766677577777775776767776777755565665766767766676756567677755757776776777756656","777566675575755556776676656766667775577556676657555756575555755555755555766676667766666566567775677556655555556776666677776675677776566666666777666666777755577757577777777755557566557556765655"]]
DETS = [["f4f7c27a77cca54f35aaf65733cb3c4a4e3b0f016e11c13b512299ce7506a1d7","f7bd66d78c4b076e9de1a1c7c00a9885c488ed5f524c17bf83e8bbf9fd80f6fc","0d29a84536e1baeab872006f04eb5c235c9a06acb18644e5d5553388ca5cd883","31912015cff9a15927a7cf77680f8911e4db35cf7c0a07ac1f5e282c10c73e1f","0b61afd38fa2ad5ef7a70cd1d7a92266d39a797643c73fbb0738fbb6cedb1d24"],["d94e4fa6533c4dcb30aee1495e85cdcd4774b6a677d82fd798fd6f4dbeb9ad94","ca71be447be728e5817cad592e183a69d21cd4a9ba3443b97d6603c1b406e4a6","62a7e4d0d2ef37efd9a32ebed1e4094c8ac78e2b30c29067a5c4ff066403cf5d","b974e55ffda169c2df8bf1bb7d81cd0ec910a7806e8c7dc43076603609b03f8d","203cc7b9d60660399a5681c7113a2a350b15af75c8354a3d0d5f7eee98b05bb8"],["c946652a7da946d0a788f4bde28b19681bfba2cd5cb64ec263fd02d59b83edbc","44e3a4e08b6bc01e9901721e9a7a1055723cb2dae75ff9da1e144c9b8412f90c","ab00057eeb62a5f4d71b5f2fa3d0a9412dc0f0a876562dc13c55f1eadeabc269","ab8d5c100d24188db374e6368ab17d36286d4549451e33a68a16886c6ce2f9ac","e9f5827fbf779e928858d7d840ae6b86e296f687992360dfc8c23a73f0d5272e"]]
CHAINS=(
 (80587898640790233205238055,51525772634826985,10305154526965397,1),
 (15360422551693024314916527218412306028616831933611499243088763969436653625390625,
  11277634981117991483806202125754979661921198823800014488566376881,1),
 (37287208893569206700423105504050902035054513633437939453125,
  23109675808568386608963368729251497317,1))
for B,extra,hashes,chain in zip(BLOCKS,EXTRA,DETS,CHAINS):
 I=IE[B]
 seeds=list(dict.fromkeys(tuple(S[i] for i in I) for S in R))
 ss=seeds+[tuple(map(int,z)) for z in extra]
 ds=[coeff(B,I,S) for S in ss]
 assert len(ds)==5 and all(ds) and [sha(str(x)) for x in ds]==hashes
 assert tuple(gcd(*ds[:k]) for k in range(len(seeds),6))==chain
 g=0;z=[]
 for d in ds:
  g,a,b=egcd(g,d);z=[a*c for c in z]+[b]
 assert g==1 and sum(a*b for a,b in zip(z,ds))==1
 print('FL block',B,'signed exact coefficients digits',[len(str(abs(d))) for d in ds],
       'gcd from FJ seeds',chain)
 print('  signed determinant SHA-256:',*hashes)

I=IE[BLOCKS[0]]
active=[i for i in I if grade[i]>=5 and any(offer(i,s)[0][-1] for s in BLOCKS[0])]
assert active==sorted(MARK)
def read(i,s):
 return Q**(grade[i]-5)*offer(i,s)[0][-1]
clip=tuple(tuple(old[i][s]*read(i,s) for s in BLOCKS[0]) for i in active)
target=tuple(gcd(*(offer(i,s)[2]*read(i,s) for i in active)) for s in BLOCKS[0])
assert clip==((0,2),(14,0),(0,-31087)) and target==(14,1)
assert gcd(*(a*d-b*c for (a,b),(c,d) in combinations(clip,2)))==prod(target)
print('FL immutable q^5 clipped rows',clip,'independent axis gcds',target,'relative minor gcd 1.')
print('FL exact integer content one in all three blocks; no finite-prime inference.')
