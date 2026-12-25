#!/usr/bin/env python3
"""FM explicit paid ordinary units on the frozen FJ roster. Standard library."""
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
print('FM exact frozen 512-name assignment and original FJ input hash.')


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
CANDS=["01010011101100101011001001000111101101011110101101000111000100000111110010101110000101100010101000100100100110101011011110011010","333232443323223242424242443224432234344444233323432232233223232443242234223244343444443323434423232322222333223223344443244444334342434244322343232223332223234324234332232323444344434423424444","755656566776555765756557556556767767756766777766566767656767755765555576667775576567675655756776657756656677556675757575756666765777575667756565766555656767757556567755676767675756555567676767"]
D_SHA=('a9ec56ae0a3977156022b6ccfa64fd7a45d302dea7e2b4bb8f8a2427a73a227a','b993b93193fd67fb3424720b9716629a98a930cfc637dffa976e6b95e57e733d','45c3f0a809692672ff5b5cd8f1a3343fdeff4bb35cae85d555822e01eb7b6f8b')
V_SHA=('11c564e6a206addbf7fe7c26c00c9060f7980263cc113a8bc94f996df5388cfe','c34d8d502898656561f12d9cb72248c14b106afabd071da0f3b1d067e9da7056','45bd76c3fa7f00257a645c30e0954a49c07ed9c11512c7ef8c10ef8fc02cce94')
KNOBS=(407,101,80)
path=sys.argv[2]
payload=sys.stdin.buffer.read() if path=='-' else Path(path).read_bytes()
assert len(payload)==15115 and sha(payload)=='ef16d32ed4aff7b7bc73b7025740701ad1e3395364fa4f26c955ef629ab123c4'
assert payload.endswith(b'\n')
rows={}
for i,line in enumerate(payload.decode('ascii').splitlines()):
 ordinal,vals=line.split(':')
 assert ordinal==str(i)
 a=tuple(map(int,vals.split(',')))
 assert len(a)==8 and gcd(*a)==1
 assert all(not x or s in OWN[R[0][i]] for s,x in enumerate(a))
 rows[i]=a
assert len(rows)==512
assert all(rows[i]==tuple(int(s==d) for s in range(8)) for i,d in MARK.items())
Vs,Ds=[],[]
for t,(B,sel,j) in enumerate(zip(BLOCKS,CANDS,KNOBS)):
 I=IE[B]
 assert j in I and j not in MARK and len(sel)==len(I)
 S=list(map(int,sel))
 assert set(S)==set(B) and all(S[I.index(i)]==s for i,s in MARK.items() if i in I)
 assert all(sum(x==s for x in S)==64 for s in B)
 A=[]
 for i in I:
  rel=[]
  for s in B:
   coeff=rows[i][s]
   assert coeff%offer(i,s)[2]==0
   rel.extend(coeff*q for q in offer(i,s)[1])
  assert all(q.denominator==1 for q in rel)
  A.append(list(map(int,rel)))
 det=bareiss(A)
 assert det==1
 V=prod(sum(a*a for a in rows[i]) for i in I)
 D=abs(prod(bareiss([list(offer(i,s)[0]) for i,z in zip(I,S) if z==s]) for s in B))
 assert D and sha(str(D))==D_SHA[t] and sha(str(V))==V_SHA[t]
 assert (V<D**2)==(t>0)
 maxdigit=max(len(str(abs(a))) for i in I for a in rows[i])
 assert maxdigit==(697,577,552)[t]
 assert max(len(str(abs(a))) for i in I if i!=j for a in rows[i])<=3
 print('FM actual whole block',B,'signed relative determinant',det,
       'volume, reserve-square digits',(len(str(V)),len(str(D*D))),
       'large-row address',j,'maximum coefficient digits',maxdigit,
       'individually paid',V<D**2)
 print('  actual volume and absolute unscaled pure determinant SHA-256:',sha(str(V)),sha(str(D)))
 Vs.append(V);Ds.append(D*D)
V,D=prod(Vs),prod(Ds)
cut=len(str(D))-len(str(V))
while D<=10**cut*V:cut-=1
assert D>10**cut*V and D<=10**(cut+1)*V
print('FM total volume, reserve-square digits',(len(str(V)),len(str(D))),
      'full reserve / full volume lies strictly above 10^'+str(cut)+' and at most 10^'+str(cut+1))
print('  total volume and total square reserve SHA-256:',sha(str(V)),sha(str(D)))
I=IE[BLOCKS[0]]
active=[i for i in I if grade[i]>=5 and any(offer(i,s)[0][-1] for s in BLOCKS[0])]
def read(i,s):
 return Q**(grade[i]-5)*offer(i,s)[0][-1]
clip=tuple(tuple(rows[i][s]*read(i,s) for s in BLOCKS[0]) for i in active)
target=tuple(gcd(*(offer(i,s)[2]*read(i,s) for i in active)) for s in BLOCKS[0])
assert active==sorted(MARK) and clip==((0,2),(14,0),(0,-31087)) and target==(14,1)
assert gcd(*(a*d-b*c for (a,b),(c,d) in combinations(clip,2)))==prod(target)
print('FM actual clipped scaled rows',clip,'own independent axes',target,'relative minor gcd=1.')
print('FM literal paid unit coefficient file bytes and SHA-256:',len(payload),sha(payload))
