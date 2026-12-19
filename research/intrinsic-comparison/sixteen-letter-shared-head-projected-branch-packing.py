from fractions import Fraction as Q
from itertools import product, permutations
labels=range(1,16); hs=range(1,8)
dot=lambda x,y:(x&y).bit_count()%2
I=[tuple(+ (i==j) for j in range(8)) for i in range(8)]
zero=(0,)*8
comb={x:[I[y] for y in hs if dot(x,y)] if x<8 else [tuple([1]+[-dot(x^8,y) for y in hs])] for x in labels}
def unique_eq(M,b):
 A=[list(map(Q,v))+[Q(t)] for v,t in zip(M,b)]
 j=0
 for i in range(8):
  l=next((k for k in range(j,len(A)) if A[k][i]),None)
  if l is None:return None
  A[l],A[j]=A[j],A[l];u=A[j][i];A[j]=[w/u for w in A[j]]
  for k in range(len(A)):
   if k==j:continue
   u=A[k][i]
   if u:A[k]=[w-u*t for w,t in zip(A[k],A[j])]
  j+=1
 if any(row[-1] for row in A[8:]):return None
 return tuple(row[-1] for row in A[:8])
E={}
for x,k in product(labels,repeat=2):
 if not dot(x,k):continue
 M=[]
 if x>=8:
  C=[w for l in labels if not dot(l,k) for w in comb[l]]
  row=unique_eq(comb[x]+C,[1]+[0]*len(C))
  assert row is not None
  E[x,k]=[[a*z for z in comb[x][0]] for a in row]
 else:
  xs=[y for y in hs if dot(x,y)]
  for y in xs:
   high=comb[x]
   low_miss=[I[z] for z in hs if not dot(x,z) and any(not dot(k,l) and dot(l,z) and not dot(l,y) for l in hs)]
   outer=[comb[l][0] for l in labels if l>=8 and not dot(k,l)]
   row=unique_eq(high+low_miss+outer,[v[y] for v in high]+[0]*(len(low_miss)+len(outer)))
   assert row is not None
   M.append((y,row))
  E[x,k]=[[next((a[i] for j,a in M if j==z),0) for z in range(8)] for i in range(8)]
 assert all(Q(v).denominator==1 for row in E[x,k] for v in row)
 E[x,k]=[tuple(map(int,row)) for row in E[x,k]]
def apply(M,v):return tuple(sum(a*b for a,b in zip(v,col)) for col in zip(*M))
def member(x,v):
 if x<8:return v[0]==0 and all(not v[y] or dot(x,y) for y in hs)
 return v==tuple(v[0]*a for a in comb[x][0])
checked=0
for (x,k),e in E.items():
 assert all(member(x,w) for w in e) and all(apply(e,w)==w for w in comb[x])
 assert all(member(l,apply(e,w)) for l in labels if not dot(l,k) for w in comb[l])
 for (y,l),f in E.items():
  if dot(k,y) or dot(l,x):continue
  assert [apply(e,v) for v in f]==[apply(f,v) for v in e]
  checked+=1
print('independent exact comb natural retractions',len(E),'ordered compatible e pairs',checked)

from itertools import product
import json,subprocess,sys
def unitrows(R, order):
 V=[list(v) for v in R];j=0;P=[]
 for b in order:
  i=next((k for k in range(j,len(V)) if abs(V[k][b])==1),None)
  if i is None:
   assert not any(v[b] for v in V[j:]),('nonunit base pivot',b)
   continue
  V[j],V[i]=V[i],V[j]
  if V[j][b]==-1:V[j]=[-x for x in V[j]]
  for k,v in enumerate(V):
   if k==j:continue
   c=v[b]
   if c:V[k]=[x-c*y for x,y in zip(v,V[j])]
  P.append(b);j+=1
 return V[:j],P
def ntunit(A): # exact inverse, vectors in A are columns
 T=list(map(list,zip(*A)))
 R,P=unitrows([v+list(I[j]) for j,v in enumerate(T)],range(8))
 assert P==list(range(8))
 return [v[8:] for v in R]
def tau(a,b,i):return a^(b if a&i else 0)
def pullm(m):
 pos=(m&-m); A=[]; power=1
 for x in [1,2,4,8]:
  if x==pos:A.append(8)
  else:
   A.append(power+(8 if x&m else 0));power*=2
 def g(l):
  z=0
  for i,t in enumerate(A):
   if l>>i&1:z^=t
  return z
 return g
def tensor(a,b):return tuple(x*y for x in a for y in b)
def minus(a,b):return tuple(x-y for x,y in zip(a,b))

from itertools import combinations as choose
def det3(w):
 return sum((-1)**sum(p[i]>p[j] for i,j in choose(range(3),2))*
  w[0][p[0]]*w[1][p[1]]*w[2][p[2]] for p in permutations(range(3)))
triples=list(choose(range(8),3))
slots={t:i for i,t in enumerate(triples)}
def ext(a,b,c):
 return [det3([[v[j] for j in T] for v in (a,b,c)]) for T in triples]
def adapted(g):
 es=[E[g(h),next(k for k in labels if all(dot(k,g(l))==bool(l&h) for l in labels))] for h in [1,2]]
 A=[];words=[]
 for w in range(4):
  U=[]
  for a in I:
   for j,e in enumerate(es):
    b=apply(e,a)
    a=b if w>>j&1 else minus(a,b)
   U.append(a)
  V,P=unitrows(U,range(8));A.extend(V);words.extend([w]*len(P))
 Q0=ntunit(A)
 for i,a in enumerate(A):
  for j,e0 in enumerate(es):
   assert apply(e0,a)==(tuple(a) if words[i]>>j&1 else zero)
 def coord(v):
  return tuple(sum(a*b for a,b in zip(w,v)) for w in Q0)
 cuts={}; A0={}; coords={}
 for l in labels:
  t=g(l);r=2 if t<8 else 1
  B=(I if t<8 else [comb[t][0]]+I[1:])
  X=[j for j in hs if dot(j,t)] if t<8 else [0]
  P0=[sum(j in X for j in T)>=r for T in triples]
  P=[ext(*(coord(B[j]) for j in T)) for T,yes in zip(triples,P0) if yes]
  V=ntunit(B)
  AoverB=[[sum(x*y for x,y in zip(row,a)) for row in V] for a in A]
  # dual membership equations on adapted wedges (raw coordinate projection in mark-adapted basis).
  annih=[]
  for t2,yes in zip(triples,P0):
   if yes:continue
   annih.append([det3([[AoverB[a][j] for j in t2] for a in s]) for s in triples])
  assert all(not sum(a*b for a,b in zip(u,v)) for u in P for v in annih)
  assert len(P) in [21,28]
  cuts[l]=P; A0[l]=annih;coords[l]=X
 signs=[sum(h for h,i in [(1,0),(2,1)] if sum(bool(words[j]&h) for j in T)>=(2 if g(h)<8 else 1)) for T in triples]
 # Natural wedge projector is exactly occupation-quota test for adapted lattice.
 for h in [1,2]:
  assert sum(bool(s&h) for s in signs)==len(cuts[h])
  assert all(not a or signs[j]&h for u in cuts[h] for j,a in enumerate(u))
 return A,words,signs,cuts,A0

