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
def p3row(words,d,p=3):
 B={}
 for v in words:
  x=[a%p for a in v]
  for j in range(d):
   if not x[j]:continue
   if j not in B:
    z=pow(x[j],-1,p);B[j]=[a*z%p for a in x];break
   c=x[j];x=[(a-c*b)%p for a,b in zip(x,B[j])]
 return B
def qrow(rows,d):
 B={}
 for v in rows:
  x=list(map(Q,v))
  for j in range(d):
   if not x[j]:continue
   if j not in B:
    t=x[j];B[j]=[a/t for a in x];break
   c=x[j];x=[a-c*b for a,b in zip(x,B[j])]
 return B
def qnull(rows,d):
 B=qrow(rows,d);P=sorted(B.keys(),reverse=True);U=[]
 for j in range(d):
  if j in B:continue
  x=[Q(0)]*d;x[j]=Q(1)
  for p in P:x[p]=-sum(a*b for a,b in zip(B[p][p+1:],x[p+1:]))
  z=lcm(*(c.denominator for c in x));U.append([int(c*z) for c in x])
 return U
def det(A):
 M=[list(map(Q,v)) for v in A];ans=Q(1)
 for j in range(len(M)):
  r=next((i for i in range(j,len(M)) if M[i][j]),None)
  if r is None:return 0
  if r!=j:M[r],M[j]=M[j],M[r];ans=-ans
  u=M[j];p=u[j];ans*=p
  for v in M[j+1:]:
   if v[j]:
    c=v[j]/p
    for i in range(j,len(M)):v[i]-=c*u[i]
 return ans
def basisproj(M,l,h):
 return [tuple(x if w&h else 0 for x,w in zip(v,M['tags'])) for v in M['mark'][l]]
def Pkernel(M,h):
 P=basisproj(M,3,h);X=M['mark'][3];d=M['d']
 K=qnull(list(zip(*P)),len(X))
 return [apply(X,u) for u in K]
def coords(M,l,h):
 return [j for j,w in enumerate(M['tags']) if w&h]
def arrow(S,T,h):
 # One-way repair between adapted word spaces, with exact constraints for both actual K.
 d=S['d'];vars=[(a,b) for a,b in product(range(d),repeat=2) if not S['tags'][a]&h and T['tags'][b]&h and S['tags'][a]&T['tags'][b]==S['tags'][a]]
 E=[]
 for i,l in product([1,2],V):
  if l&i:continue
  for u,v in product(S['mark'][l],T['ann'][l]):
   R=[u[a]*v[b] if (S['tags'][a]^T['tags'][b])&i else 0 for a,b in vars]
   if any(R):E.append(R)
 return vars,qnull(E,len(vars))
def applyArrow(a,vars,v,d):
 w=[0]*d
 for (s,t),c in zip(vars,a):w[t]+=v[s]*c
 return w
def arrange(S,T,h,seed):
 vars,K=arrow(S,T,h);K0=Pkernel(S,h);ij=coords(T,3,h)
 PB,Pv=unitrows([v for v in basisproj(T,3,h)],ij)
 free=[i for i in ij if i not in Pv];r=len(free)
 assert r==len(K0)
 Ts=[]
 for a in K:
  B=[]
  for u in K0:
   v=applyArrow(a,vars,u,S['d'])
   for j,w in zip(Pv,PB):
    if v[j]:v=[a-v[j]*b for a,b in zip(v,w)]
   B.extend(v[j] for j in free)
  Ts.append(B)
 if not r:return {}
 if not any(map(any,Ts)):return None
 rng=random.Random(seed)
 poss=[[int(j==i) for j in range(len(K))] for i in range(len(K))]
 if len(K)<=6:poss+=list(product([0,1,-1],repeat=len(K)))
 else:poss+=([rng.choice([0,1,-1]) for _ in K] for _ in range(150))
 for U in poss:
  if not any(U):continue
  M=[sum(a*v[j] for a,v in zip(U,Ts)) for j in range(r*r)]
  z=det([M[j:j+r] for j in range(0,r*r,r)])
  if abs(z)==1:
   return {x:c for j,x in enumerate(vars) if (c:=sum(a*v[j] for a,v in zip(U,K)))}
 return None
def scan(k,F):
 Reps=reps(F)
 print('degree',k,'template stabilizer',len(symmetry(F)),'double reps',len(Reps),'orbit sum',sum(v for g,v in Reps),flush=True)
 counts=Counter(); failures=[]; witnesses=[]
 for g,mul0 in Reps:
  gs=[comp(g,h) for h in Head]; models=[model(u,k,F) for u in gs]
  statuses=tuple(sorted(len(models[0]['mark'][l]) for l in [1,2,3]))
  ok=[]
  for a,S in enumerate(models):
   for h in [1,2]:
    if len(S['mark'][3])<=len(S['mark'][h]):continue
    tau=lin((h^(3^h),2,4,8) if h==1 else (1,h^(3^h),4,8))
    b=gs.index(comp(gs[a],tau));T=models[b]
    x=arrange(S,T,h,seed=1000*a+h);ok.append((a,b,h,x))
  how='good' if all(x is not None for a,b,h,x in ok) else 'fail'
  counts[statuses,how]+=1
  if how=='fail':failures.append((g[1],g[2],g[4],g[8],statuses,[(a,b,h) for a,b,h,x in ok if x is None]))
  else:witnesses.append((tuple(g[u] for u in [1,2,4,8]),mul0,ok))
 print('counts',counts,flush=True)
 print('failures',failures,flush=True)
 return witnesses,failures

