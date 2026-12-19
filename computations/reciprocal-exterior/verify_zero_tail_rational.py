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
S0=pullm(3);G=[S0]+[lambda l,h=h:S0(tau(l,3^h,h)) for h in [1,2]]
Z=[adapted(g) for g in G]
ws=[z[2] for z in Z];C=[z[3] for z in Z];Ann=[z[4] for z in Z]
def linear(src,tgt,i):
 U,V=ws[src],ws[tgt]
 vars=[(a,b) for a,b in product(range(56),repeat=2) if not U[a]&i and V[b]&i and U[a]&V[b]==U[a]]
 E=[]
 for h,l in product([1,2],labels):
  if l&h:continue
  for u,v in product(C[src][l],Ann[tgt][l]):
   R=[u[a]*v[b] if (U[a]^V[b])&h else 0 for a,b in vars]
   if any(R):E.append(R)
 return vars,qnull(E,len(vars))
def apply_arr(vars,f,w):
 R=[0]*56
 for (a,b),c in zip(vars,f):
  if c and w[a]:R[b]+=c*w[a]
 return R
def proj(v,s,h):return [a if ws[s][j]&h else 0 for j,a in enumerate(v)]
def Pker(s,h):
 P=C[s][3];H=[i for i in range(56) if ws[s][i]&h]
 M=[[v[i] for v in P] for i in H]
 return [[sum(x*v[j] for x,v in zip(u,P)) for j in range(56)] for u in qnull(M,len(P))]
F={i:linear(0,i,i) for i in [1,2]};R={i:linear(i,0,i) for i in [1,2]}
for h in [1,2]:
 i=3^h
 rr0,Rbasis=R[i];assert len(Rbasis)==1
 q0=Rbasis[0]; ff0,Fbasis=F[h]
 f0,r0=F[h],R[h]
 Rev=[proj(apply_arr(r0[0],r0[1][0],v),0,h) for v in C[h][3]]
 RevK=[proj(apply_arr(r0[0],r0[1][0],v),0,h) for v in Pker(h,h)]
 assert len(Fbasis)==7 and len(r0[1])==1 and len(qrow(RevK,56))==len(qrow(Rev,56))==6
 assert [len(qrow([proj(v,s,h) for v in C[s][3]],56)) for s in range(3)]==([15,15,21] if h==1 else [15,21,15])
 D=[(s,t) for s,t in product(range(56),repeat=2) if ws[i][s]==0 and ws[h][t]==3]
 E=[]
 for k,l in product([1,2],labels):
  if l&k:continue
  for x in C[i][l]:
   y=apply_arr(rr0,q0,x)
   A=[apply_arr(ff0,f,y) for f in Fbasis]
   for w in Ann[h][l]:
    E.append([-(dotz(w,a) if k==i else 0) for a in A]+[x[s]*w[t] for s,t in D])
 B=qnull(E,len(Fbasis)+len(D))
 assert len(B)==4 and all(not any(x[len(Fbasis):]) for x in B)
 P0=Pker(0,h)
 B0,Pv=unitrows([proj(v,h,h) for v in C[h][3]],range(56))
 free=[i for i in range(56) if (ws[h][i]&h) and i not in Pv]
 assert len(P0)==len(free)==13 and len(Pv)==15
 cols=[]
 for x in B:
  f=[sum(a*v[j] for a,v in zip(x,Fbasis)) for j in range(len(ff0))]
  # Exact allowed cross compositions are zero for every basis vector.
  for a in range(56):
   y=apply_arr(rr0,q0,[int(a==j) for j in range(56)])
   assert not any(apply_arr(ff0,f,y))
  M=[]
  for u in P0:
   v=proj(apply_arr(ff0,f,u),h,h)
   for p,z in zip(Pv,B0):
    c=v[p]
    if c:v=[x-c*y for x,y in zip(v,z)]
   M.append([v[j] for j in free])
  cols+=list(map(list,zip(*M)))
 assert len(qrow(cols,13))==1
 P_i=C[i][3];Ip=[]
 pp=qnull([[v[j] for v in P_i] for j in range(56) if not (ws[i][j]&i)],len(P_i))
 for x in pp:Ip.append([sum(a*v[j] for a,v in zip(x,P_i)) for j in range(56)])
 assert len(Ip)==6 and len(qrow([proj(v,i,h) for v in Ip],56))==6
 assert sum(ws[i][j]==3 for j in range(56))==6
 print('rational tail-zero head',h,'forward dim',len(Fbasis),'reverse dim',len(Rbasis),'cross dim',len(B),'common covector rank',len(qrow(cols,13)), 'reverse on native kernel',len(qrow(RevK,56)))
