#!/usr/bin/env python3
"""EL: exact word-Euclidean quotient on the pinned signed entry-11 stock."""
import sys,json,hashlib,subprocess
from pathlib import Path
from fractions import Fraction as Q
BASE='d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e'
NATIVE='research/foundations-rebuild/check-actual-cyclic-native-overlap.js'
REPO=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path.cwd()
ORIGINAL=REPO/'research/intrinsic-comparison'
def capture():
 source=subprocess.run(['git','-C',str(REPO),'show',BASE+':'+NATIVE],
                       check=True,capture_output=True).stdout
 assert hashlib.sha1(f'blob {len(source)}\x00'.encode()+source).hexdigest()=='6430cb5f8c33f04bf0647e1766d9021c9b6a0655'
 source=source.decode()
 mark='function irSmith(M,q,also=M){'
 assert source.count(mark)==1
 # Use the stock capture of the actual signed H and original D. Change only
 # the later checker output: expose those tensors in memory, without files.
 program=source.split(mark)[0]+'''
console.log(JSON.stringify({H:captured.H,D:captured.D,ports:captured.ports,obs:captured.obs},
  (_,v)=>typeof v==="bigint"?String(v):v));
'''
 proc=subprocess.run(['node','--permission','--allow-fs-read='+str(ORIGINAL),'-',str(ORIGINAL)],
                     input=program.encode(),check=True,capture_output=True,timeout=240)
 assert not proc.stderr
 return json.loads(proc.stdout)
a=capture()
def intm(M):return [[int(x) for x in r] for r in M]
H=intm(a['H']); D=[intm(D) for D in a['D']]; f,phi,A83,A91,A95,bb=intm(a['ports']); obs=intm(a['obs'])
def dot(a,b):return sum(u*v for u,v in zip(a,b))
def tr(A):return [list(c) for c in zip(*A)]
def add(A,B):return [[a+b for a,b in zip(u,v)] for u,v in zip(A,B)]
def mat(A,B):return [[dot(a,b) for b in tr(B)] for a in A]
def mv(A,v):return [dot(a,v) for a in A]
def eye(n):return [[Q(i==j) for j in range(n)] for i in range(n)]
def inv(M):
 n=len(M)
 A=[[Q(x) for x in row]+e for row,e in zip(M,eye(n))]
 for i in range(n):
  j=next(j for j in range(i,n) if A[j][i])
  A[i],A[j]=A[j],A[i]
  c=A[i][i]; A[i]=[x/c for x in A[i]]
  for j in range(n):
   if j!=i and A[j][i]:
    c=A[j][i]
    A[j]=[x-c*y for x,y in zip(A[j],A[i])]
 return [row[n:] for row in A]
def rowbase(M):
 piv=[]; rows=[]
 for row in M:
  a=list(map(Q,row))
  for j,b in piv:
   if a[j]:
    c=a[j];a=[x-c*y for x,y in zip(a,b)]
  j=next((k for k,x in enumerate(a) if x),None)
  if j is not None:
   c=a[j];piv.append((j,[x/c for x in a]));rows.append(row)
 return rows
assert [len(x) for x in D]==[25,16,2]
assert [len(x[0]) for x in D]==[64,64,96]
assert len(H)==181 and all(v==-H[j][i] for i,r in enumerate(H) for j,v in enumerate(r))
G=[mat(S,tr(S)) for S in D]; invG=[inv(M) for M in G]
fl=mv(D[1],f); al=[Q(v,2) for v in mv(D[1],A83)]
assert all(not dot(row,v) for row in D[1] for v in obs)
assert all(al[i].denominator==1 for i in range(16))
assert fl[4]==1
assert all(row[75+16*i+j]==row[75+16*i+4]*fl[j] for i in range(1,6) for j in range(16) for row in H)
dfc=mv(invG[1],fl); rho=1/dot(fl,dfc); dfc=[rho*x for x in dfc]
assert dot(fl,dfc)==1 and dot(dfc,mv(G[1],dfc))==rho
qs=[28,126,-518,238,-98,1162]
base=rowbase(H)
assert len(base)==16
ar=[0]*181
ar[75:91]=al
L=base+[ar]
klist=[0]*3+[1]*6+[2]*5
ranges=[];off=0
for k in klist:
 ranges.append((off,off+len(D[k])));off=ranges[-1][-1]
assert off==181
def c_for(extra0):
 N=[[Q(0) for _ in range(17)] for _ in range(17)]
 blocks=[]
 for idx,(k,(a,b)) in enumerate(zip(klist,ranges)):
  ls=[row[a:b] for row in L]; extra=1+int(idx==3)*extra0
  bstar=[[x/extra for x in r] for r in mat(invG[k],tr(ls))]
  blocks.append(bstar)
  N=add(N,mat(ls,bstar))
 tar=[0]*16+[7]
 response=mv(inv(N),tar); coeff=dot(response,tar)
 v=sum((mv(block,response) for block in blocks),[])
 assert mv(H,v)==[0]*181 and dot(ar,v)==7
 assert [dot(fl,v[75+16*i:91+16*i]) for i in range(6)]==qs
 def ell():
  for idx,(k,(a,b)) in enumerate(zip(klist,ranges)):
   w=v[a:b]
   yield (1+int(idx==3)*extra0)*dot(w,mv(G[k],w))
 assert sum(ell())==coeff
 return coeff