from collections import Counter

from math import gcd,lcm
def prim(a):
 if not a:return a
 u=gcd(*a.values())
 if a[min(a)]<0:u=-u
 return {j:x//u for j,x in a.items()} if u!=1 else a
def qrow(rows,d):
 out={}
 for row in rows:
  a={j:x for j,x in enumerate(row) if x}
  while a:
   j=min(a)
   if j not in out:out[j]=prim(a);break
   B=out[j];u=B[j];v=a[j];g=gcd(u,v);u//=g;v//=g
   if u!=1:a={j:x*u for j,x in a.items()}
   for j,x in B.items():
    y=a.get(j,0)-v*x
    if y:a[j]=y
    elif j in a:del a[j]
   a=prim(a)
 return out
def qnull(rows,d):
 M=qrow(rows,d);P=sorted(M,reverse=True);U=[]
 for j in range(d):
  if j in M:continue
  x=[Q(0)]*d;x[j]=Q(1)
  for p in P:x[p]=-sum((a*x[k] for k,a in M[p].items() if k!=p),Q(0))/M[p][p]
  z=lcm(*(c.denominator for c in x));U.append([int(c*z) for c in x])
 return U
def dotz(a,b):return sum(x*y for x,y in zip(a,b))
import random
from collections import Counter
H=[1,2,4]
Partner={1:[3,5],2:[3],4:[5]}
L=range(1,16)
def aw(g):
 es=[E[g(h),next(k for k in L if all(dot(k,g(l))==bool(l&h) for l in L))] for h in H]
 A=[];words=[]
 for w in range(8):
  U=[]
  for a in I:
   for h,e in zip(H,es):
    b=apply(e,a);a=b if w&h else minus(a,b)
   U.append(a)
  W,P=unitrows(U,range(8));A.extend(W);words.extend([w]*len(P))
 Q0=ntunit(A)
 def coord(v):return tuple(dotz(w,v) for w in Q0)
 cuts={};Am={}
 for l in L:
  t=g(l);B0=I if t<8 else [comb[t][0]]+I[1:]
  yes=[j and dot(j,t) for j in range(8)] if t<8 else [int(j==0) for j in range(8)]
  cuts[l]=[coord(v) for v,c in zip(B0,yes) if c]
  U=ntunit(B0)
  Am[l]=[tuple(dotz(w,a) for a in A) for w,c in zip(U,yes) if not c]
  assert all(not dotz(v,w) for v,w in product(cuts[l],Am[l]))
 assert all(sum(bool(w&h) for w in words)==len(cuts[h]) for h in H)
 return dict(d=8,cuts=cuts,ann=Am,word=words,A=A)
C={x:dict(aw(pullm(x)),mode=('C',x)) for x in L}
def modelhom(S,T,h,pure=False):
 V=[(a,b) for a,b in product(range(8),repeat=2) if not S['word'][a]&h and T['word'][b]&h and S['word'][a]&T['word'][b]==S['word'][a] and (not pure or T['word'][b]==S['word'][a]|h)]
 E=[]
 for l in L:
  if l&h:continue
  for u,v in product(S['cuts'][l],T['ann'][l]):
   R=[u[a]*v[b] for a,b in V]
   if any(R):E.append(R)
 return [[(a,b,x) for (a,b),x in zip(V,z) if x] for z in qnull(E,len(V))]
def add(x,y,z=1):
 a={}
 for s,t,c in x+y if z==1 else x+[(s,t,z*c) for s,t,c in y]:
  a[s,t]=a.get((s,t),0)+c
 return [(*k,x) for k,x in sorted(a.items()) if x]
def sc(A,x):return [(a,b,x*c) for a,b,c in A if x*c]
def comp(A,B):
 X={}
 for a,b,v in A:
  for c,d,w in B:
   if b==c:X[a,d]=X.get((a,d),0)+v*w
 return [(*x,c) for x,c in sorted(X.items()) if c]
def act(f,v,n=8):
 a=[0]*n
 for s,t,x in f:a[t]+=v[s]*x
 return a
def ker(S,h,p):
 B=S['cuts'][p]
 T=[i for i,w in enumerate(S['word']) if w&h]
 M=list(zip(*[[b[i] for i in T] for b in B]))
 return [[sum(x*v[j] for x,v in zip(z,B)) for j in range(8)] for z in qnull(M,len(B))]
def deficiency(S,T,h,p,f):
 K=ker(S,h,p)
 tags=[j for j,w in enumerate(T['word']) if w&h]
 B,P=unitrows([[x if w&h else 0 for x,w in zip(v,T['word'])] for v in T['cuts'][p]],tags)
 F=[j for j in tags if j not in P]
 assert len(F)==len(K)
 out=[]
 for v in K:
  a=act(f,v)
  for t,b in zip(P,B):
   if a[t]:a=[x-a[t]*y for x,y in zip(a,b)]
  out.append([a[i] for i in F])
 return out
def determinant(M,p=None):
 A=[[Q(x) if p is None else int(x)%p for x in v] for v in M];d=1
 n=len(A)
 for i in range(n):
  t=next((k for k in range(i,n) if A[k][i]),None)
  if t is None:return 0
  if t!=i:A[t],A[i]=A[i],A[t];d=-d
  z=A[i][i];d*=z
  for a in range(i+1,n):
   if A[a][i]:
    c=A[a][i]/z if p is None else A[a][i]*pow(z,-1,p)
    for k in range(i+1,n):
     x=A[a][k]-c*A[i][k];A[a][k]=x if p is None else x%p
 return int(d) if p is None else d%p
from types import SimpleNamespace
G=SimpleNamespace()
exec("from itertools import product, permutations, combinations as choose\nfrom collections import Counter, defaultdict\nfrom functools import reduce\nfrom fractions import Fraction as Q\nfrom math import gcd,lcm\nimport random,json,time\nV=range(1,16); pts=[0,1,2,4,8]; edges={pts[a]^pts[b]:(a,b) for a,b in choose(range(5),2)}\nI4=[tuple(int(i==j) for j in range(4)) for i in range(4)]\ni0=tuple(range(16)); two=list(choose(range(4),2)); H42=(((1,2),(4,8)))\ndef xor(xs):return reduce(lambda x,y:x^y,xs,0)\ndef dot(a,b):return (a&b).bit_count()%2\ndef lin(F):return tuple(xor(F[j] for j in range(4) if x>>j&1) for x in range(16))\ndef comp(g,h):return tuple(g[x] for x in h)\ndef span(A):return {xor(C) for j in range(len(A)+1) for C in choose(A,j)}\ndef GLs():return [lin((a,b,c,d)) for a in V for b in V if b!=a for c in V if c not in span((a,b)) for d in V if d not in span((a,b,c))]\nHead=[lin((a,b,4,8)) for a,b in permutations([1,2,3],2)]\nTail=[lin((1,2,c,d)) for c,d in permutations([4,8,12],2)]\nHT=[comp(h,t) for h,t in product(Head,Tail)]\ndef symmetry(F):\n out=[]\n for p in permutations(range(5)):\n  u=lin(tuple(pts[p[0]]^pts[p[i]] for i in range(1,5)))\n  if {u[x] for x in F}==set(F):out.append(u)\n return out\ndef reps(F):\n G=set(GLs()); S=symmetry(F);out=[]\n while G:\n  g=min(G)\n  orbit={comp(a,comp(g,b)) for a,b in product(S,HT)}\n  G-=orbit;out.append((g,len(orbit)))\n return out\ndef evec(l):\n a,b=edges[l];return tuple((j==b)-(j==a) for j in range(1,5))\ndef apply(M,v):return tuple(sum(a*b for a,b in zip(w,v)) for w in zip(*M))\ndef sub(a,b):return tuple(x-y for x,y in zip(a,b))\ndef unitrows(R, order):\n V=[list(v) for v in R];j=0;P=[]\n for b in order:\n  i=next((k for k in range(j,len(V)) if abs(V[k][b])==1),None)\n  if i is None:\n   assert not any(v[b] for v in V[j:]),('nonunit base pivot',b)\n   continue\n  V[j],V[i]=V[i],V[j]\n  if V[j][b]==-1:V[j]=[-x for x in V[j]]\n  for k,v in enumerate(V):\n   if k==j:continue\n   c=v[b]\n   if c:V[k]=[x-c*y for x,y in zip(v,V[j])]\n  P.append(b);j+=1\n return V[:j],P\ndef matinv(A):\n d=len(A);T=list(map(list,zip(*A)))\n R,P=unitrows([v+[int(j==k) for k in range(d)] for j,v in enumerate(T)],range(d))\n assert P==list(range(d))\n return list(map(tuple,zip(*[v[d:] for v in R])))\ndef wedge(a,b):return tuple(a[i]*b[j]-a[j]*b[i] for i,j in two)\ndef model(g,k,F):\n es=[]\n for h in [1,2]:\n  l=g[h]\n  if l not in edges:es.append(I4 if l in F else [(0,)*4]*4)\n  else:\n   v=evec(l);q=next(t for t in V if all(dot(t,g[x])==bool(x&h) for x in V))\n   a=sum(dot(q,pts[j+1])*v[j] for j in range(4));assert abs(a)==1\n   es.append([tuple(x*a*dot(q,pts[j+1]) for x in v) for j in range(4)])\n A=[];words=[]\n for w in range(4):\n  U=[]\n  for a in I4:\n   for j,e in enumerate(es):\n    b=apply(e,a);a=b if w>>j&1 else sub(a,b)\n   U.append(a)\n  W,_=unitrows(U,range(4));A.extend(W);words.extend([w]*len(W))\n IA=matinv(A)\n d=4 if k==1 else 6\n tags=words if k==1 else [words[i]|words[j] for i,j in two]\n mark={};ann={}\n for l in V:\n  acted=g[l]\n  Std=[tuple(int(a==b) for b in range(d)) for a in range(d)]\n  if acted not in edges:\n   mark[l]=Std if acted in F else []\n   ann[l]=[] if acted in F else Std\n  else:\n   v=evec(acted);p=next(i for i,c in enumerate(v) if abs(c)==1)\n   B=[v]+[w for j,w in enumerate(I4) if j!=p]\n   C=[apply(IA,b) for b in B]; D=matinv(C)\n   if k==1:\n    mark[l]=[C[0]]; ann[l]=list(map(tuple,zip(*D)))[1:]\n   else:\n    BB=[wedge(C[i],C[j]) for i,j in two];DD=list(zip(*matinv(BB)))\n    mark[l]=BB[:3];ann[l]=DD[3:]\n  assert all(not sum(a*b for a,b in zip(v,w)) for v,w in product(mark[l],ann[l]))\n assert all(sum(bool(m&h) for m in tags)==len(mark[h]) for h in [1,2])\n return {'d':d,'tags':tags,'mark':mark,'ann':ann,'g':g,'A':A}\ndef p3row(words,d,p=3):\n B={}\n for v in words:\n  x=[a%p for a in v]\n  for j in range(d):\n   if not x[j]:continue\n   if j not in B:\n    z=pow(x[j],-1,p);B[j]=[a*z%p for a in x];break\n   c=x[j];x=[(a-c*b)%p for a,b in zip(x,B[j])]\n return B\ndef qrow(rows,d):\n B={}\n for v in rows:\n  x=list(map(Q,v))\n  for j in range(d):\n   if not x[j]:continue\n   if j not in B:\n    t=x[j];B[j]=[a/t for a in x];break\n   c=x[j];x=[a-c*b for a,b in zip(x,B[j])]\n return B\ndef qnull(rows,d):\n B=qrow(rows,d);P=sorted(B.keys(),reverse=True);U=[]\n for j in range(d):\n  if j in B:continue\n  x=[Q(0)]*d;x[j]=Q(1)\n  for p in P:x[p]=-sum(a*b for a,b in zip(B[p][p+1:],x[p+1:]))\n  z=lcm(*(c.denominator for c in x));U.append([int(c*z) for c in x])\n return U\ndef det(A):\n M=[list(map(Q,v)) for v in A];ans=Q(1)\n for j in range(len(M)):\n  r=next((i for i in range(j,len(M)) if M[i][j]),None)\n  if r is None:return 0\n  if r!=j:M[r],M[j]=M[j],M[r];ans=-ans\n  u=M[j];p=u[j];ans*=p\n  for v in M[j+1:]:\n   if v[j]:\n    c=v[j]/p\n    for i in range(j,len(M)):v[i]-=c*u[i]\n return ans\ndef basisproj(M,l,h):\n return [tuple(x if w&h else 0 for x,w in zip(v,M['tags'])) for v in M['mark'][l]]\ndef Pkernel(M,h):\n P=basisproj(M,3,h);X=M['mark'][3];d=M['d']\n K=qnull(list(zip(*P)),len(X))\n return [apply(X,u) for u in K]\ndef coords(M,l,h):\n return [j for j,w in enumerate(M['tags']) if w&h]\ndef arrow(S,T,h):\n # One-way repair between adapted word spaces, with exact constraints for both actual K.\n d=S['d'];vars=[(a,b) for a,b in product(range(d),repeat=2) if not S['tags'][a]&h and T['tags'][b]&h and S['tags'][a]&T['tags'][b]==S['tags'][a]]\n E=[]\n for i,l in product([1,2],V):\n  if l&i:continue\n  for u,v in product(S['mark'][l],T['ann'][l]):\n   R=[u[a]*v[b] if (S['tags'][a]^T['tags'][b])&i else 0 for a,b in vars]\n   if any(R):E.append(R)\n return vars,qnull(E,len(vars))\ndef applyArrow(a,vars,v,d):\n w=[0]*d\n for (s,t),c in zip(vars,a):w[t]+=v[s]*c\n return w\ndef arrange(S,T,h,seed):\n vars,K=arrow(S,T,h);K0=Pkernel(S,h);ij=coords(T,3,h)\n PB,Pv=unitrows([v for v in basisproj(T,3,h)],ij)\n free=[i for i in ij if i not in Pv];r=len(free)\n assert r==len(K0)\n Ts=[]\n for a in K:\n  B=[]\n  for u in K0:\n   v=applyArrow(a,vars,u,S['d'])\n   for j,w in zip(Pv,PB):\n    if v[j]:v=[a-v[j]*b for a,b in zip(v,w)]\n   B.extend(v[j] for j in free)\n  Ts.append(B)\n if not r:return {}\n if not any(map(any,Ts)):return None\n rng=random.Random(seed)\n poss=[[int(j==i) for j in range(len(K))] for i in range(len(K))]\n if len(K)<=6:poss+=list(product([0,1,-1],repeat=len(K)))\n else:poss+=([rng.choice([0,1,-1]) for _ in K] for _ in range(150))\n for U in poss:\n  if not any(U):continue\n  M=[sum(a*v[j] for a,v in zip(U,Ts)) for j in range(r*r)]\n  z=det([M[j:j+r] for j in range(0,r*r,r)])\n  if abs(z)==1:\n   return {x:c for j,x in enumerate(vars) if (c:=sum(a*v[j] for a,v in zip(U,K)))}\n return None\ndef scan(k,F):\n Reps=reps(F)\n print('degree',k,'template stabilizer',len(symmetry(F)),'double reps',len(Reps),'orbit sum',sum(v for g,v in Reps),flush=True)\n counts=Counter(); failures=[]; witnesses=[]\n for g,mul0 in Reps:\n  gs=[comp(g,h) for h in Head]; models=[model(u,k,F) for u in gs]\n  statuses=tuple(sorted(len(models[0]['mark'][l]) for l in [1,2,3]))\n  ok=[]\n  for a,S in enumerate(models):\n   for h in [1,2]:\n    if len(S['mark'][3])<=len(S['mark'][h]):continue\n    tau=lin((h^(3^h),2,4,8) if h==1 else (1,h^(3^h),4,8))\n    b=gs.index(comp(gs[a],tau));T=models[b]\n    x=arrange(S,T,h,seed=1000*a+h);ok.append((a,b,h,x))\n  how='good' if all(x is not None for a,b,h,x in ok) else 'fail'\n  counts[statuses,how]+=1\n  if how=='fail':failures.append((g[1],g[2],g[4],g[8],statuses,[(a,b,h) for a,b,h,x in ok if x is None]))\n  else:witnesses.append((tuple(g[u] for u in [1,2,4,8]),mul0,ok))\n print('counts',counts,flush=True)\n print('failures',failures,flush=True)\n return witnesses,failures\n\ndef full_case(k,F,L,witness=None,extra=None,report=False,globalN=None):\n g=lin(L)\n gs=[comp(g,h) for h in Head]; T=[model(u,k,F) for u in gs];d=T[0]['d']\n rankType=tuple(sorted(len(T[0]['mark'][l]) for l in [1,2,3]))\n N={};traces=[]\n for a,S in enumerate(T):\n  for h in [1,2]:\n   if globalN is not None or len(S['mark'][3])<=len(S['mark'][h]):continue\n   tau=lin((h^(3^h),2,4,8) if h==1 else (1,h^(3^h),4,8))\n   b=gs.index(comp(gs[a],tau));M=T[b]\n   A=arrange(S,M,h,seed=1000*a+h) if witness is None else {(u,v):x for u,v,x in witness[a,b]}\n   assert A is not None\n   for (u,v),x in A.items():\n    assert not S['tags'][u]&h and M['tags'][v]&h and S['tags'][u]&M['tags'][v]==S['tags'][u]\n    N[a*d+u,b*d+v]=x\n   traces.append((a,b,h,A))\n if extra:\n  for (a,b),A in extra.items():\n   for (u,v),x in A.items():\n    assert T[a]['tags'][u]==0 and T[b]['tags'][v]==3\n    N[a*d+u,b*d+v]=x\n if globalN is not None:\n  for a,b,x in globalN:\n   assert T[a//d]['tags'][a%d]!=T[b//d]['tags'][b%d]\n   assert T[a//d]['tags'][a%d]&T[b//d]['tags'][b%d]==T[a//d]['tags'][a%d]\n   N[a,b]=x\n def act(v):\n  w=[0]*(6*d)\n  for (a,b),c in N.items():w[b]+=v[a]*c\n  return w\n def E(h,v):return [a if T[j//d]['tags'][j%d]&h else 0 for j,a in enumerate(v)]\n def U(v):return [a+b for a,b in zip(v,act(v))]\n def Ui(v):\n  a=act(v);b=act(a)\n  return [x-y+z for x,y,z in zip(v,a,b)]\n def q(h,v):return Ui(E(h,U(v)))\n def lift(s,w):return [0]*(s*d)+list(w)+[0]*((5-s)*d)\n # Strict word raise gives N^3=0, check every actual column to verify conjugator and four-unit type.\n nonlin=[0,0,0];norm=0\n for j in range(6*d):\n  v=[int(a==j) for a in range(6*d)]\n  a=act(v);b=act(a)\n  assert not any(act(b)) and Ui(U(v))==v\n  nonlin[0]+=any(b);nonlin[1]+=any(act(E(1,a)));nonlin[2]+=any(act(E(2,a)))\n  assert q(1,q(2,v))==q(2,q(1,v))\n  for h in [1,2]:\n   w=q(h,v)\n   assert E(h,w)==w and q(h,w)==w\n   if E(h,v)==v:assert w==v\n bad=[]\n checked=0\n for h,l,s in product([1,2],V,range(6)):\n  if l&h:continue\n  for v in T[s]['mark'][l]:\n   Qv=q(h,lift(s,v))\n   for t in range(6):\n    for w in T[t]['ann'][l]:\n     u=sum(v*w0 for v,w0 in zip(w,Qv[d*t:d*(t+1)]))\n     if u:bad.append((h,l,s,t,u))\n     checked+=1\n if not bad:\n  res=[]\n  for h in [1,2]:\n   B=[]\n   for s in range(6):\n    for v in T[s]['mark'][3]:\n     w=q(h,lift(s,v));B.append([a for j,a in enumerate(w) if T[j//d]['tags'][j%d]&h])\n   assert len(B)==len(B[0])\n   res.append([len(B),int(det(B))])\n  passed=all(abs(x[1])==1 for x in res)\n else:passed=False;res=[]\n return {'rep':L,'rankType':rankType,'arrows':[[a,b,[[u,v,x] for (u,v),x in A.items()]] for a,b,h,A in traces],'extra':[[a,b,[[u,v,x] for (u,v),x in A.items()]] for (a,b),A in (extra or {}).items()],'nonlinear':nonlin,'bad':bad[:30],'badTotal':len(bad),'result':res,'passed':passed,'checks':checked}\n\n\n",G.__dict__)
from itertools import product, permutations

def zpivot(R,d):
    B=[list(map(int,x)) for x in R];u=0
    for j in range(d):
        r=next((k for k in range(u,len(B)) if B[k][j]),None)
        if r is None:continue
        B[u],B[r]=B[r],B[u]
        for k in range(u+1,len(B)):
            while B[k][j]:
                c=B[u][j]//B[k][j]
                B[u]=[a-c*b for a,b in zip(B[u],B[k])]
                B[u],B[k]=B[k],B[u]
        if B[u][j]<0:B[u]=[-a for a in B[u]]
        u+=1
    return list(map(tuple,B[:u]))
def integral_inverse(A):
    n=len(A);B=[list(map(Q,z))+[Q(i==j) for j in range(n)] for i,z in enumerate(A)]
    for j in range(n):
        k=next(k for k in range(j,n) if B[k][j]);B[j],B[k]=B[k],B[j]
        b=B[j][j];B[j]=[x/b for x in B[j]]
        for k in range(n):
            if k!=j and B[k][j]:
                b=B[k][j];B[k]=[x-b*y for x,y in zip(B[k],B[j])]
    U=[v[n:] for v in B]
    assert all(x.denominator==1 for v in U for x in v)
    return [tuple(map(int,v)) for v in U]

def graph3(g,k,F,dual=False):
 es=[]
 for h in H:
  l=g[h]
  if l not in G.edges:es.append(G.I4 if l in F else [(0,)*4]*4)
  else:
   v=G.evec(l);q=next(t for t in V0 if all(dot(t,g[x])==bool(x&h) for x in V0))
   z=sum(dot(q,G.pts[j+1])*v[j] for j in range(4));assert abs(z)==1
   es.append([tuple(x*z*dot(q,G.pts[j+1]) for x in v) for j in range(4)])
 A=[];W=[]
 for w in range(8):
  U=[]
  for a in G.I4:
   for j,e in enumerate(es):
    b=G.apply(e,a);a=b if w>>j&1 else G.sub(a,b)
   U.append(a)
  B=zpivot(U,4);A.extend(B);W.extend([w]*len(B))
 IA=integral_inverse(A)
 d=4 if k==1 else 6
 tags=W if k==1 else [W[i]|W[j] for i,j in G.two]
 mark={};ann={}
 for l in V0:
  acted=g[l]
  Std=[tuple(int(a==b) for b in range(d)) for a in range(d)]
  if acted not in G.edges:
   mark[l]=Std if acted in F else []
   ann[l]=[] if acted in F else Std
  else:
   v=G.evec(acted);p=next(i for i,c in enumerate(v) if abs(c)==1)
   B=[v]+[w for j,w in enumerate(G.I4) if j!=p]
   C0=[G.apply(IA,b) for b in B]; D=G.matinv(C0)
   if k==1:mark[l]=[C0[0]]; ann[l]=list(map(tuple,zip(*D)))[1:]
   else:
    BB=[G.wedge(C0[i],C0[j]) for i,j in G.two];DD=list(zip(*G.matinv(BB)))
    mark[l]=BB[:3];ann[l]=DD[3:]
 if dual:tags,mark,ann=[7^x for x in tags],ann,mark
 return dict(d=d,word=tags,cuts=mark,ann=ann,mode=('G',g),A=A)
V0=range(1,16)
def whole_units(A):
 for h in H:
  T=[i for i,w in enumerate(A['word']) if w&h]
  for l in Partner[h]:
   M=[[v[i] for i in T] for v in A['cuts'][l]]
   if len(M)!=len(T) or abs(determinant(M))!=1:return False
 return True
def purehom(S,T,h,src,tgt):
 V=[(a,b) for a,b in product(range(S['d']),range(T['d'])) if S['word'][a]==src and T['word'][b]==tgt]
 E=[]
 for l in L:
  if l&h:continue
  for u,v in product(S['cuts'][l],T['ann'][l]):
   R=[u[a]*v[b] for a,b in V]
   if any(R):E.append(R)
 return [[(a,b,x) for (a,b),x in zip(V,z) if x] for z in qnull(E,len(V))]
pairs8=list(product(range(8),repeat=2))
triples8=list(choose(range(8),3))
def tensor(a,b):return tuple(x*y for x in a for y in b)
def wedge3(a,b,c):return tuple(det3([[v[j] for j in T] for v in [a,b,c]]) for T in triples8)
def functor(m,kind,dual=False):
 A=C[m]['A']; B1=ntunit(A);g=pullm(m)
 mks,anns={},{}
 slots=pairs8 if kind=='OR' else triples8
 t0=tensor if kind=='OR' else wedge3
 for l in L:
  t=g(l); B=I if t<8 else [comb[t][0]]+I[1:]
  yes=[j and dot(j,t) for j in range(8)] if t<8 else [int(j==0) for j in range(8)]
  occ=1 if kind=='OR' or t>=8 else 2
  U=[tuple(dotz(w,b) for w in B1) for b in B]
  V=[tuple(dotz(w,a) for a in A) for w in ntunit(B)]
  mks[l]=[t0(*(U[i] for i in T)) for T in slots if sum(bool(yes[i]) for i in T)>=occ]
  anns[l]=[t0(*(V[i] for i in T)) for T in slots if sum(bool(yes[i]) for i in T)<occ]
 W=[sum(h for h in H if sum(bool(C[m]['word'][i]&h) for i in T)>=(1 if kind=='OR' or g(h)>=8 else 2)) for T in slots]
 if dual:W,mks,anns=[7^x for x in W],anns,mks
 return dict(d=len(W),word=W,cuts=mks,ann=anns,mode=('OR',m))
# FULL strict coupled Hom first. Only the resulting basis is projected.
def sparseKernel(A,n):
 B={}
 for v in A:
  while v:
   j=min(v)
   if j not in B:B[j]=prim(v);break
   R=B[j]; a,b=R[j],v[j];g=gcd(a,b);a//=g;b//=g
   if a!=1:v={k:a*x for k,x in v.items()}
   for k,x in R.items():
    c=v.get(k,0)-b*x
    if c:v[k]=c
    elif k in v:del v[k]
   v=prim(v)
 J=sorted(B,reverse=True)
 for j in range(n):
  if j in B:continue
  x={j:Q(1)}
  for p in J:
   z=-sum(t*x.get(k,0) for k,t in B[p].items() if k!=p)/B[p][p]
   if z:x[p]=z
  q=lcm(*(c.denominator for c in x.values()))
  yield {k:int(v*q) for k,v in x.items()}
def strictproj(S,T,h,src,tgt,bout=None):
 P=[(a,b) for a,b in product(range(S['d']),range(T['d'])) if not S['word'][a]&h and T['word'][b]&h and S['word'][a]&T['word'][b]==S['word'][a]]
 sel={i for i,(a,b) in enumerate(P) if S['word'][a]==src and T['word'][b]==tgt and (bout is None or b==bout)}
 if not sel:return []
 pos={w:i for i,w in enumerate(P)}
 def rows():
  for l in L:
   if l&h:continue
   XX=[[(i,x) for i,x in enumerate(v) if x] for v in S['cuts'][l]]
   YY=[[(j,y) for j,y in enumerate(u) if y] for u in T['ann'][l]]
   for a,b in product(XX,YY):
    R={pos[i,j]:x*y for i,x in a for j,y in b if (i,j) in pos}
    if R:yield R
 return [[(*P[i],x) for i,x in z.items() if i in sel] for z in sparseKernel(rows(),len(P)) if any(i in sel for i in z)]
def iviu(U,V,h,j,out,M):
 if not U or not V:return (0,0,0)
 vi=[[sum(x for a,b,x in v if a==i and b==out) for i in range(M['d'])] for v in V]
 ui=[[sum(x for a,b,x in u if b==i and a==j) for i in range(M['d'])] for u in U for j in range(8)]
 iv,iu=len(qrow(vi,M['d'])),len(qrow(ui,M['d']))
 return iv,iu,len(qrow([[sum(a*b for a,b in zip(u,v)) for u in ui] for v in vi],len(ui)))
def search(candidates,label):
 edges=[(1,2,6),(1,4,7)]
 count=0;rows=[]
 for Z,M in candidates:
  count+=1
  for h,j,out in edges:
   for s,t in [(h,j),(j,h)]:
    V=strictproj(M,C[7^h^j],t,s,h|j,out)
    if not V:continue
    U=strictproj(C[7],M,s,0,s)
    if not U:continue
    iv,iu,p=iviu(U,V,h,j,out,M)
    if p:
     rows.append((h,j,Z,s,iv,iu,p))
 for h,j,out in edges:
  B=[z for z in rows if z[:2]==(h,j)]
  print('full coupled calibration routes',label,h,j,'count',len(B),'middle bilinear rank sum',sum(z[-1] for z in B),flush=True)
  if B:print('full details',B if len(B)<100 else B[:20],flush=True)
 expected={'graph2':(8,8),'OR':(2,2),'graph1':(0,0),'quota':(0,0),'three coordinate rows':(0,0)}
 assert tuple(sum(z[-1] for z in rows if z[:2]==(h,j)) for h,j,out in edges)==expected[label]
 return rows
def jointproj(S,T,src,tgt,bout=None):
 P=[(a,b) for a,b in product(range(S['d']),range(T['d'])) if S['word'][a]!=T['word'][b] and S['word'][a]&T['word'][b]==S['word'][a]]
 sel={i for i,(a,b) in enumerate(P) if S['word'][a]==src and T['word'][b]==tgt and (bout is None or b==bout)}
 if not sel:return []
 pos={w:j for j,w in enumerate(P)}
 def rows():
  for h,l in product(H,L):
   if l&h:continue
   XX=[[(i,x) for i,x in enumerate(v) if x] for v in S['cuts'][l]]
   YY=[[(j,y) for j,y in enumerate(u) if y] for u in T['ann'][l]]
   for a,b in product(XX,YY):
    R={pos[i,j]:x*y for i,x in a for j,y in b if (i,j) in pos and (S['word'][i]^T['word'][j])&h}
    if R:yield R
 return [[(*P[i],x) for i,x in z.items()] for z in sparseKernel(rows(),len(P)) if any(i in sel for i in z)]
def project(A,S,T,a0,b0,bt=None):
 return [[(a,b,x) for a,b,x in f if S['word'][a]==a0 and T['word'][b]==b0 and (bt is None or b==bt)] for f in A]
def scan_joint(candidates):
 F0={}
 for name,Z,M in candidates:
  for h,j,out in [(1,2,6),(1,4,7)]:
   for s,t in [(h,j),(j,h)]:
    vv=jointproj(M,C[7^h^j],s,h|j,out)
    if not vv:continue
    V=project(vv,M,C[7^h^j],s,h|j,out)
    uu=jointproj(C[7],M,0,s)
    if not uu:continue
    U=project(uu,C[7],M,0,s)
    iv,iu,r=iviu(U,V,h,j,out,M)
    if r:
     F0.setdefault(name,[]).append((h,j,Z,s,iv,iu,r))
 return F0
opts={}
for m,h in product(L,H):
 if not m&h or m==h:continue
 P=[r for r in Partner[h] if not dot(m,r)]
 a=modelhom(C[m],C[m^h],h,True);poss=[]
 for z in product([-1,0,1],repeat=len(a)):
  x=[]
  for a0,c in zip(a,z):x=add(x,a0,c)
  if all(abs(determinant(deficiency(C[m],C[m^h],h,p,x)))==1 for p in P):poss.append(x)
 opts[m,h]=poss
def ordinary_basis(S,T,h,src,tgt):
 return jointproj(S,T,src,tgt)
def spanfit(A,B):
 K=sorted(set(B).union(*(set(x) for x in A)))
 R=qnull([[int(Z.get(v,0)) for Z in A+[B]] for v in K],len(A)+1)
 for x in R:
  if x[-1]:
   u=[Q(-x[i],x[-1]) for i in range(len(A))]
   if all(z.denominator==1 for z in u):return list(map(int,u))
def square(top,h,j):
 U=[(comp(top[h],a),a) for a in opts[7^h,j]]
 V=[(comp(top[j],b),b) for b in opts[7^j,h]]
 return [(add(u,v,-1),a,b) for u,a in U for v,b in V]
def delta(S,T,A,h):
 return [(a,b,x) for a,b,x in A if (S['word'][a]^T['word'][b])&h]
def dictblocks(v,S,M,T,V):
 return { (s,t,a,b):x for s,t in [(1,2),(1,4)] for a,b,x in
 add(comp(delta(S,M,v,s),delta(M,T,V,t)),comp(delta(S,M,v,t),delta(M,T,V,s)),-1) }
def extract(M,V,U,p):
 def trans(X):
  C0={}
  for j,W in V.items():
   for k,x in dictblocks(X,C[7],M,C[6^j],W).items():C0[(j,)+k]=x
  return C0
 cols=[trans(u) for u in U]
 native=6^p
 seen={}
 for ba in product(*(opts[7,h] for h in H)):
  top=dict(zip(H,ba))
  K=[(a,b) for z,a,b in square(top,1,native) if not z]
  if not K:continue
  for res,a,b in square(top,1,p):
   if not res:continue
   ky=str(res)
   if ky in seen and seen[ky] is None:continue
   rhs={(p,1,p,s,t):-x for s,t,x in res}
   choice=spanfit(cols,rhs)
   seen[ky]=choice
   if choice is not None:
    X=[]
    for u,x in zip(U,choice):X=add(X,u,x)
    assert trans(X)==rhs
    edges={(7,h):top[h] for h in H}
    edges[6,native],edges[7^native,1]=K[0]
    edges[6,p],edges[7^p,1]=a,b
    # q2-q4 is not required in the two-overlap gate being packed.
    edges[3,4]=opts[3,4][0] if (3,4) in opts else []
    edges[5,2]=opts[5,2][0] if (5,2) in opts else []
    for k,W in opts.items():
     if k[0]<=7 and k not in edges: edges[k]=[] if [] in W else W[0]
    return edges,X,res
 return None
def check_packet(branches,M,V):
 # They share exactly ONE original helper. Each branch's exit is labelled and targeted
 # to only its own comb slice; any cross effect is checked, not assumed.
 b=len(branches);X=[C[m] for _ in branches for m in range(1,8)]+[M]
 off=[0]
 for x in X:off.append(off[-1]+x['d'])
 Nd=off[-1]; tags=[x for Z in X for x in Z['word']]
 pulse={h:[] for h in H}
 for r,(p,(edges,U0,res)) in enumerate(branches):
  for (m,h),v in edges.items():
   if m>7:continue
   for a,c,x in v:pulse[h].append((56*r+8*(m-1)+a,56*r+8*((m^h)-1)+c,x))
  for h in H:
   for a,c,x in delta(C[7],M,U0,h):pulse[h].append((56*r+48+a,off[-2]+c,x))
   for a,c,x in delta(M,C[6^p],V[p],h):pulse[h].append((off[-2]+a,56*r+8*((6^p)-1)+c,x))
 for dual in [False,True]:
  WW=[7^x for x in tags] if dual else tags
  q={h:add([(a,a,1) for a,w in enumerate(WW) if w&h],[(t,s,-c) for s,t,c in pulse[h]] if dual else pulse[h]) for h in H}
  assert all(comp(q[h],q[h])==q[h] for h in H)
  assert all(comp(q[1],q[j])==comp(q[j],q[1]) for j in [2,4])
  key='ann' if dual else 'cuts';key2='cuts' if dual else 'ann'
  checks=0
  for h,l,s in product(H,L,range(len(X))):
   if l&h:continue
   for v in X[s][key][l]:
    U=act(q[h],[0]*off[s]+list(v)+[0]*(Nd-off[s+1]),Nd)
    for t,M0 in enumerate(X):
     for a in M0[key2][l]:
      assert not dotz(U[off[t]:off[t+1]],a),(dual,h,l,s,t)
      checks+=1
  proj=[]
  d0=56*b
  for h in H:
   ids=[i for i in range(d0) if WW[i]&h]
   for l in Partner[h]:
    rows=[]
    for s in range(len(X)-1):
     for v in X[s][key][l]:
      u=act(q[h],[0]*off[s]+list(v)+[0]*(Nd-off[s+1]),Nd)
      rows.append([u[i] for i in ids])
    d=determinant(rows)
    assert len(rows)==len(ids) and abs(d)==1
    proj.append((h,l,len(ids),d))
  print('exact marked shared-head sign branch packet',b,Nd,dual,checks,proj,'ambient head/partner ranks',[sum(len(T[key][j]) for T in X) for j in [1,2,4,3,5]],flush=True)
 verAlt(X,pulse,tags,off)
 return pulse
def std_param(Z):
 return [[z for z in K] for K in Z]

def IAlt(n):
 return [tuple(int(i==j) for j in range(n)) for i in range(n)]
def dotAlt(v,w):return sum(x*y for x,y in zip(v,w))
def TAlt(A):return list(zip(*A))
def MAlt(A,B):return [tuple(dotAlt(v,w) for w in zip(*B)) for v in A]
def invAlt(A):
 n=len(A);B=[list(map(Q,v+w)) for v,w in zip(map(tuple,A),IAlt(n))]
 for i in range(n):
  j=next(j for j in range(i,n) if B[j][i]);B[i],B[j]=B[j],B[i]
  r=B[i][i];B[i]=[x/r for x in B[i]]
  for k in range(n):
   if k==i or not B[k][i]:continue
   r=B[k][i];B[k]=[x-r*y for x,y in zip(B[k],B[i])]
 C=[tuple(w[n:]) for w in B]
 assert all(x.denominator==1 for v in C for x in v)
 return [tuple(map(int,v)) for v in C]
def gd(A,x):return A[0]*(x&1>0)^A[1]*(x&2>0)^A[2]*(x&4>0)^A[3]*(x&8>0)
def signsA(x,y):return ((x&y).bit_count()&1)
def fcombAlt(normal):
 t=1;A=[]
 for h in (1,2,4,8):
  if h==normal&-normal:A.append(8)
  else:A.append(t|(8 if h&normal else 0));t*=2
 return A
def weAlt(u,v):return tuple(u[i]*v[j]-u[j]*v[i] for i in range(len(u)) for j in range(i+1,len(u)))
def tenAlt(u,v):return tuple(x*y for x in u for y in v)
def rawAlt(X):
 def combbasis(x):
  if x<8:
   return IAlt(8),[0]+[signsA(x,y) for y in range(1,8)]
  return [(1,)+tuple(-signsA(x^8,y) for y in range(1,8))]+IAlt(8)[1:],[1]+[0]*7
 k=X['mode'][0]
 if k in ['C','OR']:
  m=X['mode'][1];gp=fcombAlt(m)
  def b(l):return combbasis(gd(gp,l))
  W=X['A'] if k=='C' else [tenAlt(u,v) for u in C[m]['A'] for v in C[m]['A']]
 else:
  gr=X['mode'][1];vert=(0,1,2,4,8);bb=[(0,)*4]+IAlt(4)
  def b(l):
   ll=gr[l];EE=[(i,j) for i in range(5) for j in range(i+1,5) if vert[i]^vert[j]==ll]
   if not EE:return IAlt(6),[int(ll in (13,14,15))]*6
   a,c=EE[0];v=tuple(bb[a][i]-bb[c][i] for i in range(4));t=next(i for i,x in enumerate(v) if abs(x)==1)
   E=[v]+[w for j,w in enumerate(IAlt(4)) if j!=t]
   return [weAlt(u,w) for i,u in enumerate(E) for w in E[i+1:]],[1]*3+[0]*3
  A=X['A'];W=[weAlt(u,v) for i,u in enumerate(A) for v in A[i+1:]]
 inv=TAlt(invAlt(W));eff=(k=='G')
 if eff:W,inv=inv,W
 d={}
 for l in range(1,16):
  M,key=b(l);N=TAlt(invAlt(M))
  if k=='OR':
   P=[bool(a or b) for a in key for b in key]
   M=[tenAlt(u,v) for u in M for v in M];N=[tenAlt(u,v) for u in N for v in N];key=P
  G0=[v for j,v in enumerate(M) if key[j]];H0=[v for j,v in enumerate(N) if not key[j]]
  if eff:G0,H0=H0,G0
  d[l]=(G0,H0)
 return W,inv,d
def alt_det(A):
 n=len(A);A=[list(map(Q,a)) for a in A]
 if any(len(a)!=n for a in A):raise ValueError('not square independent determinant')
 D=Q(1)
 for i in range(n):
  j=next((k for k in range(i,n) if A[k][i]),None)
  if j is None:return 0
  if i!=j:A[i],A[j]=A[j],A[i];D=-D
  q=A[i][i];D*=q
  for k in range(i+1,n):
   if not A[k][i]:continue
   t=A[k][i]/q
   for l in range(i,n):A[k][l]-=t*A[i][l]
 return D
def verAlt(packet,pulses,ww,off):
 from collections import defaultdict
 nd=off[-1];di=[rawAlt(T) for T in packet]
 def actA(sparse,v):
  w=defaultdict(int)
  for a,b,x in sparse:
   if v.get(a,0):w[b]+=v[a]*x
  return {a:x for a,x in w.items() if x}
 def productA(A,B):
  dx=defaultdict(int);BB=defaultdict(list)
  for a,b,x in B:BB[a].append((b,x))
  for a,b,x in A:
   for c,y in BB[b]:dx[a,c]+=x*y
  return {k:x for k,x in dx.items() if x}
 def slices(A,r,s):
  return [(a,b,x) for a,b,x in A if r[0]<=a<r[1] and s[0]<=b<s[1]]
 o=(off[-2],off[-1])
 if off[-2]==112:
  for a in ((0,56),(56,112)):
   b=(56,112) if a[0]==0 else (0,56)
   for i,j in product(H,repeat=2):
    if productA(slices(pulses[i],a,o),slices(pulses[j],o,b)):
     raise ValueError('nonzero cross products independently found')
 marks=[[{} for _ in range(16)] for j in range(2)]
 for dual in (0,1):
  A=marks[dual];BB=[(D[1] if dual else D[0]) for D in di]
  INV=[TAlt(D[0] if dual else D[1]) for D in di]
  AN=[]
  for s,D in enumerate(di):
   AN.append({l:tuple(tuple(dotAlt(a,v) for v in BB[s]) for a in D[2][l][1-dual]) for l in range(1,16)})
  def inputS(s,v):
   y=tuple(dotAlt(v,c) for c in zip(*INV[s]));return {off[s]+j:x for j,x in enumerate(y) if x}
  def chkS(s,l,v):
   t=[v.get(off[s]+k,0) for k in range(off[s+1]-off[s])];return all(dotAlt(w,t)==0 for w in AN[s][l])
  QA={h:[(a,a,1) for a,w in enumerate(ww) if bool(w&h)!=bool(dual)]+([(b,a,-x) for a,b,x in pulses[h]] if dual else pulses[h]) for h in H}
  assert productA(QA[1],QA[2])==productA(QA[2],QA[1]) and productA(QA[1],QA[4])==productA(QA[4],QA[1])
  q24=productA(QA[2],QA[4])==productA(QA[4],QA[2])
  count=0;pds=[]
  for h in H:
   for s in range(len(packet)):
    for c in range(off[s],off[s+1]):
     a=actA(QA[h],{c:1})
     assert all(chkS(t,h,a) for t in range(len(packet)))
    for v in di[s][2][h][dual]:
     a=inputS(s,v)
     assert actA(QA[h],a)==a
    for l in range(1,16):
     if l&h:continue
     for v in di[s][2][l][dual]:
      a=actA(QA[h],inputS(s,v))
      for t in range(len(packet)):
       assert chkS(t,l,a)
       count+=len(AN[t][l])
   targ=[i for i in range(off[-2]) if bool(ww[i]&h)!=bool(dual)]
   for l in (3,5) if h==1 else (3,) if h==2 else (5,):
    rows=[]
    for s in range(len(packet)-1):
     for v in di[s][2][l][dual]:
      a=actA(QA[h],inputS(s,v));rows.append([a.get(i,0) for i in targ])
    t=alt_det(rows);assert abs(t)==1;pds.append((h,l,len(targ),int(t)))
  print('ALT',nd,dual,count,pds,'unused q2/q4 commute',q24,flush=True)

if __name__=='__main__':
 GCfg=[(2,1,[7,13,14,6]),(2,2,[13,7,14,6]),(4,1,[7,13,14,5]),(4,4,[13,14,7,6])]
 pars=[(p,s,graph3(G.lin(g),2,{13,14,15},True),('G2',g)) for p,s,g in GCfg]+[(2,2,functor(5,'OR',False),('OR',5)),(4,4,functor(3,'OR',False),('OR',3))]
 for p,s,M,D in pars:
  h=1^p^s
  assert h in [1,p] and h!=s
  U=jointproj(C[7],M,0,s)
  V=jointproj(M,C[6^p],s,1|p,6 if p==2 else 7)
  print('individual branch candidate',p,s,D,'port spaces',len(U),len(V),flush=True)
  for v in V:
   sol=extract(M,{p:v},U,p)
   if sol is not None:
    q=check_packet([(p,sol)],M,{p:v})
    print('individual packet passed',D,'sparse supports',[len(x) for x in q.values()],flush=True)
    break
  else:print('no individual joint solution',D,flush=True)
 M=functor(6,'OR',False)
 U=jointproj(C[7],M,0,1)
 V={j:jointproj(M,C[6^j],1,1|j,6 if j==2 else 7)[0] for j in [2,4]}
 sols=[(j,extract(M,V,U,j)) for j in [2,4]]
 assert all(s for j,s in sols)
 q=check_packet(sols,M,V)
 for j,sol in sols:check_packet([(j,sol)],M,{j:V[j]})
 print('one shared OR6 packet completed projected commutation and comparison',[(j,z[-1]) for j,z in sols],'sparse supports',[len(x) for x in q.values()],flush=True)

 D=72998496
 g=Q(1378,D);oo=Q(3904,D);share=Q(5543,2*D);target=Q(18863,D)
 assert g==Q(96460,253467)/20160
 assert oo==Q(78080,760401)/(2*15*64)
 assert target==Q(94315,1520802)/(2*15*8)
 assert share<oo and 2*g+oo+share==target/2
 assert len({tuple(g) for p,s,g in GCfg})==4
 assert 4*g+2*oo+2*share==target
 print('whole comb-projected sign-branch packed density',target,'shared OR6 actual draw',share,'capacity',oo,'each sign branch',target/2)

 lost=Q(2,12)*Q(6575,2*D)
 used=share+2*lost
 assert used*D==Q(11602,3)
 assert oo-used==Q(110,3*D)
 assert 2*(g-lost)+oo+share+2*lost==target/2
 print('NEAR-QUOTA INVENTORY PRESERVED', 'each overlapping G2 loses',lost,'new OR6 draw',used,'leftover',oo-used,flush=True)

 # Independent proof that the four optical graph names really denote distinct physical signatures.
 vx=(0,1,2,4,8);df=(13,14,15)
 stab=[tuple(y^P[0] for y in P[1:]) for P in permutations(vx) if {gd(tuple(y^P[0] for y in P[1:]),i) for i in df}==set(df)]
 assert len(stab)==12
 canon=lambda G:min(tuple(gd(U,i) for i in G) for U in stab)
 for _,_,g0 in GCfg:assert len({tuple(gd(U,i) for i in g0) for U in stab})==12
 bases=[canon(g0) for _,_,g0 in GCfg];assert len(set(bases))==4
 tail=[(a,b,c,d) for (a,b) in [(1,2),(2,1)] for c in (4,8,12) for d in (4,8,12) if c!=d]
 head=[(a,b,4,8) for a in (1,2,3) for b in (1,2,3) if a!=b]
 old=[[5,1,2,12],[1,5,2,14],[5,1,2,14],[1,5,12,2],[5,1,12,2]]
 new=[tuple(gd((4,11,5,8),i) for i in H0) for H0 in head]
 dock=lambda V,T:{canon(tuple(gd(g,i) for i in h)) for g in V for h in T}
 oldD,newD=dock(old,tail),dock(new,tail)
 assert (len(oldD),len(newD))==(12,36) and len(oldD&newD)==0
 assert [x in oldD for x in bases]==[False]*4
 assert [x in newD for x in bases]==[True,True,False,False]
 broad=[(a,b,c,d) for (a,b) in [(1,2),(2,1)] for c in range(1,16) for d in range(1,16) if len({gd((a,b,c,d),j) for j in range(16)})==16]
 exceptD=dock([(4,11,3,9),(4,11,3,5)],broad)
 assert not set(bases)&exceptD
 # Graph rank-six block, one sign of the sign-balanced regular atlas.
 assert Q(96460,253467)*Q(len(stab),2*6*20160)==g
 print('decorated graph signatures',bases,'near quota overlap',[x in newD for x in bases],'old overlap',[x in oldD for x in bases],flush=True)
