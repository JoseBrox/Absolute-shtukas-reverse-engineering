#!/usr/bin/env python3
"""FL: fixed original marked block's all-prime ordinary content-one certificate."""
from fractions import Fraction
from itertools import combinations
from functools import lru_cache
from math import gcd,lcm
from pathlib import Path
import hashlib,sys,subprocess
assert len(sys.argv)==3
ROOT,INPUT=sys.argv[1:]
REV='d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e'
Q=14
def sha(x):return hashlib.sha256(x).hexdigest()
stock=subprocess.check_output(['git','-C',ROOT,'show',REV+':computations/three-original-pattern-blocks/verify.js'])
assert sha(stock)=='80571d6e80b3860f414114492dea08ca07c07ae821c02c2e1538416a657351e6'
assert b'words=N(512).map(n=>[n&7,(n>>3)&7,n>>6])' in stock
assert b's?tp(L(b,0),L(a,1)):tp(L(a,0),L(b,1))' in stock
blob=sys.stdin.buffer.read()if INPUT=='-'else Path(INPUT).read_bytes()
assert (len(blob),sha(blob))==(12862,'ce8ed15a8c57fc73c51d67399c4f5d02d8f1f291ac40d08a01e54f1c4f17db27')
R={}
for j,line in enumerate(blob.decode('ascii').splitlines()):
 id,e=line.split(':')
 assert int(id)==j
 R[j]=tuple(map(int,e.split(',')))
 assert len(R[j])==8 and gcd(*R[j])==1
assert set(R)==set(range(512))

def det(rows):
 A=[list(v)for v in rows]; n=len(A)
 assert all(len(v)==n for v in A)
 h=1;a=1
 for j in range(n-1):
  y=next((k for k in range(j,n)if A[k][j]),None)
  if y is None:return 0
  if y!=j:A[y],A[j]=A[j],A[y];a=-a
  z=A[j][j]
  for k in range(j+1,n):
   d=A[k][j]
   for l in range(j+1,n):
    x,r=divmod(A[k][l]*z-d*A[j][l],h)
    assert r==0
    A[k][l]=x
   A[k][j]=0
  h=z
 return a*A[-1][-1]
def rank(rows,p):
 bas={}
 for v in rows:
  r=[x%p for x in v]
  for j,x in enumerate(r):
   if x:
    if j in bas:r[j:]=[(b-x*c)%p for b,c in zip(r[j:],bas[j][j:])]
    else:bas[j]=[y*pow(x,-1,p)%p for y in r];break
 return len(bas)
def inv_column(T,z):
 A=list(map(Fraction,z));r=[None]*4
 for j in range(3,-1,-1):
  w=A[j]/T[j][j];r[j]=w
  A=[a-w*b for a,b in zip(A,T[j])]
 assert not any(A)
 return tuple(r)
u=(14,4,49,14)
native=((14,14,14,196),(196,14,14,14))
P=(((14,0,0,0),(0,14,0,0),(0,0,14,0),(0,4,7,14)),
   ((196,0,0,0),(56,2,0,0),(98,0,7,0),(0,0,0,14)))
for z,T in zip(native,P):
 gens=[tuple(v if j==i else 0 for j in range(4))for i,v in enumerate(z)]+[u]
 assert all(x.denominator==1 for v in gens for x in inv_column(T,v))
 assert gcd(*(det(V)for V in combinations(gens,4)))==abs(det(T))==Q**4
W=('LL','HL','LK','HK','MH','KH','MM','KM')
word={i:tuple(W[(i>>k)&7]for k in (0,3,6))for i in R}
K={i:sum(c in 'LM'for w in word[i]for c in w)for i in R}
assert sum(K.values())==1536
L={'L':(1,0),'M':(0,1),'H':(7,2),'K':(2,7)}
L2={**L,'K':(2,-31087)}
def tensor(A,B):return tuple(x*y for x in A for y in B)
A={}
for b in (0,1):
 for w in W:
  x,y=w[::1-2*b]
  v=tensor(L[x],L2[y])
  A[b,w]=(v,inv_column(P[b],v))
@lru_cache(None)
def offer(i,s):
 v=(Q**K[i],);T=(Fraction(Q**K[i]),)
 for j,w in enumerate(word[i]):
  x,y=A[s>>j&1,w];v=tensor(v,x);T=tensor(T,y)
 m=lcm(*(x.denominator for x in T))
 assert Q**6%m==0
 return v,T,m
def pure(i,s):
 _,x,m=offer(i,s)
 return tuple(int(m*a)for a in x)
def rawrow(i,B,ch):
 row=[c*x for s,c in zip(B,ch)for x in offer(i,s)[1]]
 assert all(x.denominator==1 for x in row)
 return tuple(map(int,row))
blocks=((0,1),(2,3,4),(5,6,7))
J={}
for B in blocks:
 J[B]=[i for i in R if all(c==0 for s,c in enumerate(R[i])if s not in B)]
 assert len(J[B])==64*len(B) and sum(K[i]for i in J[B])==192*len(B)
 rows=[rawrow(i,B,[R[i][s]for s in B])for i in J[B]]
 assert all(rank(rows,p)==len(rows)for p in (2,7,2221))
