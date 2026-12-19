from itertools import product, permutations, combinations as choose
from collections import Counter, defaultdict
from functools import reduce
from fractions import Fraction as Q
from math import gcd,lcm
import random,json,time
V=range(1,16); pts=[0,1,2,4,8]; edges={pts[a]^pts[b]:(a,b) for a,b in choose(range(5),2)}
I4=[tuple(int(i==j) for j in range(4)) for i in range(4)]
i0=tuple(range(16)); two=list(choose(range(4),2)); H42=(((1,2),(4,8)))
def xor(xs):return reduce(lambda x,y:x^y,xs,0)
def dot(a,b):return (a&b).bit_count()%2
def lin(F):return tuple(xor(F[j] for j in range(4) if x>>j&1) for x in range(16))
def comp(g,h):return tuple(g[x] for x in h)
def span(A):return {xor(C) for j in range(len(A)+1) for C in choose(A,j)}
def GLs():return [lin((a,b,c,d)) for a in V for b in V if b!=a for c in V if c not in span((a,b)) for d in V if d not in span((a,b,c))]
Head=[lin((a,b,4,8)) for a,b in permutations([1,2,3],2)]
Tail=[lin((1,2,c,d)) for c,d in permutations([4,8,12],2)]
HT=[comp(h,t) for h,t in product(Head,Tail)]
def symmetry(F):
 out=[]
 for p in permutations(range(5)):
  u=lin(tuple(pts[p[0]]^pts[p[i]] for i in range(1,5)))
  if {u[x] for x in F}==set(F):out.append(u)
 return out
def reps(F):
 G=set(GLs()); S=symmetry(F);out=[]
 while G:
  g=min(G)
  orbit={comp(a,comp(g,b)) for a,b in product(S,HT)}
  G-=orbit;out.append((g,len(orbit)))
 return out
def evec(l):
 a,b=edges[l];return tuple((j==b)-(j==a) for j in range(1,5))
def apply(M,v):return tuple(sum(a*b for a,b in zip(w,v)) for w in zip(*M))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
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
def matinv(A):
 d=len(A);T=list(map(list,zip(*A)))
 R,P=unitrows([v+[int(j==k) for k in range(d)] for j,v in enumerate(T)],range(d))
 assert P==list(range(d))
 return list(map(tuple,zip(*[v[d:] for v in R])))
def wedge(a,b):return tuple(a[i]*b[j]-a[j]*b[i] for i,j in two)
def model(g,k,F):
 es=[]
 for h in [1,2]:
  l=g[h]
  if l not in edges:es.append(I4 if l in F else [(0,)*4]*4)
  else:
   v=evec(l);q=next(t for t in V if all(dot(t,g[x])==bool(x&h) for x in V))
   a=sum(dot(q,pts[j+1])*v[j] for j in range(4));assert abs(a)==1
   es.append([tuple(x*a*dot(q,pts[j+1]) for x in v) for j in range(4)])
 A=[];words=[]
 for w in range(4):
  U=[]
  for a in I4:
   for j,e in enumerate(es):
    b=apply(e,a);a=b if w>>j&1 else sub(a,b)
   U.append(a)
  W,_=unitrows(U,range(4));A.extend(W);words.extend([w]*len(W))
 IA=matinv(A)
 d=4 if k==1 else 6
 tags=words if k==1 else [words[i]|words[j] for i,j in two]
 mark={};ann={}
 for l in V:
  acted=g[l]
  Std=[tuple(int(a==b) for b in range(d)) for a in range(d)]
  if acted not in edges:
   mark[l]=Std if acted in F else []
   ann[l]=[] if acted in F else Std
  else:
   v=evec(acted);p=next(i for i,c in enumerate(v) if abs(c)==1)
   B=[v]+[w for j,w in enumerate(I4) if j!=p]
   C=[apply(IA,b) for b in B]; D=matinv(C)
   if k==1:
    mark[l]=[C[0]]; ann[l]=list(map(tuple,zip(*D)))[1:]
   else:
    BB=[wedge(C[i],C[j]) for i,j in two];DD=list(zip(*matinv(BB)))
    mark[l]=BB[:3];ann[l]=DD[3:]
  assert all(not sum(a*b for a,b in zip(v,w)) for v,w in product(mark[l],ann[l]))
 assert all(sum(bool(m&h) for m in tags)==len(mark[h]) for h in [1,2])
 return {'d':d,'tags':tags,'mark':mark,'ann':ann,'g':g,'A':A}
def bitrow(rows):
 B={}
 for v in rows:
  x=v
  while x:
   low=x&-x
   if low in B:x^=B[low]
   else:B[low]=x;break
 return B
def bitnull(B,d):
 F=[];P=sorted(B.keys(),reverse=True)
 for j in range(d):
  p=1<<j
  if p in B:continue
  x=p
  for a in P:
   if ((B[a]&x).bit_count()&1):x^=a
  F.append(x)
 return F
def biter(B):
 x=0;m=(1<<len(B))-1
 yield 0
 for a in range(1,m+1):
  x^=B[(a&-a).bit_length()-1];yield x
