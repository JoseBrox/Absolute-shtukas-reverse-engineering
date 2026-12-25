#!/usr/bin/env python3
"""AP27FU: finite-prime signed lower bound from saturated matched sheet ranks.

Standard library. Run with (checkout, accepted FO verifier, accepted FL
verifier, exact FM coefficient file, min-max certificate JSON), or with --stdin receiving a JSON
object with stock, fo, fl, fm, certificate UTF-8 strings. No files modified.
"""
import hashlib, io, itertools, json, subprocess, sys
from contextlib import redirect_stdout
from pathlib import Path
from types import SimpleNamespace
REF="d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e"
STOCK=REF+":computations/three-original-pattern-blocks/verify.js"
PINS={
 "stock":(13361,"80571d6e80b3860f414114492dea08ca07c07ae821c02c2e1538416a657351e6"),
 "fo":(7658,"8863e70bc9646a34b495a2473225353c5b6e37f5160fc398df4df4949259af57"),
 "fl":(11567,"17b3ff903571c1628cbb37b94a00a7a8f1ce4b5dd58f01ffe3f54b2cdb57db19"),
 "fm":(15115,"ef16d32ed4aff7b7bc73b7025740701ad1e3395364fa4f26c955ef629ab123c4")}
if sys.argv[1:]==["--stdin"]:
 data={k:t.encode()for k,t in json.load(sys.stdin).items()}
 certificate=data.pop("certificate")
else:
 assert len(sys.argv)==6
 stock=subprocess.check_output(["git","-C",sys.argv[1],"show",STOCK])
 data=dict(zip(("stock","fo","fl","fm"),[stock]+[Path(x).read_bytes()for x in sys.argv[2:5]]))
 certificate=Path(sys.argv[5]).read_bytes()
def sha(b):return hashlib.sha256(b).hexdigest()
assert len(certificate)==6580 and sha(certificate)=="b5ea43185c0bc904c42566599024529798795c71c1c6fb4e04fe94bfe29e41b6"
records=json.loads(certificate); records={x["label"]:x for x in records}
assert len(records)==8
assert set(data)==set(PINS)
for k,(n,s) in PINS.items():
 assert len(data[k])==n and sha(data[k])==s,k
orig=subprocess.check_output
def pinned_stock(a,*args,**kw):
 assert a==["git","-C","/immutable-stock","show",STOCK]
 return data["stock"]
fo={}
try:
 subprocess.check_output=pinned_stock
 sys.argv=["accepted-FO.py","/immutable-stock","-"]
 sys.stdin=io.StringIO(json.dumps([data["fl"].decode(),data["fm"].decode()]))
 with redirect_stdout(io.StringIO()) as boot:exec(compile(data["fo"],"accepted-FO.py","exec"),fo)
finally:subprocess.check_output=orig
out=boot.getvalue().encode()
assert len(out)==1164 and sha(out)=="6d3e602f38e3e089ca34a14f1e1b7865b0832e5c94bfb1330f00eb79240622ea"
f=SimpleNamespace(**fo);p=2221
assert f.p==p and f.safe_caps==[86,121,141]
def linear_basis(rows,p):
 b={}
 for row in rows:
  v=[x%p for x in row]
  for j,u in sorted(b.items()):
   c=v[j]
   if c: v=[(a-c*d)%p for a,d in zip(v,u)]
  j=next((k for k,x in enumerate(v)if x),None)
  if j is not None:
   a=pow(v[j],-1,p)
   b[j]=[(a*x)%p for x in v]
 return b
def rank(rows,p=p):
 return len(linear_basis(rows,p))
def make_sets(B,M):
 return {s:[i for i in f.IE[B]if i not in M and s in f.old[i] and (i not in f.MARK or f.MARK[i]==s)]for s in B}
def cof(V,J,p):
 A=[V(i)for i in J];r=rank(A,p)
 return [i for k,i in enumerate(J)if rank(A[:k]+A[k+1:],p)<r]
def dot(v,l):
 return sum(v[j]*a for j,a in l.items())%p