assert sorted(sum(J.values(),[]))==list(range(512))
B=(0,1);N=J[B]
fixed={436:1,438:0,439:1}
act=[i for i in N if K[i]>=5 and offer(i,0)[0][-1]]
assert act==sorted(fixed)
target=[]
for j,s in enumerate(B):
 target.append(gcd(*(offer(i,s)[0][-1]*offer(i,s)[2]//Q**5 for i in act)))
assert target==[14,1]
C=[]
for i in act:
 assert R[i]==tuple(int(s==fixed[i])for s in range(8)) and offer(i,fixed[i])[2]==1
 C.append(tuple(R[i][s]*offer(i,s)[0][-1]//Q**5 for s in B))
assert C==[(0,2),(14,0),(0,-31087)]
assert gcd(*(a*d-b*c for (a,b),(c,d)in combinations(C,2)))==14
print("FL exact frozen input: 512 original lines; both true clip axes (14,1) in q^5 units; fixed active original columns verified.")

CERT=(
 (2,'01011010110100100100110110010110010101100100110110010110110010101001010001101010110110010011010101010110110101001011010010011010',674,'f4f7c27a77cca54f35aaf65733cb3c4a4e3b0f016e11c13b512299ce7506a1d7'),
 (2221,'11001000101100100010011101100011000101100111010100101111100001100000111101101010001100100110001001010101011111011010011010010111',569,'42be67148841c08ddec29157d2483d4fc500c45ba4d04fdc42456e7031453b00'),
 (4409,'00101001110001001111010110100110110110011100111011001110111000101010011101010100100011100001011000100101101000001010011000101111',595,'7c121503e804b4cc5ff1a902aac3e19e756bb5cb4498947f6bebab8cbe3edf11'),
 (3,'01010111110101110011010101111000001111000010010101101110010100111011110010010100111001101010000101000000111011001010101011000100',590,'745957d11d394fae63cabf8b6b872a3016a9096236710b9a8128b475cabb735d'),
 (11,'00101011100001110000111000111010100111000101001001110110100111111010000101100011001001100001110111100010110010111010011011101000',582,'89625111b34828942c9c309d130acec9b6fa1dc477b0ff93977125db3aea8fcd'),
)

chain=[]
g=0
for j,(p,sel,digits,h)in enumerate(CERT):
 assert len(sel)==len(N) and set(sel)=={'0','1'}
 selected=dict(zip(N,map(int,sel)))
 assert all(selected[i]==f for i,f in fixed.items())
 D=abs(det([pure(i,0)for i in N if selected[i]==0])*det([pure(i,1)for i in N if selected[i]==1]))
 if j==0:
  rows=[pure(i,0)+(0,)*64 if selected[i]==0 else (0,)*64+pure(i,1) for i in N]
  assert abs(det(rows))==D
 assert (len(str(D)),sha(str(D).encode()))==(digits,h) and D%p!=0
 if j==0:assert D%7!=0
 g=gcd(g,D);chain.append(len(str(g)))
 print('FL marked determinant coefficient',p,digits,h)
assert g==1 and chain==[674,26,24,17,1]
print('FL exact marked coefficient gcd chain digit lengths',chain,'final gcd',g)


TRIPLES=(
 (
  (2,'222444443234434344443443323432232232324223323223323232334223342323322223234424444442334444344223223444444324244442443323222233233423343243233223322323432232433223322343323223324444434244444244'),
  (7,'444422443434234344443223323432434234344243323223343234332223322323322423232242422444332444322243423224444324442424443343222233233223323223233443322323432234433243342343323223344442234244224444'),
  (2221,'343432233343424233243232223434232442332343332422443244233223244424243243424342444323433322424243243442444322344322432323242422334433423334434432242323423324443242432423242223243234334234324232'),
  (3,'222244222223233322222222333223223332424322233334244232224224233243343322333324422422422223222333333334333333343344333333333334444444222444444222333444334344424444222444442223344444442444444444'),
  (11,'222222222242233322322222333222223332232223323334424234422244332444334333434322222222222222223333433343333333343344434444443442244442232424422322333344323334443333444344344442444443344444444434'),
 ),
 (
  (2,'766756757655555675677567565767657657576776766655757767556655666555656765776775677655756576765767756756756576557765775677566565657666756675765757765566766776775766765555765776675555555676677657'),
  (7,'765766757556555676677667555757657667576776755666757767665565656565555766776776677655755575765767766756756575567765775677655555667565765575756757755665766776776766755565766776576556566576677567'),
  (2221,'776657665755656755765576556777556666567757765756675566766665766657575555756677575667777557777556656555775575556766676677656667556755575675757676666557677555757657776567577566777666666777576655'),
  (3,'555766775555555557756666676676667777755565655555575756755566555755555555567655666677576667666677565566666555566667766677577777775776767776777755565665766767766676756567677755757776776777756656'),
  (11,'777566675575755556776676656766667775577556676657555756575555755555755555766676667766666566567775677556655555556776666677776675677776566666666777666666777755577757577777777755557566557556765655'),
 ),
)

for B,sets in zip(blocks[1:],TRIPLES):
 N=J[B];g=0;chain=[]
 for p,S in sets:
  assert len(S)==len(N) and set(map(int,S))==set(B)
  D=1
  for t in B:
   chosen=[pure(i,t)for i,s in zip(N,map(int,S))if s==t]
   assert len(chosen)==64
   D*=abs(det(chosen))
  assert D%p!=0
  g=gcd(g,D);chain.append(len(str(g)))
  print('FL independent triple determinant coefficient',B,p,len(str(D)),sha(str(D).encode()))
 assert g==1
 print('FL exact triple',B,'gcd chain digit lengths',chain,'final gcd',g)
print('FL complete three-block all-prime ordinary existence with frozen literal marked rows. No explicit assembled coefficients or matched real price.')
