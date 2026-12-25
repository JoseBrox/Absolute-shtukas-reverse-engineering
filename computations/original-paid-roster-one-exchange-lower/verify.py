#!/usr/bin/env python3
"""Verify AP28F finite-prime common-name rank ladders and the tight pair obstruction; no solver.

Use --stdin with JSON fields stock, fo, fl, fm, certificate, or pass
stock checkout, FO verifier, FL verifier, FM literal, certificate in that order.
"""
import hashlib,io,itertools,json,subprocess,sys
from contextlib import redirect_stdout
from pathlib import Path
KEYS=("stock","fo","fl","fm","certificate")
REF="d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e"
FILE="computations/three-original-pattern-blocks/verify.js"
from collections import Counter
from functools import lru_cache
PINS={
 "stock":(13361,"80571d6e80b3860f414114492dea08ca07c07ae821c02c2e1538416a657351e6"),
 "fo":(7658,"8863e70bc9646a34b495a2473225353c5b6e37f5160fc398df4df4949259af57"),
 "fl":(11567,"17b3ff903571c1628cbb37b94a00a7a8f1ce4b5dd58f01ffe3f54b2cdb57db19"),
 "fm":(15115,"ef16d32ed4aff7b7bc73b7025740701ad1e3395364fa4f26c955ef629ab123c4"),
 "certificate":(6645,"5ba6ac4a3fac8f3b357d6cbd0216038ed4300778dd471b3fc7dae5aa91efb38d"),
}
def sha(data):return hashlib.sha256(data).hexdigest()
original=subprocess.check_output
if sys.argv[1:]==["--stdin"]:
 data={k:t.encode()for k,t in json.load(sys.stdin).items()}
else:
 assert len(sys.argv)==6
 stock=original(["git","-C",sys.argv[1],"show",REF+":"+FILE])
 data=dict(zip(KEYS,[stock]+[Path(x).read_bytes() for x in sys.argv[2:]]))
assert set(data)==set(PINS)
for k,(n,s) in PINS.items():
 assert (len(data[k]),sha(data[k]))==(n,s),k
env={}; sysargs=sys.argv; sysinput=sys.stdin
def pinned_stock(a,*args,**kwargs):
 assert a==["git","-C","/immutable-stock","show",REF+":"+FILE]
 return data["stock"]
try:
 subprocess.check_output=pinned_stock
 sys.argv=["accepted-FO.py","/immutable-stock","-"]
 sys.stdin=io.StringIO(json.dumps([data["fl"].decode(),data["fm"].decode()]))
 with redirect_stdout(io.StringIO()) as boot:
  exec(compile(data["fo"],"accepted-FO.py","exec"),env)
finally:
 subprocess.check_output=original;sys.argv=sysargs;sys.stdin=sysinput
accepted=boot.getvalue().encode()
assert len(accepted)==1164 and sha(accepted)=="6d3e602f38e3e089ca34a14f1e1b7865b0832e5c94bfb1330f00eb79240622ea"
I,old,compulsory,extra,marks,raw,offers=(env[k]for k in
 ("IE","old","force_by_block","extra","MARK","pure","offer"))
assert env["p"]==2221
assert marks=={436:1,438:0,439:1}
def rank_rel(rows,p=2221):
 piv={}
 for row in rows:
  row=[v%p for v in row]
  for j,u in sorted(piv.items()):
   k=row[j]
   if k:row=[(x-k*y)%p for x,y in zip(row,u)]
  j=next((i for i,x in enumerate(row)if x),None)
  if j is not None:
   a=pow(row[j],-1,p);piv[j]=[(a*x)%p for x in row]
 return len(piv)
def rank_ambient(rows,p=2221):
 a=[[v%p for v in x]for x in rows]; k=0
 for j in reversed(range(64)):
  if k==len(a):break
  i=next((i for i in range(k,len(a))if a[i][j]),None)
  if i is None:continue
  a[k],a[i]=a[i],a[k]
  u=a[k]; z=pow(u[j],-1,p)
  for t in range(k+1,len(a)):
   h=a[t][j]*z%p
   if h:a[t]=[(v-h*w)%p for v,w in zip(a[t],u)]
  k+=1
 return k