B=(2,3,4);W={17,41,42,269,302}
M=f.force_by_block[B]|W
assert len(M)==44 and W==set(f.winner[0])
U=make_sets(B,M)
assert [len(U[s])for s in B]==[52,47,49]
crit={3:[240,467],4:[39,231,280,295]}
lam_rel={8:2141,9:1292,10:280,11:1461,12:363,13:1800,14:2061,15:117,
 24:1292,25:900,26:2141,27:1169,28:1800,29:2024,30:363,31:1553,
 40:280,41:2141,42:1241,43:439,44:2061,45:363,46:560,47:701,
 56:1461,57:1169,58:439,59:1664,60:117,61:1553,62:701,63:1}
lam_amb={8:317,9:544,10:1,12:544,13:1431,14:317,24:544,25:1431,26:317,
 28:1431,29:543,30:544,40:1,41:317,42:1107,44:317,45:544,46:1}
def ambient(i,s):return f.offer(i,s)[0]
for mode,V,l in [("raw relative",f.pure,lam_rel),("ambient normalized",ambient,lam_amb)]:
 assert [rank([V(i,s)for i in U[s]])for s in B]==[39,42,40]
 assert rank([V(i,2)for i in sorted(set(U[2])|M)])==63
 assert l and all(dot(V(i,2),l)==0 for i in set(U[2])|M)
 for s in (3,4):
  assert [i for i in U[s]if dot(V(i,2),l)]==crit[s]
  assert all(i in cof(lambda i:V(i,s),U[s],p) for i in crit[s])
 print("FU",mode,"safe ranks 39/42/40; sheet-2 hull rank 63; critical coloops",(crit[3],crit[4]))
print("FU middle >=72 from exact 2/7/2221; first >=42 and last >=51; arithmetic total >=165.")
R3={93:2,101:2,349:1,357:1,469:1}
R5={93:2,101:4,349:1,357:2,469:1}
Erel={36:1,84:2,220:2,292:1,428:1,476:1}
def check_reln(rel,V,J,t,ess):
 assert set(rel)<=set(J) and rel
 assert all(sum(a*V(i)[j]for i,a in rel.items())%t==0 for j in range(64))
 assert len(J)-rank([V(i)for i in J],t)==1
 c=cof(V,J,p)
 assert sorted(set(rel)&set(c))==ess
 return sorted(set(rel)-set(c))
assert check_reln(R3,lambda i:f.pure(i,2),U[2],3,[469])==[93,101,349,357]
assert check_reln(R5,lambda i:f.pure(i,2),U[2],5,[469])==[93,101,349,357]
L=[i for i in f.IE[(5,6,7)]if i not in f.force_by_block[(5,6,7)] and f.old[i]==(0,4,7)]
assert len(L)==48 and rank([f.pure(i,7)for i in L])==41
q=check_reln(Erel,lambda i:f.pure(i,7),L,3,[84,428])
assert q==[36,220,292,476]
print("FU at terminal=51, prime 3 forces at least one of",tuple(q),"to change among the seven E losses.")
print("FU at middle=71 screen, primes 3/5 similarly force a change in",(93,101,349,357),"(the 2221 obstruction supersedes this case).")

# Independent finite certificate replay: only use exact vector ranks on
# supplied split sets, not matroid-intersection optimality or its search.
def field_reduce(row,b,p):
 v=[x%p for x in row]
 for j,u in sorted(b.items()):
  c=v[j]
  if c:v=[(a-c*d)%p for a,d in zip(v,u)]
 return v
def annihilator(rows,n,p):
 b=linear_basis(rows,p); out=[]
 for k in sorted(set(range(n))-set(b)):
  v=[0]*n;v[k]=1
  for j,u in sorted(b.items(),reverse=True):
   v[j]=-sum(a*c for a,c in zip(u[j+1:],v[j+1:]))%p
  assert all(sum(a*c for a,c in zip(r,v))%p==0 for r in rows)
  out.append(v)
 assert len(out)+len(b)==n
 return out
