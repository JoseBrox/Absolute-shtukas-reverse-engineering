# Rebuild the original comb and verify the sharp two-rank defect.
# Run with Python 3, NumPy, and SymPy. All linear algebra used for the
# result is integer or exact rational arithmetic.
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
C={x:aw(pullm(x)) for x in L}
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
Cd={m:dict(d=8,cuts=M['ann'],ann=M['cuts'],word=[7^x for x in M['word']]) for m,M in C.items()}
dims={}
for i,m,n in product(H,L,L):
 B=modelhom(C[m],C[n],i,False)
 if B:dims[i,m,n]=len(B)
 assert not modelhom(Cd[m],C[n],i,False),('dual→primal',i,m,n)
assert dims=={(i,m,m^i):3 for i,m in product(H,L) if m&i and m!=i}
print('1350 exact strict marked Horn systems: primal directions',len(dims),'; incoming dual directions 0')
def guarded(S,T,i,comm):
 # Commutation of the two projections forces this one macro edge to preserve
 # native word bits of the other participating head(s).
 B=modelhom(S,T,i,False)
 E=[]
 for a,b in product(range(8),repeat=2):
  if (S['word'][a]^T['word'][b])&comm:
   E.append([next((x for a1,b1,x in f if (a,b)==(a1,b1)),0) for f in B])
 D=[]
 for v in qnull(E,len(B)):
  X=[]
  for a,x in zip(B,v):X=add(X,a,x)
  D.append(X)
 return D
for i,m,n,guard in [(1,7,6,6),(2,7,5,1),(4,7,3,1),(2,6,4,1),(4,6,2,1),(1,5,4,6),(1,3,2,6)]:
 B=guarded(C[m],C[n],i,guard)
 assert all(C[n]['word'][b]==(C[m]['word'][a]|i) for f in B for a,b,x in f)
 assert len(B)==len(modelhom(C[m],C[n],i,True))
def product_tensor(A,B,coord):
 return [[next((x for a,b,x in comp(f,g) if (a,b)==coord),0) for g in B] for f in A]
for j in [2,4]:
 m=7
 A=modelhom(C[m],C[m^1],1,True)
 B=modelhom(C[m],C[m^j],j,True)
 U=modelhom(C[m^1],C[m^1^j],j,True)
 V=modelhom(C[m^j],C[m^j^1],1,True)
 print('square',1,j,'actual pure dimensions',[len(x) for x in (A,B,U,V)],flush=True)
 a,b=(0,6) if j==2 else (0,7)
 assert product_tensor(A,U,(a,b))==[[0,0],[0,1],[0,1 if j==2 else -1]]
 assert product_tensor(B,V,(a,b))==[[0,0],[0,0],[0,0]]
 a,b=(2,6) if j==2 else (3,7)
 assert product_tensor(A,U,(a,b))==[[0,0],[0,1],[0,0]]
 assert product_tensor(B,V,(a,b))==[[0,0],[0,1],[0,0]]
 for i,n,p,Fs,rs in [(1,7,1^j,A,[1,1,1]),(j,7,1^j,B,[1,1,1]),(1,7^j,5 if j==2 else 3,V,[1,2])]:
  mats=[deficiency(C[n],C[n^i],i,p,f) for f in Fs]
  assert [len(qrow(M,3)) for M in mats]==rs
  M=[[sum(z[i][k] for z in mats) for k in range(3)] for i in range(3)]
  assert abs(determinant(M))==1
 print('opposite signed actual coordinate equalities verified')

# Independent sharp residual-two check: arbitrary replica linear algebra is certified
# by literal bilinear products of all basis maps. Tuples are [top index][bottom index].
A=modelhom(C[7],C[6],1,True)
B=modelhom(C[7],C[3],4,True)
U=modelhom(C[6],C[2],4,True)
V=modelhom(C[3],C[2],1,True)
for coord,left,right in [
 ((0,7),[[0,0],[0,1],[0,-1]],[[0,0],[0,0],[0,0]]),
 ((3,7),[[0,0],[0,1],[0,0]],[[0,0],[0,1],[0,0]]),
 ((4,7),[[0,0],[0,0],[0,-1]],[[0,0],[0,0],[0,1]])]:
 assert product_tensor(A,U,coord)==left and product_tensor(B,V,coord)==right