cert=json.loads(data["certificate"])
assert set(cert)=={"pair","middle","terminal"}
expected={
 "pair":((0,1),33,0,1,0,((41,),(45,)),42),
 "middle":((2,3,4),39,-2,1,252,((27,36,62),(27,36,64),(0,54,62)),76),
 "terminal":((5,6,7),42,-3,1,338,((0,45,45,64),(0,45,45,64),(27,27,47,64)),57),
}
check=[]
for key,(B,F,a,b,vsum,want,bound) in expected.items():
 c=cert[key]; assert tuple(c["block"])==B and len(compulsory[B])==F
 assert c["cost"]==bound
 N=I[B]; assert N==sorted(N) and len(N)==64*len(B)
 v=dict(zip(N,map(int,c["dual"]),strict=True))
 assert sum(v.values())==vsum
 cases=list(itertools.product(*extra[B]))
 assert len(cases)==(32 if key=="middle" else 1)
 V={(i,s):raw(i,s)for i in N for s in B if i not in marks or s==marks[i]}
 W={(i,s):offers(i,s)[0]for i,s in V}
 for z in cases:
  M=compulsory[B]|set(z); assert len(M)==F+len(z)
  cost=lambda i,s:int(i in M or s not in old[i])
  adj={(i,s):cost(i,s)-v[i] for i,s in V}
  assert (min(adj.values()),max(adj.values()))==(a,b)
  for rank,P in [(rank_rel,V),(rank_ambient,W)]:
   ladder=tuple(tuple(rank([P[i,s]for i in N if (i,s)in P and adj[i,s]<=t])
       for t in range(a,b))for s in B)
   assert ladder==want
   assert len(N)*b+vsum-sum(map(sum,ladder))==bound
 selection=dict(zip(N,map(int,c["assignment"]),strict=True))
 assert tuple(c["extra"]) in cases
 M=compulsory[B]|set(c["extra"])
 assert sum(i in M or s not in old[i]for i,s in selection.items())==bound
 assert all(pair in V for pair in selection.items())
 for s in B:
  rows=[i for i in N if selection[i]==s]
  assert len(rows)==rank_rel([V[i,s]for i in rows])==rank_ambient([W[i,s]for i in rows])==64
 print("AP28F",key,"covers",len(cases),"levels",tuple(range(a,b)),"potential",vsum,
       "ranks",want,"lower",bound,"local marked selector checked.")
 check.append(bound)
assert check==[42,76,57] and sum(check)==175
print("The checked selectors meet the isolated 2221 relaxation only, not a simultaneous all-prime graph.")

# Tight pair simultaneous obstruction: recompute coordinate supports in the
# chosen actual 2221 basis, not optimal-basis solver or prior SCC output.
def inverse(rows,p,reverse=False):
 n=len(rows); assert n==64
 a=[[v%p for v in row]+[int(i==j)for j in range(n)]for i,row in enumerate(rows)]
 for j in (reversed(range(n)) if reverse else range(n)):
  k=next((k for k in (range(j,-1,-1) if reverse else range(j,n))if a[k][j]),None)
  assert k is not None
  a[k],a[j]=a[j],a[k]
  u=[v*pow(a[j][j],-1,p)%p for v in a[j]];a[j]=u
  for i,v in enumerate(a):
   if i!=j and v[j]:a[i]=[(x-v[j]*y)%p for x,y in zip(v,u)]
 assert all(v[j]==int(i==j)for i,v in enumerate(a)for j in range(n))
 return [v[n:]for v in a]
def tight_menu(B,N,M,choice,V,reverse=False):
 p=2221; ordered={s:[i for i in N if choice[i]==s]for s in B}
 U={s:inverse([V[i,s] for i in ordered[s]],p,reverse)for s in B}
 cost=lambda i,s:int(i in M or s not in old[i])
 A={}; G={i:set()for i in N}; positive=[]
 for (i,s),v in V.items():
  column=[sum(x*y for x,y in zip(v,u))%p for u in zip(*U[s])]
  assert any(column)
  targets=[j for j,x in zip(ordered[s],column)if x]
  assert all(cost(i,s)-cost(j,s)>=0 for j in targets)
  A[i,s]=[j for j in targets if cost(i,s)==cost(j,s)]
  G[i].update(A[i,s])
  positive.extend((i,s,j) for j in targets if cost(i,s)-cost(j,s)==1)
 def endpoints(i):
  reached={i}; todo=[i]
  while todo:
   for j in G[todo.pop()]-reached:reached.add(j);todo.append(j)
  return reached
 reach={i:endpoints(i) for i in N}
 allowed={(i,s)for (i,s),Ais in A.items()if any(i in reach[j]for j in Ais)}
 assert set(choice.items())<=allowed
 exterior=tuple(tuple(i for i in N if i not in M and s in old[i] and (i,1-s) in allowed)for s in B)
 return exterior,A,positive,reach
