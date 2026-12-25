#!/usr/bin/env python3
"""Replay AP28F pair44 path cover and the first exact profile screens.

Read a JSON object with UTF-8 strings stock, fo, fl, fm, lower_checker,
lower_certificate, lower_transcript, certificate, closure_checker and
closure_certificate. No optimizer is executed.
"""
from collections import Counter
from contextlib import redirect_stdout
from functools import lru_cache
import hashlib,io,itertools,json,sys
D=json.load(sys.stdin)
assert set(D)=={"stock","fo","fl","fm","lower_checker","lower_certificate","lower_transcript","certificate","closure_checker","closure_certificate"}
def sha(t):return hashlib.sha256(t.encode()).hexdigest()
pins={
 "lower_checker":"0c3a6ca0644659ddfc640a1c538433eac37c9aab59f8f3f5f6ca26768ccb71e1",
 "lower_certificate":"5ba6ac4a3fac8f3b357d6cbd0216038ed4300778dd471b3fc7dae5aa91efb38d",
 "lower_transcript":"f34240a3c975dafc6e73ecca92e4d6c928d88922f0a05e344c1fafbb86b77895",
 "certificate":"5c581a139c015f7a3f881ee3dd9c49797ba2e80b674163f91b7d21ad2f9eab00",
 "closure_checker":"5f397b0813c1ef965a5cb5300c440019a8f384d940e985fae9d99ed02c343f44",
 "closure_certificate":"0a85a79ca3874653e2f5db75885763df0b17a88e7eab8781834f7d99eb77c124",
}
for k,h in pins.items():assert sha(D[k])==h,k
prior={}; args=sys.argv; inp=sys.stdin
try:
 sys.argv=["accepted-177.py","--stdin"]
 sys.stdin=io.StringIO(json.dumps({**{k:D[k]for k in ("stock","fo","fl","fm")},
                                  "certificate":D["lower_certificate"]}))
 with redirect_stdout(io.StringIO()) as boot:
  exec(compile(D["lower_checker"],"accepted-177.py","exec"),prior)
finally:
 sys.argv=args;sys.stdin=inp
assert boot.getvalue()==D["lower_transcript"] and len(D["lower_transcript"].encode())==902
keys=("N","F","B","base","marks","old","V","W","rank_rel","rank_ambient","common_ranks")
N,F,B,base,marks,old,V,W,rank_rel,rank_ambient,common_ranks=(prior[k]for k in keys)
assert B==(0,1) and len(base)==50 and len(F)==33
@lru_cache(None)
def cached_ranks(Z,p,K):return prior["common_ranks"](Z,p,set(K))
def common_ranks(Z,p,K):return cached_ranks(tuple(Z),p,tuple(sorted(set(Z)&K)))
def overcover(A,positive,reach):
 scc={i:min(j for j in reach[i] if i in reach[j])for i in N}
 edges={}
 for (i,s),Z in A.items():
  for j in Z:
   if scc[i]==scc[j]:continue
   tag=i if i not in F and i not in base and s not in old[i] else -1
   edges.setdefault(scc[i],{}).setdefault(scc[j],set()).add(tag)
 @lru_cache(None)
 def path(x,y):
  if x==y:return {frozenset()}
  return {P|({i}if i!=-1 else set())
          for j,L in edges.get(x,{}).items() for P in path(j,y) for i in L}
 # Exact compression to component endpoints plus the optional label.
 P={(scc[i],scc[j],i if i not in F and i not in base and s not in old[i] else -1)
    for i,s,j in positive}
 assert len(P)==589
 one={L|({x}if x!=-1 else set())for u,v,x in P for L in path(v,u)}
 profiles=set(one)|{frozenset()}
 # The 42-cost term has at most two hidden actual moves. A 43-cost term
 # has one positive cycle and at most one hidden actual move.
 hidden=set(N)-F-base-set(marks)
 for i in hidden:
  profiles.add(frozenset({i}))
  profiles.update(L|{i} for L in one)
 profiles.update(frozenset(I)for I in itertools.combinations(sorted(hidden),2))
 # Two positive arrows can occur on different cycles.
 profiles.update(L|R for L in one for R in one)
 # Or on the same cycle: their two zero returns travel successive
 # paths in the zero-graph condensation. Incompatible paths only
 # enlarge the cover, and no disjointness assumption is used.
 for a,b,x in P:
  for c,d,y in P:
   L=path(b,c)
   if not L:continue
   R=path(d,a)
   if not R:continue
   Y={z for z in (x,y)if z!=-1}
   profiles.update(l|r|Y for l in L for r in R)
 assert Counter(map(len,profiles))=={0:1,1:42,2:861,3:304,4:6}
 return {tuple(sorted(x))for x in profiles}
