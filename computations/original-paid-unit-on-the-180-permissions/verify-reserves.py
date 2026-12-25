#!/usr/bin/env python3
"""FR: literal original raw and unscaled masked reserve replays."""
import ast
from collections import Counter
import hashlib
from itertools import combinations
from math import gcd,lcm,prod
from pathlib import Path
import subprocess
import sys
repo,inp=sys.argv[1:]
if hasattr(sys,'set_int_max_str_digits'): sys.set_int_max_str_digits(0)
fo=sys.stdin.buffer.read() if inp=='-' else Path(inp).read_bytes()
def sha(v):return hashlib.sha256(v if isinstance(v,bytes) else v.encode()).hexdigest()
assert len(fo)==17396 and sha(fo)=='0783165f91bc5bba82cad50e38c63a38149e40750d97dbb7b9f3ccba97f7acf5'
stock=subprocess.check_output(['git','-C',repo,'show',
  'd743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e:computations/three-original-pattern-blocks/verify.js'])
assert sha(stock)=='80571d6e80b3860f414114492dea08ca07c07ae821c02c2e1538416a657351e6'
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

def det(rows):
    a=[list(r) for r in rows]; n=len(a)
    denominator=eps=1
    assert n>0 and all(len(r)==n for r in a)
    for k in range(n-1):
        j=next((j for j in range(k,n)if a[j][k]),None)
        if j is None:return 0
        if j!=k:a[k],a[j]=a[j],a[k];eps=-eps
        v=a[k]; pivot=v[k]
        for j in range(k+1,n):
            u=a[j];b=u[k]
            for t in range(k+1,n):
                if u[t] or (b and v[t]):
                    x,rem=divmod(pivot*u[t]-b*v[t],denominator)
                    assert rem==0
                    u[t]=x
            u[k]=0
        denominator=pivot
    return eps*a[-1][-1]

SELECT=(
'01010010110100100110101010010110010101100100110110010110111000101001010001101010110110010011011101010110110101001011010010011010',
'443434342434343344442323423242234234222223323223443232332223323323322243432344323444433444322442423324444332444422224343222233234343324243433223322223432234233224322322233323324444432444444444',
'755756766655555675657557556557667767776776766676767767666666555665565756775775577566755575756767755755766675667756575577556666657666765776755757766555756776775756765565756775675656556576677667')
SPEC=(
 (31,1357,'c2942895fd9a7b24c14efcd40a9a8c8e260597112116ffa3a86f91b12e1927f0'),
 (51,2093,'5cda25bd2b29fb8a46737fb7ba654471e6f1b4e73472c6536f7c5ca2e1fb1451'),
 (39,2168,'b1f9b19b9e74bf5de48fff0dce93bf7c188b98ad8cac52d45dabc403bcfc914f'))
GM=(
 ((1704,'2b1b100425e753251f8698d0fdfafa2ee0d6b271d99c4ea1c6b6ac0f3b1bb1fb'),
  (1518,'d9a23cb706ee362624c1d297e6645e6947d5035af1bbda0fa9f141fa2725752e')),
 ((2997,'96fe0225a9a1b85212a8123ba73b167b0c5954c3b7e3a9a1908cfc9ccaa8cb98'),
  (2550,'82c65e99f84f9bae7be7ef9f84956511d95066a7420dfbbffa44ddf2b0b77bba')),
 ((2822,'e9fb436e7918b6088d7a5801a563a6ed20da0a49b4398aa4c2c7efe99459bffc'),
  (2583,'459a49bde3db11986649c5edffb7f6ce2ca4764e682ad49706549b258d183e52')))
COEF=[]; GB=1; GW=1; allI=[]
for spec,B,z0,select,gg in zip(SPEC,BSS,data['CERT'],SELECT,GM):
    I=[i for i in range(512)if R[0][i] in B]
    allI+=I
    assert all(R[1][i] in B and R[2][i] in B for i in I)
    assert len(I)==64*len(B) and sum(grades[i]for i in I)==192*len(B)
    mask=set(z0['M'])
    assert len(mask)=={(0,1):47,(2,3,4):76,(5,6,7):57}[B] and mask<=set(I)
    assert not mask.intersection(MARK)
    A={i:(MARK[i],) if i in MARK else B if i in mask else
       tuple(s for s in B if s in OB[i])for i in I}
    D={(i,s):offers(i,s)for i in I for s in B}
    S=dict(zip(I,map(int,select),strict=True))
    assert Counter(S.values())=={s:64 for s in B}
    assert all(S[i] in A[i] and (i not in MARK or D[i,S[i]][2]==1) for i in I)
    outside=sum(S[i] not in OB[i]for i in I)
    inv=sum(S[i]>S[j]for i,j in combinations(I,2))
    sv=(-1)**inv*prod(det([D[i,s][0]for i in I if S[i]==s])for s in B)
    sr=(-1)**inv*prod(det([D[i,s][1]for i in I if S[i]==s])for s in B)
    m=prod(D[i,S[i]][2]for i in I)
    assert sr==m*sv
    assert (outside,len(str(sv*sv)),sha(str(abs(sv))))==spec
    COEF.append(sv*sv)
    if B==(0,1):
        scores={i:tuple(Q**(grades[i]-5)*D[i,s][0][-1] for s in B)
                for i in I if grades[i]>=5 and any(D[i,s][0][-1]for s in B)}
        assert set(scores)==set(MARK)
        clip={i:tuple(int(s==MARK[i])*v for s,v in zip(B,x))for i,x in scores.items()}
        assert clip=={436:(0,2),438:(14,0),439:(0,-31087)}
        assert tuple(gcd(*(scores[i][t]*D[i,s][2]for i in scores))for t,s in enumerate(B))==(14,1)
    dets=[]
    for mode in (False,True):
        ds=[]
        for s in B:
            vs=[D[i,s][0]for i in I if not mode or s in A[i]]
            cols=list(zip(*vs))
            H=[[sum(a*b for a,b in zip(u,v))for v in cols]for u in cols]
            ds.append(det(H))
        value=prod(ds)
        assert all(x>0 for x in ds) and (len(str(value)),sha(str(value)))==gg[mode]
        dets.append(value)
    assert sv*sv<dets[1]<dets[0]
    GB*=dets[0];GW*=dets[1]
    print('FR block',B,'permissions',len(mask),'selector outside',outside,
          'unscaled squared reserve digits',spec[1], 'full/mask unit-price Gram digits',
          gg[0][0],gg[1][0])
assert sorted(allI)==list(range(512))
reserve=prod(COEF)
assert 10**5616<reserve<10**5617
assert 10**871*GW<GB<10**872*GW
print('FR unchanged three clipped rows, true independent axis gcd (14,1); all 512 names exactly once.')
print('FR global one-name unscaled reserve strictly between 10^5616 and 10^5617; full/mask unit-price Gram ratio between 10^871 and 10^872.')
print('FR global exact reserve SHA-256',sha(str(reserve)))