B=(0,1);N=I[B];F=compulsory[B];h=cert["pair"]["simultaneousHall"]
choice=dict(zip(N,map(int,cert["pair"]["assignment"]),strict=True))
V={(i,s):raw(i,s)for i in N for s in B if i not in marks or s==marks[i]}
W={(i,s):offers(i,s)[0]for i,s in V}
T,*graph=tight_menu(B,N,F,choice,V)
U,*other=tight_menu(B,N,F,choice,W,reverse=True)
assert T==U==tuple(map(tuple,h["eligible"]))
assert tuple(map(len,T))==(38,12)
Z=h["hall"]; assert len(Z)==len(set(Z))==28 and set(Z)<=set(N)
permission=F|set(T[0])|set(T[1])
ranktuple=tuple(rank_rel([V[i,s]for i in Z if (i,s)in V and (i in permission or s in old[i])],3)for s in B)
independent=tuple(rank_ambient([W[i,s]for i in Z if (i,s)in W and (i in permission or s in old[i])],3)for s in B)
assert ranktuple==independent==tuple(h["sheetRanks"])==(13,14)
assert sum(ranktuple)<len(Z)
print("AP28F pair equality: tight 2221 exterior menu 38+12; same 28 names at 3 have sheet ranks 13+14.")
# At a pair budget of 43 a 2221 term either costs 42 with exactly
# one additional hidden moved name, or costs 43 with one positive
# permutation arrow. In the latter case its remaining arrows in the
# exceptional cycle follow one path in the zero-graph condensation.
base=set(T[0])|set(T[1])
def possible_menus(A,positive,reach):
 scc={i:min(j for j in reach[i] if i in reach[j])for i in N}
 edges={}
 for (i,s),Z in A.items():
  for j in Z:
   if scc[i]==scc[j]:continue
   mark=i if i not in F and i not in base and s not in old[i] else -1
   edges.setdefault(scc[i],{}).setdefault(scc[j],set()).add(mark)
 @lru_cache(None)
 def path(x,y):
  if x==y:return {()}
  out=set()
  for j,L in edges.get(x,{}).items():
   assert x!=j
   for P in path(j,y):
    for i in L:
     out.add(tuple(sorted(set(P)|({i}if i!=-1 else set()))))
  return out
 menus=set()
 for i,s,j in positive:
  mark={i} if i not in F and i not in base and s not in old[i] else set()
  for P in path(scc[j],scc[i]):menus.add(tuple(sorted(set(P)|mark)))
 for i in set(N)-F-base:menus.add((i,))
 return menus
menus=possible_menus(*graph)
assert menus==possible_menus(*other)
assert Counter(map(len,menus))=={0:1,1:45,2:8}
spec=cert["pair"]["onePositive"]
Z11,r11=spec["hall11"]; assert len(Z11)==27 and len(set(Z11))==27 and set(Z11)<=set(N)
def common_ranks(Z,P,K):
 x=tuple(rank_rel([V[i,s]for i in Z if (i,s)in V and (i in K or s in old[i])],P)for s in B)
 y=tuple(rank_ambient([W[i,s]for i in Z if (i,s)in W and (i in K or s in old[i])],P)for s in B)
 assert x==y
 return x
bad3=set();bad11=set();remaining=set()
for L in menus:
 K=F|base|set(L)
 if sum(common_ranks(Z,3,K))<len(Z):
  bad3.add(L);continue
 if sum(common_ranks(Z11,11,K))<len(Z11):
  assert common_ranks(Z11,11,K)==tuple(r11)==(12,14)
  bad11.add(L);continue
 remaining.add(L)
assert len(bad3)==48 and bad11==set(map(tuple,spec["failingAt11"])) and len(bad11)==5
assert remaining=={(122,297)}
sole=F|base|{122,297}
must={122,297}
for i,p,X,r in spec["required"]:
 assert i not in must and i not in F and set(X)<=set(N) and len(X)==len(set(X))
 assert common_ranks(X,p,sole-{i})==tuple(r)
 assert sum(r)<len(X)
 must.add(i)
assert must=={103,122,188,297,408}
U={s:[i for i in N if (i,s)in V and i not in F|must and s in old[i]]for s in B}
final=tuple(rank_rel([V[i,s]for i in U[s]])for s in B)
assert final==tuple(rank_ambient([W[i,s]for i in U[s]])for s in B)==tuple(spec["finalSafeRanks"])==(39,44)
assert len(N)-sum(final)==45
print("AP28F pair budget 43: 54 exact path menus, 48 cut at 3 and 5 at 11; sole extra pair (122, 297).")
print("Additional compulsory (103, 188, 408); final conditioned 2221 safe ranks (39, 44), requiring 45.")
print("AP28F arithmetic fixed-roster lower 177 = 44 + 76 + 57; two exact coordinate checks; no price assumption.")