def offer_columns(B,mandatory,S,Z=(),N=()):
 # From here offer means pure least-multiplied RAW relative vector.
 W={s:linear_basis([f.pure(i,s)for i in S[s]],p)for s in B}
 free={s:[k for k in range(64)if k not in W[s]]for s in B}
 menus={}; chunks={}; shift=0
 for i in sorted(set(mandatory)|set(N)):
  menus[i]=B if i in mandatory else (5,6)
  chunks[i]=(shift,[1]);shift+=1
 for s in B:
  if Z and s!=7:continue
  J=S[s]
  rows=[f.pure(i,s)for i in J]
  relations=annihilator(list(map(list,zip(*rows))),len(J),p)
  for j,i in enumerate(J):
   c=[x[j]for x in relations]
   if not any(c) or i in f.MARK:continue
   assert i not in chunks
   chunks[i]=(shift,c);menus[i]=tuple(t for t in B if t!=s)
  shift+=len(relations)
 if Z:
  for j,i in enumerate(Z):
   chunks[i]=(shift,[1,j]);menus[i]=(7,)
  shift+=2
 A={};C={}
 for i,(l,k)in chunks.items():
  column=[0]*shift;column[l:l+len(k)]=k
  for s in menus[i]:
   lifted=field_reduce(f.pure(i,s),W[s],p)
   q=[lifted[j]for j in free[s]]
   if not any(q):continue
   A[i,s]=column
   C[i,s]=[y for t in B for y in (q if t==s else [0]*len(free[t]))]
 assert shift==sum(map(len,free.values()))
 return A,C,shift
def split_check(label,B,mandatory,S,Z=(),N=()):
 A,C,n=offer_columns(B,mandatory,S,Z,N)
 record=records[label]; X={tuple(e)for e in record["unreachable"]}
 assert len(X)==len(record["unreachable"]) and X<=A.keys()
 Y=set(A)-X
 assert set(A)==set(C) and len(A)==record["totalOffers"]
 a=rank([A[k]for k in sorted(X)])
 b=rank([C[k]for k in sorted(Y)])
 assert (a,b)==(record["unreachableRank"],record["reachableRank"]) and a+b<n
 print("FU split",label,"offers",len(A),"ranks",a,b,"sum",a+b,"target",n)
 return a+b
# At exactly 72 all still admissible choices of compulsory pair marks:
# total safe rank is >=120. Without W (winner), 120 forces saturation.
audited_alternatives={}
F=f.force_by_block[B]
for pair_choice in itertools.product(*f.extra[B]):
 C=set(pair_choice)
 if C==W:continue
 V=make_sets(B,F|C)
 rr={s:rank([f.pure(i,s)for i in V[s]])for s in B}
 cap=sum(rr.values())
 if cap<120:continue
 assert cap==120
 E=frozenset(C)
 H=[f.pure(i,2)for i in sorted(set(V[2])|F|C)]
 for s in (3,4):
  col=cof(lambda i:f.pure(i,s),V[s],p)
  H.extend(f.pure(i,2)for i in V[s]if i not in col)
 audited_alternatives[E]=rank(H)
assert len(audited_alternatives)==5
survivors=[choice for choice,x in audited_alternatives.items()if x==64]
assert survivors==[frozenset(W-{302}|{295})]
assert sum(x==63 for x in audited_alternatives.values())==4
print("FU middle=72: all 32 compulsory pair choices screened, 26 below cap 120, four further annihilated, seven split certificates including six winner donors.")
alt=set(survivors[0]); M=F|alt
assert split_check("middle-72-alternative-295",B,M,make_sets(B,M))==69
for i in (240,467,39,231,280,295):
 M=F|W|{i}
 S=make_sets(B,M)
 assert sum(rank([f.pure(j,s)for j in S[s]])for s in B)==120
 assert split_check("middle-72-winner-extra-"+str(i),B,M,S)==69
T=(5,6,7)
F=set(f.force_by_block[T])
D=[i for i in f.IE[T]if i not in F and f.old[i]==(2,5,6)]
E=[i for i in f.IE[T]if i not in F and f.old[i]==(0,4,7)]
Z=[i for i in D if f.typ(i) in (5,6)]
N=sorted(set(D)-set(Z))
assert len(F)==42 and len(N)==16 and len(Z)==86 and len(E)==48
S={5:Z,6:Z,7:E}
assert [rank([f.pure(i,s)for i in S[s]])for s in T]==[42,42,41]
assert split_check("terminal-51",T,F,S,Z,N)==62
print("FU true arithmetic lower 42+73+52=167 at 2/7/2221, regardless of real price.")