def bits(A):return sum(1<<j for j,v in enumerate(A) if v%2)
def restrict_mark(T,tag,h):
 d=T[0]['d'];D=6*d
 z=[]
 for i,S in enumerate(T):
  U,P=unitrows(S['mark'][3],range(d))
  R=bitrow([bits([v[j] for v in U]) for j in range(d) if S['tags'][j]!=h])
  for a in bitnull(R,len(U)):
   v=[sum(row[j] for k,row in enumerate(U) if a>>k&1)%2 for j in range(d)]
   z.append(bits([0]*(d*i)+v+[0]*(d*(5-i))))
 return z
def bcheck(L,F):
 g=lin(L)
 T=[model(comp(g,h),2,F) for h in Head]
 d=T[0]['d'];D=6*d
 tag=[x for S in T for x in S['tags']]
 jS={w:[i for i,v in enumerate(tag) if v==w] for w in range(4)}
 av={h:list(product(jS[0],jS[h])) for h in [1,2]}
 BV=[(h,a,b) for h in [1,2] for a,b in product(jS[3^h],jS[3])]+[(3,a,b) for a,b in product(jS[0],jS[3])]
 ix={p:(1<<j) for j,p in enumerate(BV)}
 n=len(BV);rhs=1<<n
 U={h:restrict_mark(T,tag,h) for h in range(4)}
 assert len(U[0])==len(U[1])==len(U[2])==6
 # Mark-generator and annihilator supports per h, paired block slots rather than all dense ambient pairs.
 eq={h:[] for h in [1,2]}
 for h,l,s in product([1,2],V,range(6)):
  if l&h:continue
  for v in T[s]['mark'][l]:
   xv=bits([0]*(s*d)+list(v)+[0]*(d*(5-s)))
   for t in range(6):
    for w in T[t]['ann'][l]:
     yv=bits([0]*(t*d)+list(w)+[0]*(d*(5-t)))
     # Constant B_h and D contributions.
     r=sum(ix[g,a,b] for g,a,b in BV if (g==h or g==3) and (xv>>a)&1 and (yv>>b)&1)
     eq[h].append((r,xv,yv))
 def a_options(h):
  J=av[h]+[(a,b) for g,a,b in BV if g in [h,3]]
  R=bitrow([sum(1<<j for j,(a,b) in enumerate(J) if (x>>a)&1 and (y>>b)&1) for _,x,y in eq[h]])
  K=bitnull(R,len(J))
  A=bitrow([z&((1<<len(av[h]))-1) for z in K]).values()
  F=U[h]
  def check(z):
   Q=[sum(1<<b for b in jS[h] if sum(1 for j,(a,b0) in enumerate(av[h]) if b0==b and z>>j&1 and x>>a&1)%2) for x in U[0]]
   return len(bitrow(F+Q))==12
  res=[]
  for z in biter(list(A)):
   if check(z):res.append(z)
  print(L,'head',h,'lift-free binary A dimension',len(list(A)),'unit options',len(res),flush=True)
  return res
 def rows_fixed(A,h):
  E=[]
  for r,x,y in eq[h]:
   P=0
   for j,(a,b) in enumerate(av[h]):
    if (A>>j)&1 and (x>>a)&1:P^=1<<b
   # [q_h, A] RHS and -B_other A term, with all supports lowered modulo 2.
   z=r
   if (P&y).bit_count()&1:z^=rhs
   for g,a,b in BV:
    if g==(3^h) and (P>>a)&1 and (y>>b)&1:z^=ix[g,a,b]
   E.append(z)
  return bitrow(E)
 def mat_image(z,h):
  return [sum(1<<b for b in jS[3] if sum(1 for a in jS[3^h] if (x>>a)&1 and z&ix[h,a,b])%2) for x in U[3^h]]
 O1,O2=a_options(1),a_options(2)
 if len(O1)*len(O2)>70000:return None,('too many',len(O1),len(O2))
 E1=[rows_fixed(x,1) for x in O1];E2=[rows_fixed(x,2) for x in O2]
 choices=0;feas=0;maxDIM=0;maxRanks=(0,0);dims=Counter();states=0
 for i,j in product(range(len(E1)),range(len(E2))):
  choices+=1
  B=bitrow(list(E1[i].values())+list(E2[j].values()))
  if rhs in B:continue
  K=bitnull(B,n+1)
  origin=next(z^rhs for z in K if z&rhs)
  N=[z for z in K if z&rhs==0]
  feas+=1; maxDIM=max(maxDIM,len(N));dims[len(N)]+=1
  # Only test small kernels exhaustively; diagnostics not certify larger branches.
  if len(N)>16:return None,('kernel too large',choices,feas,len(N))
  for z0 in biter(N):
   states+=1
   z=z0^origin
   rs=tuple(len(bitrow(mat_image(z,h))) for h in [1,2])
   maxRanks=tuple(max(a,b) for a,b in zip(maxRanks,rs))
   if rs==(6,6):
    return {'A1':[p for t,p in enumerate(av[1]) if O1[i]>>t&1],'A2':[p for t,p in enumerate(av[2]) if O2[j]>>t&1],'BD':[BV[t] for t in range(n) if z>>t&1]},('solved',choices,feas,maxDIM)
 return None,('exhausted negative',choices,feas,maxDIM,maxRanks,dims,states)
if __name__=='__main__':
 F={13,14,15}
 for L in [(4,11,3,9)]:
  W,C=bcheck(L,F)
  assert W is None and C[0]=='exhausted negative' and C[1]==64 and C[4]==(3,3)
  print(json.dumps({'rep':L,'mod2solution':W,'status':C}),flush=True)
