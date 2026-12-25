#!/usr/bin/env python3
"""FM same FJ roster: exact normalized charge, unscaled Gram reserves, old-graph diagnostic."""
import contextlib
import hashlib
import io
import json
from itertools import combinations
from math import gcd,prod
from pathlib import Path
import sys
if hasattr(sys,'set_int_max_str_digits'):
    sys.set_int_max_str_digits(0)
ROOT=sys.argv[1]
if sys.argv[2:]==['-']:
    fl,fj=(s.encode() for s in json.load(sys.stdin))
else:
    fl,fj=(Path(s).read_bytes() for s in sys.argv[2:])
assert len(fl)==11567 and hashlib.sha256(fl).hexdigest()==(
    '17b3ff903571c1628cbb37b94a00a7a8f1ce4b5dd58f01ffe3f54b2cdb57db19')
assert len(fj)==12862 and hashlib.sha256(fj).hexdigest()==(
    'ce8ed15a8c57fc73c51d67399c4f5d02d8f1f291ac40d08a01e54f1c4f17db27')
env={}
save=sys.argv
sys.argv=['accepted-FL.py',ROOT]
with contextlib.redirect_stdout(io.StringIO()) as f:
    exec(compile(fl,'accepted-FL.py','exec'),env)
sys.argv=save
tr=f.getvalue().encode()
assert len(tr)==2055 and hashlib.sha256(tr).hexdigest()==(
    '8ff16c993cd94160482bb78aac6c28eaaac9fab81e3422fbc8e29d00bbf4c2e4')
IE,BAREISS,offer,MARK,ROLES,EXTRA,local,W,grade=(
    env[t] for t in ('IE','bareiss','offer','MARK','R','EXTRA','local','W','grade'))
def sha(n):
    return hashlib.sha256(str(n).encode()).hexdigest()

T={}
for r in fj.decode().splitlines():
    i,z=r.split(':');i=int(i)
    assert i==len(T)
    T[i]=tuple(map(int,z.split(',')))
assert len(T)==512 and T==env['old']
assert all(T[i]==tuple(int(s==d)for s in range(8))for i,d in MARK.items())
assert all(gcd(*z)==1 for z in T.values())

def gram(M):
    cols=list(zip(*M))
    return [[sum(a*b for a,b in zip(u,v))for v in cols]for u in cols]
def block_minor(B,I,S):
    assert set(S)==set(B) and len(S)==len(I)
    assert all(S[I.index(i)]==s for i,s in MARK.items()if i in I)
    ds=[]
    for s in B:
        M=[list(offer(i,s)[0])for i,d in zip(I,S)if d==s]
        assert len(M)==64
        ds.append(BAREISS(M))
    assert all(ds)
    return (-1)**sum(x>y for x,y in combinations(S,2))*prod(ds)

RESERVES = [["01010011101100101011001001000111101101011110101101000111000100000111110010101110000101100010101000100100100110101011011110011010","a9ec56ae0a3977156022b6ccfa64fd7a45d302dea7e2b4bb8f8a2427a73a227a"],["333232443323223242424242443224432234344444233323432232233223232443242234223244343444443323434423232322222333223223344443244444334342434244322343232223332223234324234332232323444344434423424444","b993b93193fd67fb3424720b9716629a98a930cfc637dffa976e6b95e57e733d"],["755656566776555765756557556556767767756766777766566767656767755765555576667775576567675655756776657756656677556675757575756666765777575667756565766555656767757556567755676767675756555567676767","45c3f0a809692672ff5b5cd8f1a3343fdeff4bb35cae85d555822e01eb7b6f8b"]]
DET_V=(
('1d07e67ea80efc743041e16d936bfa58654ecb723fad4c4e1fdf5ff60d42206d',
 'c0c5831e94578a9d40a1ff0e7599b028f2d8b8b553b8762e0bb1d978cc12ae30',3),
('d65d03531c87b2e81fba75ebb3a2b71242c805d6d58516b6116211d1db3552ff',
 '0b8da3de5b4006d2fb9aba02bac43233dbff396e83d0d78a5cd9fc57e59853d6',2),
('646bead5e4664c711b82d5c176250003e579480e1441013caba34bbd9d4e7eee',
 '6f10ec1111758c224586e9d31827ff93840e395d803eacba66da5cf49100003d',1))

