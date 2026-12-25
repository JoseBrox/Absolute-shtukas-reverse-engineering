#!/usr/bin/env python3
"""FJ exact original 512-name verification. Standard library; no solver."""
from fractions import Fraction as F
from collections import Counter
from itertools import combinations
from functools import lru_cache
from math import gcd,lcm,prod
import hashlib,sys,subprocess
ROOT=sys.argv[1] if len(sys.argv)>=2 else '.'
assert len(sys.argv)<=3 and (len(sys.argv)<3 or sys.argv[2]=='--dump-coefficients')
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
 # Explicit native physical transpose at each B bit, original tensor order.
 bit=(lambda c:c in 'MK') if p==2 else (lambda c:c in 'MH')
 by=0
 for j,w in enumerate(name[i]):
  a,b=w[::-1] if s>>j&1 else w
  by=4*by+2*bit(a)+bit(b)
 assert x==by
 return x
def detmod(rows,p):
 n=len(rows);D=1
 A=[[x%p for x in row] for row in rows]
 assert all(len(r)==n for r in A)
 for i in range(n):
  a=next((k for k in range(i,n) if A[k][i]),None)
  if a is None:return 0
  if a!=i:A[a],A[i]=A[i],A[a]; D=-D
  c=A[i][i];D=D*c%p; inv=pow(c,-1,p)
  tail=[x*inv%p for x in A[i][i:]]
  for j in range(i+1,n):
   z=A[j][i]
   if z:A[j][i:]=[(b-z*d)%p for b,d in zip(A[j][i:],tail)]
 return D%p
def crt(w):
 mod=prod(primes)
 return sum(a*(mod//p)*pow(mod//p,-1,p) for a,p in zip(w,primes))%mod

ROLES=('76627567527062455445544516011301756775623440347354465746765746573443312310514001706770673223622361236240205110511002130132130223372031232537706713011004522334253123322026011061100213015213044516612604044554150446521676577637756776340445547534465726765726377562756231756440574654404357765775677562614562405146574040021661644031732031205116011062022332133423347320011051765740573213322332203723106415011301150102263243322332267667763710041301321302237537266764150445544304257657766710011501544504455425544676677657','76547667547054456225544516011301766776643420347354455745765746673223312310514001706770673243542351436440206110611004130132130223374031234537706713011002622332263123322045011051100213016213022516514602042562150445541576677637766776320445547532255725765746377664756231756220574554404367765775677652514554405126674020041561544031734031206115011052022332133223327320011051756720573213344332203723105415011301160102263443324334257667763710041301321302237637466754150445622304257667765710011601544502265446644576677567','77636576645173455326523617001300557655734340246253356727755646663232212301514001607750773423624450237321305011610114030033121422464030244725506613011003722324464124243126101061001403116412143517604602044654071325731555575646775756330326727742475527777545366562555430775440572554404356766676677652602663417145563121021751543021532031207005110064124223034433427330110050757631764403443224203623106416010210151113352444324243276775554710121301240202235726457773161235643304275775667710010711634613266426632777576655')
OLD='76627367547052455446544516017361766476675423342554405146765773573243612310514001705210073273622332755240100110311061460132230223372331262667200710011004344334163723322310011001150110023426544515017534044564155726522526577637266776645445547502433713765726677667756731253445514654467357765776677662544554755146574646574001544062232031100146011001022332233123324020011031700213523213627332233123100420011002100454465213322332207001153710041301341352437667766754155445321334257657766715677661644504455225072676674657'
assert len(ROLES)==3 and all(len(a)==512 for a in ROLES) and len(OLD)==512
R=tuple(tuple(map(int,z)) for z in ROLES)
old=tuple(map(int,OLD))
blocks=[(0,1),(2,3,4),(5,6,7)]
bof={s:b for b,B in enumerate(blocks) for s in B}
fixed={438:0,436:1,439:1}
counts=[[sum(bof[old[i]]==a and bof[R[0][i]]==b for i in name) for b in range(3)] for a in range(3)]
assert counts==[[85,17,26],[21,147,24],[22,28,142]]
print('FJ original name moves from FI:',sum(counts[a][b] for a in range(3) for b in range(3) if a!=b),counts)
print('FJ literal original role SHA-256:',*(sha(z) for z in ROLES))

mat={};allcoeff={};mix=0
for B in blocks:
 I=[i for i in name if R[0][i] in B]
 assert all(I==[i for i in name if S[i] in B] for S in R)
 assert len(I)==64*len(B) and sum(grade[i] for i in I)==192*len(B)
 for k,p in enumerate(primes[:2]):
  assert all(delta(i,R[k][i],p)==0 for i in I)
  assert len({(R[k][i],seat(i,R[k][i],p)) for i in I})==len(I)
 for s in B:
  chosen=[i for i in I if R[2][i]==s]
  assert len(chosen)==64
  assert detmod([list(offer(i,s)[0]) for i in chosen],2221)!=0
 rows=[]
 for i in I:
  ch={s:offer(i,s)[2]*crt(tuple(int(S[i]==s) for S in R)) for s in B}
  for s,a in ch.items():
   m=offer(i,s)[2]
   while m%2==0:m//=2
   while m%7==0:m//=7
   assert m==1
  d=gcd(*ch.values());assert d and gcd(d,prod(primes))==1
  ch={s:a//d for s,a in ch.items()}
  assert gcd(*ch.values())==1
  if i in fixed:assert ch=={s:int(s==fixed[i]) for s in B}
  for s,a in ch.items():assert a%offer(i,s)[2]==0
  row=[x*ch[s] for s in B for x in offer(i,s)[1]]
  assert all(x.denominator==1 for x in row)
  rows.append([int(x) for x in row])
  allcoeff[i]=tuple(ch.get(s,0) for s in range(8))
  mix+=sum(bool(a) for a in ch.values())>1
 ds=[detmod(rows,p) for p in primes];assert all(ds)
 print('FJ actual relative graph rows=',len(rows),'K=',sum(grade[i] for i in I),'B=',B,'det at (2,7,2221)=',ds)
 mat[B]=(I,rows)
assert len(allcoeff)==512 and sum(map(len,[x[0] for x in mat.values()]))==512
print('FJ mixed original graph rows:',mix)
coeff='\n'.join(str(i)+':'+','.join(map(str,allcoeff[i])) for i in range(512))+'\n'
print('FJ all literal coefficients SHA-256:',sha(coeff))
active=[i for i in mat[(0,1)][0] if grade[i]>=5 and any(offer(i,s)[0][-1] for s in (0,1))]
assert active==[436,438,439]
def read(i,s):return Q**(grade[i]-5)*offer(i,s)[0][-1]
target=[gcd(*(offer(i,s)[2]*read(i,s) for i in active)) for s in (0,1)]
cv=[tuple(allcoeff[i][s]*read(i,s) for s in (0,1)) for i in active]
assert target==[14,1] and cv==[(0,2),(14,0),(0,-31087)]
assert gcd(*(a*d-b*c for (a,b),(c,d) in combinations(cv,2)))==prod(target)
print('FJ literal k>=5/all-M clipped active',active,'rows',cv,'independent axis gcds',target,'relative minor gcd=1.')
print('FJ three-prime uncut and integral clipped only; no all-prime or real assertion.')
if len(sys.argv)==3:sys.stdout.write(coeff)