profiles=overcover(*prior["graph"])
assert profiles==overcover(*prior["other"]) and len(profiles)==1214
schema=json.loads(D["certificate"])
assert set(schema)=={"wholeMenu11","surviving"}
fixed=prior["cert"]["pair"]["onePositive"]
wounds=[(3,prior["cert"]["pair"]["simultaneousHall"]["hall"]),(11,fixed["hall11"][0])]
wounds.extend((p,Z)for i,p,Z,r in fixed["required"])
direct={}; condition={}; remaining={}
for L in sorted(profiles):
 allowed=F|base|set(L)
 def smaller(p,Z,K):return sum(common_ranks(Z,p,K))<len(Z)
 for p,Z in wounds:
  if smaller(p,Z,allowed):
   direct[L]=p
   break
 else:
  required=set(L)
  for p,Z in wounds:
   for i in (set(Z)&allowed)-F:
    if smaller(p,Z,allowed-{i}):required.add(i)
  M=F|required
  U={s:[i for i in N if (i,s)in V and i not in M and s in old[i]]for s in B}
  r=tuple(rank_rel([V[i,s]for i in U[s]])for s in B)
  assert r==tuple(rank_ambient([W[i,s]for i in U[s]])for s in B)
  if len(N)-sum(r)>44:condition[L]=r
  else:remaining[L]=[list(L),sorted(required),list(r)]
assert Counter(direct.values())=={3:967,11:181}
assert len(condition)==41 and len(remaining)==25
cuts=set(); w=schema["wholeMenu11"]; Z=w["Z"]; r=w["r"]
assert len(Z)==len(set(Z))==28 and set(Z)<=set(N) and r==[13,14]
for L in w["profiles"]:
 L=tuple(L);assert L in remaining and L not in cuts
 assert common_ranks(Z,11,F|base|set(L))==tuple(r)
 assert sum(r)<len(Z)
 cuts.add(L)
assert len(cuts)==10
survive={L:rec for L,rec in remaining.items()if L not in cuts}
assert [survive[L]for L in sorted(survive)]==sorted(schema["surviving"])
assert len(survive)==15
print("AP28F pair 44 two-arrow cover: 1214 paths/hidden-label profiles in both exact coordinate systems.")
print("Five literal Hall sets remove 1148; forced-name safe ranks remove 41; whole-menu 11 cuts remove 10.")
closure={}
exec(compile(D["closure_checker"],"accepted-closure.py","exec"),closure)
payload=json.loads(D["closure_certificate"])
stats=closure["verify"](payload,survive,N,F,base,V,old)
assert stats==closure["verify"](payload,survive,N,F,base,W,old)
assert stats=={"FORCE":77,"HALL":3,"TIGHT":3,"WEIGHT":12}
print("All 15 conditional menus close: 77 forced moves, 12 weighted contradictions, and 3 smaller tight menus with Hall contradictions.")
print("AP28F exact fixed-roster arithmetic lower 178 = 45 + 76 + 57 at 2,3,7,11,2221 in the original coordinates.")
print("Pair 44 is impossible; the already verified AP28A paid witness supplies the matching original upper.")