M=[deficiency(C[7],C[3],4,5,x) for x in B]
assert M==[[[(-1 if k==0 else 1) if i==j==k else 0 for j in range(3)] for i in range(3)] for k in range(3)]
# With three anchored units: square12 forces A2=-A1. First equation above
# forces U1=0 (A1 unit over Q), last two force B1=B2=0 (V1 unit).
# That removes two literal high-edge deficiency directions per replica.
print('Sharp upper bound: full square14 forces exact missing two directions after anchored square12.')
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form
from itertools import product
edge={(m,h):modelhom(C[m],C[m^h],h,True) for m in range(1,8) for h in H if m&h and m!=h}
def lincomb(fs,coeff):
 out=[]
 for f,c in zip(fs,coeff):out=add(out,f,c)
 return out
cand={}
for (m,h),fs in edge.items():
 cand[m,h]=[]
 for cc in product((0,-1,1),repeat=len(fs)):
  if (m,h)==(7,4) and (cc[0]==0 or cc[1:]!=(0,0)):continue
  f=lincomb(fs,cc)
  pcheck={(3,1):[3],(3,2):[3],(5,1):[5],(5,4):[5],(7,1):[3,5],(7,2):[3]}.get((m,h),[])
  if all(abs(determinant(deficiency(C[m],C[m^h],h,p,f)))==1 for p in pcheck):
   cand[m,h].append((cc,f))
def matched(j,a):
 for bb, b in cand[7,j]:
  for uu,u in cand[6,j]:
   for vv,v in cand[7^j,1]:
    if comp(a,u)==comp(b,v):return {(7,j):(bb,b),(6,j):(uu,u),(7^j,1):(vv,v)}
sol=None
for cc,a in cand[7,1]:
 Q2=matched(2,a);Q4=matched(4,a)
 if Q2 and Q4:
  sol={(7,1):(cc,a),**Q2,**Q4,(3,2):cand[3,2][0],(5,4):cand[5,4][0]};break
assert sol is not None
print('Independent coeffs', sorted((k,t[0]) for k,t in sol.items()))
import numpy as np
Qmat={}
for h in H:
 Qmat[h]=np.diag(np.array([bool(w&h) for m in range(1,8) for w in C[m]['word']],dtype=np.int64))
 for (m,j),(_,F) in sol.items():
  if h!=j:continue
  for a,b,x in F:Qmat[h][8*(m-1)+a,8*((m^h)-1)+b]+=int(x)
ident=np.eye(56,dtype=np.int64)
def direct(M,ann):
 X=[]
 for m in range(1,8):
  for v in C[m][ann][M]:
   a=np.zeros(56,dtype=np.int64);a[8*m-8:8*m]=v;X.append(a)
 return np.array(X)
for dual in (False,True):
 cuts,ann=('ann','cuts') if dual else ('cuts','ann')
 Pmat={h:(ident-M.T if dual else M) for h,M in Qmat.items()}
 rank=[]
 for h,p in [(1,3),(1,5),(2,3),(4,5)]:
  R=Pmat[h]; assert np.array_equal(R@R,R)
  for l in L:
   S=direct(l,cuts);A=direct(l,ann)
   if not l&h:assert not np.any(S@R@A.T)
  assert np.array_equal(direct(h,cuts)@R,direct(h,cuts))
  assert not np.any(R@direct(h,ann).T)
  out=direct(p,cuts)@R
  D=smith_normal_form(Matrix(out.tolist()),domain=ZZ)
  nz=[D[j,j] for j in range(min(D.shape)) if D[j,j]]
  assert all(abs(n)==1 for n in nz)
  rank.append(len(nz))
 assert rank==([40,40,40,38] if dual else [16,16,16,14])
 assert all(np.array_equal(Pmat[1]@Pmat[h],Pmat[h]@Pmat[1]) for h in (2,4))
 print('dual' if dual else 'primal','primitive exact ranks',rank,'q2q4 noncommuting',bool(np.any(Pmat[2]@Pmat[4]-Pmat[4]@Pmat[2])))