L=[BAREISS(gram([local[b,w][0]for w in W]))for b in (0,1)]
assert L==[424709663692686821155984,5606330786276888634789904]
full_v=1;full_d=1;full_r=1;full_cap=1
for B,(Sel,hs),prior,(hd,hv,e) in zip(IE,RESERVES,EXTRA,DET_V):
    I=IE[B]
    K=sum(grade[i]for i in I)
    assert K==192*len(B) and len(I)==64*len(B)
    assert all(T[i][s]==0 for i in I for s in range(8)if s not in B)
    assert all(T[i][s]%offer(i,s)[2]==0 for i in I for s in B)
    Norm=[[T[i][s]*x for s in B for x in offer(i,s)[0]]for i in I]
    raw=[[T[i][s]*x for s in B for x in offer(i,s)[1]]for i in I]
    assert all(x.denominator==1 for row in raw for x in row)
    # The exact relative determinant equals this exact normalized determinant:
    # product of the original 14^k row powers cancels the 14^(192|B|) raw basis.
    d=BAREISS(Norm)
    assert sha(d)==hd and (d>0)==(B==(0,1))
    v=prod(sum(T[i][s]**2 for s in B)for i in I)
    assert sha(v)==hv
    assert all(d%p for p in (2,7,2221)) and d%5**e==0 and d%5**(e+1)!=0
    S=tuple(map(int,Sel))
    D=block_minor(B,I,S)
    assert sha(abs(D))==hs
    seeds=list(dict.fromkeys(tuple(A[i]for i in I)for A in ROLES))
    seeds += [tuple(map(int,x))for x in prior]
    assert len(seeds)==5 and S not in seeds
    others=[block_minor(B,I,z)for z in seeds]
    assert abs(D)>max(map(abs,others))
    for j,(z,t) in enumerate(zip(seeds,others)):
        content_integer=env['coeff'](B,I,z)
        assert content_integer==t*prod(offer(i,s)[2]for i,s in zip(I,z))
    reserve=D*D+sum(x*x for x in others)
    small_gram=prod(BAREISS(gram([offer(i,s)[0]for i in I]))for s in B)
    cap=prod(L[s>>j&1]**16 for s in B for j in range(3))
    assert reserve<=small_gram<=cap
    expense=v*d*d
    gap=len(str(expense))-len(str(cap))-1
    assert 10**gap*cap<expense
    print('FM block',B,'grade',K,'signed old normalized/relative d digits',len(str(abs(d))),
          'sign',int(d>0),'SHA',sha(d),'v5',e)
    print('FM block',B,'old squared source V digits',len(str(v)),'SHA',sha(v),
          'selected pure reserve squared digits',len(str(D*D)),'absolute D SHA',hs)
    print('FM block',B,'six distinct pure terms lower digits',len(str(reserve)),'SHA',sha(reserve),
          'assigned Gram upper digits',len(str(small_gram)),'SHA',sha(small_gram))
    print('FM block',B,'extended old determinant-times-volume excess over all-name Gram > 10^',gap,
          'all-name Gram upper digits',len(str(cap)),flush=True)
    full_v*=v;full_d*=d*d;full_r*=reserve;full_cap*=cap
assert full_cap==(L[0]*L[1])**192
g=len(str(full_v*full_d))-len(str(full_cap))-1
assert 10**g*full_cap<full_v*full_d
print('FM whole roster: six-term product reserve digits',len(str(full_r)),'SHA',sha(full_r),
      'extended old determinant-times-volume excess over even all names > 10^',g)
