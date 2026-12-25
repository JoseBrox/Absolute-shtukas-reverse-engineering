#!/usr/bin/env python3
"""Verify the finite rank obstructions for every one-name deletion in the actual FR mask.
python3 -I verify.py STOCK_JS FO_VERIFY_PY FR_COEFFICIENTS_TXT CERTIFICATE_JSON
"""
import ast,hashlib,json,sys
from collections import Counter
from math import gcd
from pathlib import Path
assert len(sys.argv)==5
stock,fo,fr,cert=(Path(p).read_bytes() for p in sys.argv[1:])
def sha(b):return hashlib.sha256(b if isinstance(b,bytes) else b.encode()).hexdigest()
for a,n,h in [(stock,13361,'80571d6e80b3860f414114492dea08ca07c07ae821c02c2e1538416a657351e6'),(fo,17396,'0783165f91bc5bba82cad50e38c63a38149e40750d97dbb7b9f3ccba97f7acf5'),(fr,16350,'b2ac58f05e987c4a2b5952bf2b8ebe19d427046cbe2a083ba042d3956b9e2f6d'),(cert,12530,'6ffc601acd4a22585e80e2239d7fda945d7396243f62c8087a03b7ae54587624')]:
 assert len(a)==n and sha(a)==h
assert b'words=N(512).map(n=>[n&7,(n>>3)&7,n>>6])' in stock
assert b's?tp(L(b,0),L(a,1)):tp(L(a,0),L(b,1))' in stock
import json
old=json.loads(stock.decode().split('const P = ',1)[1].split(';\n\nfunction verifyPaid',1)[0])
OB={}
for D in old:
    for i,x in enumerate(D['pay']):
        if x!='.':
            assert i not in OB and int(x) in D['B']
            OB[i]=tuple(D['B'])
assert len(OB)==512
data={}
for node in ast.parse(fo).body:
    if isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Name) and node.targets[0].id in ('ROLES','CERT'):
        data[node.targets[0].id]=ast.literal_eval(node.value)
assert len(data)==2
R=tuple(tuple(map(int,z)) for z in data['ROLES'])
assert tuple(map(sha,data['ROLES']))==(
 '03434502c3f1438bf552ee2be4ecf42ce5b6f86e71783bc220c85f45e1136f30',
 'c41649203df23d059c85c4bff1281b423e66c37bbc79236fd0f05f4a716b67cc',
 '2fa1feaf0368efc9ca867f30fdb666e7ea899797d0645cc143689755f72f32a7')
BSS=((0,1),(2,3,4),(5,6,7)); assert tuple(tuple(x['B']) for x in data['CERT'])==BSS
MARK={436:1,438:0,439:1}
Q=14; P=192
L={'L':(1,0),'M':(0,1),'H':(7,2),'K':(2,7)}
L2={**L,'K':(2,-31087)}
W='LL HL LK HK MH KH MM KM'.split()
digits=[tuple((i>>k)&7 for k in (0,3,6))for i in range(512)]
grades=[sum(c in 'LM' for j in v for c in W[j]) for v in digits]
def tensor(a,b):return tuple(x*y for x in a for y in b)
def paired(v,b):
    a,d,e,f=v
    return ((14*a,14*d-4*f,14*e-7*f,14*f) if not b else (a-28*d-14*e,98*d,28*e,14*f))
Pa=((14,0,0,0),(0,14,0,0),(0,0,14,0),(0,4,7,14))
Pb=((196,0,0,0),(56,2,0,0),(98,0,7,0),(0,0,0,14))
for b,H in enumerate((Pa,Pb)):
    for i,v in enumerate(H):
        assert paired(v,b)==tuple(196*int(j==i)for j in range(4))
local={}
for b in (0,1):
    for j,w in enumerate(W):
        w=w[::-1] if b else w
        v=tensor(L[w[0]],L2[w[1]])
        local[b,j]=(v,paired(v,b))