c0,cA=c_for(0),c_for(1)
cB=c0+126**2*rho
assert rho==Q(315,124)
assert c0>0 and cA>c0 and cB>c0
print('rho',rho)
print('c0',c0)
print('cA',cA)
print('cB',cB)
def n1(p,r):
 assert p==2
 s=p**r
 C=cA*(1+Q(2,3*s*s))+cB*(2+Q(1,s*s))
 H=[[3*(cA+cB)+c0/(1+s*s),c0*s/(1+s*s)],
    [c0*s/(1+s*s),2*cB+c0*s*s/(1+s*s)]]
 v=[cA+2*cB,-cB/s]
 eta=C-dot(v,mv(inv(H),v))
 return eta,eta/126**2
def form_check(p,r,n):
 s=p**r
 # Formula (4): independent affine signal coordinates, O and D retained.
 variable=['o1','o2']+[('A',k) for k in range(1,n)]
 variable += [('a',k,j) for k in range(n) for j in range(2,p)]
 variable += [('D',k) for k in range(n)]
 Z=len(variable)
 def lin(t):
  return t if isinstance(t,(tuple,list)) and len(t)==Z+1 else [
      Q(t==('A',0))]+[Q(t==u) for u in variable]
 def mix(*xs):return [sum(c*v for c,v in zip([c for c,_ in xs],col))
                        for col in zip(*(lin(t) for _,t in xs))]
 def abs_x(t):return mix((1,'o1'),(1,t))
 def abs_u(t):return mix((1,'o2'),(-Q(1,s),t))
 def abs_v(t,u):return mix((1,'o2'),(Q(1,s),u),(-Q(1,s),t))
 terms=[(cA,lin('o1')),(cA,lin('o2')),(cB,abs_x(('A',0)))]
 terms.extend((c0,abs_x(('A',k))) for k in range(1,n))
 for k in range(n):
  Dk=('D',k)
  linb=mix((1,'o1'),(s,'o2'),(1,Dk))
  terms.append((c0/Q(1+s*s),linb))
  signals=[None,('A',k)]+[('a',k,j) for j in range(2,p)]+[('A',k+1)]
  terms.extend((c0,abs_x(t)) for t in signals[2:p])
  for t,u in zip(signals,signals[1:]):
   terms.extend([(cA,abs_x(t)),(cA,abs_u(t)),(cB,abs_x(u)),(cB,abs_v(u,Dk))])
 A=[[sum(w*t[i+1]*t[j+1] for w,t in terms) for j in range(Z)] for i in range(Z)]
 d=[sum(w*t[0]*t[i+1] for w,t in terms) for i in range(Z)]
 e=sum(w*t[0]*t[0] for w,t in terms)
 found=e-dot(d,mv(inv(A),d))

 # Different check: exact Hilbert elimination in the two gauge coordinates
 # of *each* terminal, imposing the original alpha/beta rows as equalities.
 weights={'O':cA,('A',0):cB}
 weights.update({('A',k):c0 for k in range(1,n)})
 rows=[]
 def add(*xs):rows.append(xs)
 add((('A',0),0,1),('O',0,-1))
 for k in range(n):
  Dk=('D',k);weights[Dk]=c0
  signals=['O',('A',k)]+[('a',k,j) for j in range(2,p)]+[('A',k+1) if k<n-1 else 'O']
  weights.update({t:c0 for t in signals[2:p]})
  for j,(t,u) in enumerate(zip(signals,signals[1:])):
   U,V=('U',k,j),('V',k,j);weights[U]=cA;weights[V]=cB
   add((U,0,1),(t,0,-1))
   add((V,0,1),(u,0,-1))
   add((U,0,1),(U,1,s),('O',0,-1),('O',1,-s))
   add((V,0,1),(V,1,s),(Dk,0,-1),(Dk,1,-s))
 axes=[(t,j) for t in weights for j in (0,1)]
 L=[[sum(v for t,j,v in row if (t,j)==ax) for ax in axes] for row in rows]
 Lstar=[[Q(v)/weights[t] for v,(t,i) in zip(row,axes)] for row in L]
 second=inv(mat(Lstar,tr(L)))[0][0]
 assert found==second
 return found

eta,eta_m=n1(2,1)
assert eta==form_check(2,1,1)
for p,r,n in [(2,1,3),(2,3,2),(7,2,1)]:
 assert form_check(p,r,n)>0
print('eta(p=2,r=1,n=1)',eta)
print('eta/126^2',eta_m)
print('EL four exact terminal-Hilbert quotient cross-checks; full signed return constraints verified')