def full_case(k,F,L,witness=None,extra=None,report=False,globalN=None):
 g=lin(L)
 gs=[comp(g,h) for h in Head]; T=[model(u,k,F) for u in gs];d=T[0]['d']
 rankType=tuple(sorted(len(T[0]['mark'][l]) for l in [1,2,3]))
 N={};traces=[]
 for a,S in enumerate(T):
  for h in [1,2]:
   if globalN is not None or len(S['mark'][3])<=len(S['mark'][h]):continue
   tau=lin((h^(3^h),2,4,8) if h==1 else (1,h^(3^h),4,8))
   b=gs.index(comp(gs[a],tau));M=T[b]
   A=arrange(S,M,h,seed=1000*a+h) if witness is None else {(u,v):x for u,v,x in witness[a,b]}
   assert A is not None
   for (u,v),x in A.items():
    assert not S['tags'][u]&h and M['tags'][v]&h and S['tags'][u]&M['tags'][v]==S['tags'][u]
    N[a*d+u,b*d+v]=x
   traces.append((a,b,h,A))
 if extra:
  for (a,b),A in extra.items():
   for (u,v),x in A.items():
    assert T[a]['tags'][u]==0 and T[b]['tags'][v]==3
    N[a*d+u,b*d+v]=x
 if globalN is not None:
  for a,b,x in globalN:
   assert T[a//d]['tags'][a%d]!=T[b//d]['tags'][b%d]
   assert T[a//d]['tags'][a%d]&T[b//d]['tags'][b%d]==T[a//d]['tags'][a%d]
   N[a,b]=x
 def act(v):
  w=[0]*(6*d)
  for (a,b),c in N.items():w[b]+=v[a]*c
  return w
 def E(h,v):return [a if T[j//d]['tags'][j%d]&h else 0 for j,a in enumerate(v)]
 def U(v):return [a+b for a,b in zip(v,act(v))]
 def Ui(v):
  a=act(v);b=act(a)
  return [x-y+z for x,y,z in zip(v,a,b)]
 def q(h,v):return Ui(E(h,U(v)))
 def lift(s,w):return [0]*(s*d)+list(w)+[0]*((5-s)*d)
 # Strict word raise gives N^3=0, check every actual column to verify conjugator and four-unit type.
 nonlin=[0,0,0];norm=0
 for j in range(6*d):
  v=[int(a==j) for a in range(6*d)]
  a=act(v);b=act(a)
  assert not any(act(b)) and Ui(U(v))==v
  nonlin[0]+=any(b);nonlin[1]+=any(act(E(1,a)));nonlin[2]+=any(act(E(2,a)))
  assert q(1,q(2,v))==q(2,q(1,v))
  for h in [1,2]:
   w=q(h,v)
   assert E(h,w)==w and q(h,w)==w
   if E(h,v)==v:assert w==v
 bad=[]
 checked=0
 for h,l,s in product([1,2],V,range(6)):
  if l&h:continue
  for v in T[s]['mark'][l]:
   Qv=q(h,lift(s,v))
   for t in range(6):
    for w in T[t]['ann'][l]:
     u=sum(v*w0 for v,w0 in zip(w,Qv[d*t:d*(t+1)]))
     if u:bad.append((h,l,s,t,u))
     checked+=1
 if not bad:
  res=[]
  for h in [1,2]:
   B=[]
   for s in range(6):
    for v in T[s]['mark'][3]:
     w=q(h,lift(s,v));B.append([a for j,a in enumerate(w) if T[j//d]['tags'][j%d]&h])
   assert len(B)==len(B[0])
   res.append([len(B),int(det(B))])
  passed=all(abs(x[1])==1 for x in res)
 else:passed=False;res=[]
 return {'rep':L,'rankType':rankType,'arrows':[[a,b,[[u,v,x] for (u,v),x in A.items()]] for a,b,h,A in traces],'extra':[[a,b,[[u,v,x] for (u,v),x in A.items()]] for (a,b),A in (extra or {}).items()],'nonlinear':nonlin,'bad':bad[:30],'badTotal':len(bad),'result':res,'passed':passed,'checks':checked}


if __name__=='__main__':
 import sys
 with open(sys.argv[1]) as source:CERT=json.load(source)
 for k in [2]:
  F={15} if k==1 else {13,14,15}
  R={tuple(g[u] for u in [1,2,4,8]):mult for g,mult in reps(F)}
  assert {tuple(w['rep']):w['doubleOrbit'] for w in CERT[str(k)]}==R
  checks=0;good=0;coverage=0;corrected=0
  for x in CERT[str(k)]:
   if not x['passed']:continue
   N={(a,b):L for a,b,L in x.get('arrows',[])}
   D={(a,b):{(s,t):v for s,t,v in L} for a,b,L in x.get('extra',[])}
   z=full_case(k,F,x['rep'],N,D,globalN=x.get('globalN'))
   assert z['passed'] and z['result']==x['result'],z
   checks+=z['checks'];good+=1;coverage+=x['doubleOrbit'];corrected+=bool(D)
  print(json.dumps({'degree':k,'orbitRepresentatives':len(R),'certified':good,'coveredGLPullbacks':coverage,'checkedGeneratorAnnihilatorPairs':checks,'withDegreeTwoCorrections':corrected}))