def offers(i,s):
    a=(1,);b=(1,)
    for k,j in enumerate(digits[i]):
        x,y=local[s>>k&1,j]
        a=tensor(a,x);b=tensor(b,y)
    d=Q**(6-grades[i]); m=d//gcd(d,*b)
    assert all(not (m*y)%d for y in b)
    return a,tuple((m*y)//d for y in b),m


# Rank check independent of the augmenting-path search that found the sets.
def inv(rows,p):
 n=len(rows);a=[[(v%p) for v in r]+[int(i==j) for j in range(n)] for i,r in enumerate(rows)]
 for j in range(n):
  piv=next(k for k in range(j,n)if a[k][j]);a[j],a[piv]=a[piv],a[j]
  m=pow(a[j][j],-1,p);a[j][j:]=[(z*m)%p for z in a[j][j:]]
  cols=[(t,x)for t,x in enumerate(a[j])if t>=j and x]
  for k,r in enumerate(a):
   if k==j:continue
   u=r[j]
   if u:
    for t,x in cols:r[t]=(r[t]-u*x)%p
 assert all(a[i][j]==(i==j)for i in range(n)for j in range(n))
 return [r[n:]for r in a]
FRA={}
for i,s in enumerate(fr.decode('ascii').splitlines()):
 x,d=s.split(':');v=tuple(map(int,d.split(',')));assert int(x)==i and len(v)==8
 FRA[i]=v
assert len(FRA)==512
assert all(FRA[i]==tuple(int(m==s)for m in range(8))for i,s in MARK.items())
J=json.loads(cert); assert len(J)==len(BSS)
expected=({0:13,2:20,3:2,11:2,2221:10},{2:36,7:8,2221:32},{0:17,2:25,2221:15})
word_count=span_count=0
for W,B,z,exp in zip(J,BSS,data['CERT'],expected,strict=True):
 I=[i for i in range(512)if R[0][i] in B]
 assert len(I)==64*len(B) and all(R[1][i] in B and R[2][i] in B for i in I)
 ix={i:j for j,i in enumerate(I)}
 mask=set(z['M']);assert all(i in ix and i not in MARK for i in mask)
 assert all(all(not v or s in B for s,v in enumerate(FRA[i]))for i in I)
 assert mask=={i for i in I if any(v and s not in OB[i]for s,v in enumerate(FRA[i]))}
 assert [x[0]for x in W]==sorted(mask)
 assert Counter(x[1]for x in W)==exp
 allow={i:(MARK[i],)if i in MARK else B if i in mask else tuple(s for s in B if s in OB[i])for i in I}
 D={(i,s):offers(i,s)[1]for i in I for s in allow[i]};pure={}
 for (p,g),v in zip(z['details'],z['selectors'],strict=True):
  S=dict(zip(I,map(int,v),strict=True)); assert all(S[i] in allow[i] for i in I)
  assert Counter(S.values())=={s:64 for s in B};pure[p]=S
 cp={}
 for p in sorted(exp):
  if not p:continue
  assert p in (2,3,7,11,2221) and not any(p%t==0 for t in range(2,1+int(p**.5)))
  S=pure[p]
  iv=inv([[x for s in B for x in (D[(i,s)]if s==S[i]else (0,)*64)]for i in I],p)
  cache={}
  def support(i,s):
   tag=(i,s)
   if tag not in cache:
    uv=[(x,iv[64*B.index(s)+j])for j,v in enumerate(D[tag])if (x:=v%p)]
    cache[tag]=frozenset(j for j in range(len(I))if sum(x*r[j] for x,r in uv)%p)
   return cache[tag]
  for i,q,X in W:
   if q!=p:continue
   assert i in X and len(X)==len(set(X)) and all(x in ix for x in X)
   wanted=frozenset(ix[x]for x in X if x!=i)
   count=0
   for x in X:
    for s in allow[x]:
     if x==i and s not in OB[x]:continue
     assert support(x,s)<=wanted,(B,i,p,x,s)
     count+=1
   assert count
   word_count+=len(X)
   span_count+=count
 for i,p,X in W:
  if p==0:assert X==[i] and not (set(allow[i])&set(OB[i]))
 print('FU block',B,'permissions',len(mask),'obstruction counts',sorted(exp.items()),'Hall-set sizes',min(len(x[2])for x in W),max(len(x[2])for x in W))
print('FU span certificate: total named-set incidences',word_count,'checked genuine offer spans',span_count)
print('FU all 180 current permissions are indispensable within the literal masks, even for an ordinary integral graph.')
