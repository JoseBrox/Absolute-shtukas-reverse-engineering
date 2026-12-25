#!/usr/bin/env python3
"""AP28A: a new nonnested exchange with an original repriced paid unit.
Usage: python3 -I verify.py ORIGINAL_JS FO_VERIFY_PY FU_COEFFICIENTS_TXT AP28A_COEFFICIENTS_TXT
All input bytes are pinned. Standard library only, no solver.
"""
from fractions import Fraction as F
from collections import Counter
from itertools import combinations
from functools import lru_cache
from math import gcd,lcm,prod
from pathlib import Path
import ast,hashlib,json,sys
def sha(x):return hashlib.sha256(x if isinstance(x,bytes) else x.encode()).hexdigest()
if hasattr(sys,'set_int_max_str_digits'): sys.set_int_max_str_digits(0)
assert len(sys.argv)==5
stock,fo,fr,payload=(Path(p).read_bytes() for p in sys.argv[1:])
assert sha(stock)=='80571d6e80b3860f414114492dea08ca07c07ae821c02c2e1538416a657351e6'
assert len(fo)==17396 and sha(fo)=='0783165f91bc5bba82cad50e38c63a38149e40750d97dbb7b9f3ccba97f7acf5'
assert len(fr)==16392 and sha(fr)=='acce9940dc628e7279e311399adf952fe7bf6d1096417c11fd1f2bffb57cf0a8'
assert len(payload)==16385 and sha(payload)=='a227cc248be54bc63243cbb7917ad3899eca958023b131057b7ac9a01f602c91'
Q=14;assert b'words=N(512).map(n=>[n&7,(n>>3)&7,n>>6])' in stock
assert b's?tp(L(b,0),L(a,1)):tp(L(a,0),L(b,1))' in stock
OB={}
for b in json.loads(stock.decode().split('const P = ',1)[1].split(';\n\nfunction verifyPaid',1)[0]):
 for i,s in enumerate(b['pay']):
  if s!='.':
   assert i not in OB and int(s) in b['B'];OB[i]=tuple(b['B'])
assert len(OB)==512
meta={n.targets[0].id:ast.literal_eval(n.value) for n in ast.parse(fo).body if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id in ('ROLES','CERT')}
ROLES=meta['ROLES']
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


SELECT=(
'01010010110100100110101010010110010101100100110110010110111000101001010001101010110110010011011101010110110101001011010010011010',
'443434342434343344442323423242234234222223323223443232332223323323322243432344323444433444322442423324444332444422224343222233234343324243433223322223432234233224322322233323324444432444444444',
'755756766655555675657557556557667767776776766676767767666666555665565756775775577566755575756767755755766675667756575577556666657666765776755757766555756776775756765565756775675656556576677667')


def parse(payload):
 rows={}
 assert payload.endswith(b'\n')
 for i,line in enumerate(payload.decode('ascii').splitlines()):
  o,vals=line.split(':');a=tuple(map(int,vals.split(',')));assert o==str(i) and len(a)==8 and gcd(*a)==1
  rows[i]=a
 assert len(rows)==512
 return rows
rows=parse(payload);old=parse(fr)
VS=[];DS=[]
for nb,(B,z,sel) in enumerate(zip(BLOCKS,meta['CERT'],SELECT,strict=True)):
 I=IE[B];base=set(z['M']);assert z['B']==list(B) and len(I)==64*len(B) and sum(grade[i]for i in I)==192*len(B)
 assert len(base)==(47,76,57)[nb] and not base.intersection(MARK) and base<=set(I)
 moved=lambda a:{i for i in I if any(v and s not in OB[i]for s,v in enumerate(a[i]))}
 if nb==0:
  assert {265,442}<=base and 305 not in base and 305 in I
  bef=(base-{265,442})|{305}
  assert moved(old)==bef and len(bef)==46
  assert {73,111}<=bef and 75 not in bef and 75 in I
  assert all(set(B)&set(OB[i])for i in (73,111,75))
  mark=(bef-{73,111})|{75}
 else:
  mark=base
  assert moved(old)==mark and all(old[i]==rows[i]for i in I)
 permit={i:({MARK[i]} if i in MARK else set(B) if i in mark else set(OB[i])&set(B))for i in I}
 assert all(all(not a or s in permit[i] for s,a in enumerate(rows[i])) for i in I)
 assert all(rows[i]==tuple(int(s==MARK[i])for s in range(8))for i in I if i in MARK)
 assert moved(rows)==mark and len(mark)==(45,76,57)[nb]
 M=[]
 for i in I:
  rr=[]
  for s in B:
   v,h,m=offer(i,s);a=rows[i][s];assert a%m==0;rr.extend(x*a for x in h)
  assert all(q.denominator==1 for q in rr);M.append(list(map(int,rr)))
 d=bareiss(M);assert d==1
 V=prod(sum(a*a for a in rows[i])for i in I)
 assert sha(str(V))==('7831c4efa024759c9b5234865533cbb412402bdd65066895039335b16a4ccd8f','ba998469c2f951540869cac430534dbda715be37fff7b8f1e8a0003a93233b60','d2fa4fbed7d3cc90a87acaf4ce204586dfe73fcd4d23cfe5a748aff741a30c3b')[nb]
 if nb==0:
  prev=dict(zip(I,map(int,sel),strict=True))
  assert [i for i in I if prev[i] not in permit[i]]==[111]
  sel=z['selectors'][0]
 S=dict(zip(I,map(int,sel),strict=True));assert all(S[i] in permit[i]for i in I)
 assert Counter(S.values())=={s:64 for s in B}
 D=prod(bareiss([list(offer(i,s)[0])for i in I if S[i]==s])**2 for s in B)
 assert (V<D)==(nb>0)
 VS.append(V);DS.append(D)
 print('AP28A new block',B,'signed relative determinant',d,'outside names',len(mark),'digits of (V,allowed same-name reserve)',(len(str(V)),len(str(D))))
V,D=prod(VS),prod(DS)
assert sha(str(V))=='d1b32e1218ace9843b6d712f2276eda04e6e46a4e9f18ea97cdebe3ce53efc97'
assert sha(str(D))=='bb89215f8cb66c144d1da944de6b2b3491136fbc6f8b108fa9cf5fafb6ab3f91'
assert V<D
e=len(str(D))-len(str(V))
if D<10**e*V:e-=1
assert 10**e*V<D<10**(e+1)*V
print('AP28A changed permissions: remove 73,111 and add 75 in pair only; both triple blocks unchanged; new pair reserve.')
print('AP28A total 178; global digits',(len(str(V)),len(str(D))),'strict reserve/volume exponents',(e,e+1))
I=IE[(0,1)];active=[i for i in I if grade[i]>=5 and any(offer(i,s)[0][-1]for s in (0,1))]
def rd(i,s):return Q**(grade[i]-5)*offer(i,s)[0][-1]
clip=tuple(tuple(rows[i][s]*rd(i,s) for s in (0,1))for i in active)
target=tuple(gcd(*(offer(i,s)[2]*rd(i,s) for i in active))for s in (0,1))
assert active==sorted(MARK) and clip==((0,2),(14,0),(0,-31087)) and target==(14,1)
assert gcd(*(a*d-b*c for (a,b),(c,d) in combinations(clip,2)))==prod(target)
print('AP28A literal marked clip at q^5',clip,'own axes',target,'relative minor gcd=1.')
print('AP28A new 512-row literal bytes and SHA-256:',len(payload),sha(payload))
