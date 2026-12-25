#!/usr/bin/env python3
"""AP28A: finite-prime lower support bound on the actual frozen FU comparison.
Standard library. Pass --stdin for exact UTF-8 fields stock, fo, fl, fm,
fu_checker, fu_certificate, certificate. Otherwise pass their seven filenames
in that order. No solver and no repository write.
"""
from pathlib import Path
import hashlib,sys,io,json,itertools
from contextlib import redirect_stdout
from collections import Counter
KEYS=("stock","fo","fl","fm","fu_checker","fu_certificate","certificate")
if sys.argv[1:]==["--stdin"]:
 data={k:t.encode()for k,t in json.load(sys.stdin).items()}
else:
 assert len(sys.argv)==8
 data={k:Path(v).read_bytes() for k,v in zip(KEYS,sys.argv[1:])}
assert set(data)==set(KEYS)
def digest(b):return hashlib.sha256(b).hexdigest()
pins={
 "stock":(13361,"80571d6e80b3860f414114492dea08ca07c07ae821c02c2e1538416a657351e6"),
 "fo":(7658,"8863e70bc9646a34b495a2473225353c5b6e37f5160fc398df4df4949259af57"),
 "fl":(11567,"17b3ff903571c1628cbb37b94a00a7a8f1ce4b5dd58f01ffe3f54b2cdb57db19"),
 "fm":(15115,"ef16d32ed4aff7b7bc73b7025740701ad1e3395364fa4f26c955ef629ab123c4"),
 "fu_checker":(9242,"5fbd562b022d8d340a60d6cedd07413fa975f9336a7f9e309203b0a27c267c13"),
 "fu_certificate":(6580,"b5ea43185c0bc904c42566599024529798795c71c1c6fb4e04fe94bfe29e41b6"),
 "certificate":(13931,"fb62778c4667d6ecdc840be9f5c331bbc2233727c89763295dbcbc29740a225b")}
for a,(n,s) in pins.items():assert (len(data[a]),digest(data[a]))==(n,s),a
oldargs,oldin=sys.argv,sys.stdin
sys.argv=["accepted-FU.py","--stdin"]
sys.stdin=io.StringIO(json.dumps({**{k:data[k].decode()for k in ("stock","fo","fl","fm")},
                                  "certificate":data["fu_certificate"].decode()}))
env={}
try:
 with redirect_stdout(io.StringIO()) as boot:exec(compile(data["fu_checker"],"accepted-FU.py","exec"),env)
finally:
 sys.argv,sys.stdin=oldargs,oldin
assert len(boot.getvalue().encode())==1366 and digest(boot.getvalue().encode())=="14737ca94b936cd9ab07475a76e5d6553156ec67f203a6a9f23152541db1d9ae"
f=env["f"];p=2221
assert f.p==p and f.MARK=={436:1,438:0,439:1}
# Independently verify the offer partition bounds; do not run the solver
# that found them. The accepted FU helpers supply exact stock and matrices.
make_sets, offer_columns, rank=(env[k]for k in ("make_sets","offer_columns","rank"))
raw=json.loads(data["certificate"])
records={tuple(x["choice"]):x for x in raw}
assert len(records)==len(raw)==31
B=(2,3,4);I=f.IE[B];F=set(f.force_by_block[B]); assert len(F)==39
tested=set(); endpoints=[]; counts=Counter(); capacities=Counter()
for choose in itertools.product(*f.extra[B]):
 M=F|set(choose)
 assert len(M)==44
 U=make_sets(B,M)
 d=len(I)-sum(rank([f.pure(i,s)for i in U[s]])for s in B)
 capacities[d]+=1
 if choose not in records:
  assert d==76 and d>=75
  counts[d]+=1
  continue
 tested.add(choose)
 rec=records[choose]
 A,C,dd=offer_columns(B,M,U)
 assert d==dd==rec["d"] and set(A)==set(C)
 X={tuple(e)for e in rec["first"]}; assert len(X)==len(rec["first"]) and X<=A.keys()
 Y=set(A)-X
 ac=rank([A[k]for k in sorted(X)]);bc=rank([C[k]for k in sorted(Y)])
 assert (ac,bc)==tuple(rec["split"]) and len(A)==rec["count"]
 r=ac+bc; assert r<d
 lower=2*d-r
 counts[lower]+=1
 if lower==75:endpoints.append(choose)
 assert lower>=75
assert tested==set(records)
assert capacities=={71:1,72:5,73:10,74:10,75:5,76:1}
assert counts=={75:4,76:13,77:12,78:3}
assert endpoints==[(3,41,42,269,295),(3,41,42,269,302),(17,41,42,269,295),(17,41,42,269,302)]
print("AP28A middle: all 32 exact two-prime pair choices, 31 explicit split bounds and one capacity-only.")
print("AP28A middle d counts",sorted(capacities.items()),"certified lower count distribution",sorted(counts.items()))
print("AP28A at middle 75 only these pair choices survive:",endpoints)
T=(5,6,7);F=set(f.force_by_block[T])
D=[i for i in f.IE[T]if i not in F and f.old[i]==(2,5,6)]
E=[i for i in f.IE[T]if i not in F and f.old[i]==(0,4,7)]
Z=[i for i in D if f.typ(i)in (5,6)]
N=sorted(set(D)-set(Z))
assert tuple(map(len,(F,Z,N,E)))==(42,86,16,48)
S={5:Z,6:Z,7:E}
assert [rank([f.pure(i,s)for i in S[s]])for s in T]==[42,42,41]
A,C,d=offer_columns(T,F,S,Z,N)
rec=env["records"]["terminal-51"]
X={tuple(e)for e in rec["unreachable"]};Y=set(A)-X
assert d==67 and len(A)==286 and set(C)==set(A) and X<=A.keys()
assert (rank([A[e]for e in sorted(X)]),rank([C[e]for e in sorted(Y)]))==(56,6)
assert {i for i,s in X if i in N}==set(N)
assert {(i,s)for i,s in X if i in Z}=={(i,7)for i in Z}
assert len({i for i,s in X if i in F})==38
assert all(i in F or i in N or i in Z for i,s in X)
assert all((i in F or i in E) and s in (5,6)for i,s in Y)
co=set(env["cof"](lambda i:f.pure(i,7),E,p))
assert len(co)==14 and {i for i,s in Y if i in E}==set(E)-co
rel={36:1,84:2,220:2,292:1,428:1,476:1}
assert set(rel)<=set(E) and set(rel)&co=={84,428}
assert all(sum(a*f.pure(i,7)[j]for i,a in rel.items())%3==0 for j in range(64))
print("AP28A terminal: the same fixed quotient has dimension 67; old split gives 56+6=62.")
print("AP28A terminal first part uses 38 compulsory names, all 16 other D names, all 86 cylinder offers; second part rank 6.")
print("AP28A terminal 56 forces zero other-D changes and all excess E deletions to be coloops; exact p=3 relation",tuple(rel))
print("AP28A exact fixed-roster arithmetic lower 42+75+56=173 at 2,7,2221; no price hypothesis.")
