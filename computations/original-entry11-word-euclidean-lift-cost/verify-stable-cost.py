#!/usr/bin/env python3
"""EL: exact word quotients with the optional original-d181 stock reconstruction."""
from fractions import Fraction as F
def tr(a):return list(zip(*a))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def mm(a,b):return [[dot(x,y) for y in tr(b)] for x in a]
def inv(a):
 n=len(a)
 A=[list(map(F,r))+[int(i==j) for j in range(n)] for i,r in enumerate(a)]
 for k in range(n):
  j=next(j for j in range(k,n) if A[j][k]); A[k],A[j]=A[j],A[k]
  u=A[k][k]; A[k]=[x/u for x in A[k]]
  for i in range(n):
   if i!=k and A[i][k]:
    u=A[i][k]; A[i]=[x-u*y for x,y in zip(A[i],A[k])]
 return [r[n:] for r in A]
D=236649560888355213951850171864509
cs=[F(u,D) for u in (1260114734766645659185963254899976330737,1260623999069781542988083496836980147313,1269658849726557039215482332307106150402)]
assert cs[2]-cs[0]==F(126**2*315,124)


def verify_actual_stock(checkout):
 from fractions import Fraction as F
 import subprocess as s, json, hashlib, sys, pathlib
 w=pathlib.Path(checkout)
 ref='d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e'
 cycle='research/foundations-rebuild/check-actual-cyclic-native-overlap.js'
 def git(*a):return s.check_output(['git','-C',str(w),*a])
 assert git('rev-parse',ref+':'+cycle).strip().decode()=='6430cb5f8c33f04bf0647e1766d9021c9b6a0655'
 J=git('show',ref+':'+cycle).decode()
 assert 'const kernelControls=certify(captured);' in J
 J=J.split('const kernelControls=certify(captured);')[0]+"""
 const Q=Array(181).fill(0n);
 for(const [j,g] of [[28,-54],[34,54],[53,1210],[59,-1210],[77,-21],[79,28],[81,-7],[95,126],[111,-518],[127,238],[143,-98],[159,1162]])Q[j]=BigInt(g);
 console.log(JSON.stringify(v0({H:captured.H,D:captured.D,q:Q})));
 """
 r=s.run(['node','-',str(w/'research'/'intrinsic-comparison')],input=J.encode(),capture_output=True,check=True)
 assert not r.stderr
 data=json.loads(r.stdout)
 def tr(a):return list(zip(*a))
 def dot(a,b):return sum(x*y for x,y in zip(a,b))
 def mm(a,b):return [[dot(x,y) for y in tr(b)] for x in a]
 def inv(a):
  n=len(a)
  A=[list(map(F,r))+[int(i==j) for j in range(n)] for i,r in enumerate(a)]
  for k in range(n):
   j=next(j for j in range(k,n) if A[j][k]); A[k],A[j]=A[j],A[k]
   u=A[k][k]; A[k]=[x/u for x in A[k]]
   for i in range(n):
    if i!=k and A[i][k]:
     u=A[i][k]; A[i]=[x-u*y for x,y in zip(A[i],A[k])]
  return [r[n:] for r in A]
 H=[list(map(int,r)) for r in data['H']]; Ds=[list(map(lambda r:list(map(int,r)),block)) for block in data['D']]; Q=list(map(int,data['q']))
 assert [len(x) for x in Ds]==[25,16,2]
 assert not any(dot(r,Q) for r in H)
 free=[]; E={}
 for row in H:
  a=list(map(F,row))
  for j,b in E.items():
   if a[j]:a=[x-a[j]*y for x,y in zip(a,b)]
  if any(a):
   j=next(i for i,v in enumerate(a) if v); u=a[j]
   E[j]=[x/u for x in a]; free.append(row)
 assert len(free)==16
 frow=[0]*181
 for i,r in enumerate(Ds[1]):frow[91+i]=r[28]-r[12]-r[20]
 assert dot(frow,Q)==126
 C=free+[frow]
 D4=Ds[1][4];assert sum(x*x for x in D4)==8
 Ginv=[inv(mm(D,tr(D))) for D in Ds]
 def gram(c0,c1):
  V=[[F(0)]*17 for _ in range(17)]; start=0
  for typ,ct in enumerate((3,6,5)):
   n=len(Ds[typ])
   for j in range(ct):
    stab=[row[start:start+n] for row in C]
    d=mm(mm(stab,Ginv[typ]),tr(stab)); wt=1+(c0 if typ==1 and j==0 else c1 if typ==1 and j==1 else 0)
    V=[[u+v/wt for u,v in zip(a,b)]for a,b in zip(V,d)]
    start+=n
  assert start==181
  return 126**2 * inv(V)[-1][-1]
 native=[gram(0,0),gram(1,0),gram(0,1)]
 U=[]
 off=0
 for typ,ct in enumerate((3,6,5)):
  n=len(Ds[typ])
  for j in range(ct):
   w0=[dot(Q[off:off+n],u) for u in tr(Ds[typ])]; off+=n
   U.append(sum(x*x for x in w0))
 assert U[4]==126**2*8
 assert native==cs
 assert (sum(U),U[3],U[4])==(29747857,5145,127008)

def exact_model(p,r,n,omega=0):
 # One variable per stage's actual alpha/D terminal, plus the two absolute O tag gauges.
 arity=p
 N=arity*n+2
 def v(i=None):return [int(j==i) for j in range(N)]
 def plus(a,b):return [x+y for x,y in zip(a,b)]
 def smul(c,a):return [c*x for x in a]
 def sub(a,b):return plus(a,smul(-1,b))
 def gauge(a,b):return a,smul(F(1,p**r),sub(b,a))
 o1,o2=v(N-2),v(N-1);ob=plus(o1,smul(p**r,o2)); zero=v()
 Z=[[F(0)]*N for _ in range(N)]
 c,cu,cv=cs
 def charge(weight,x):
  ii=[i for i,y in enumerate(x) if y]
  for i in ii:
   for j in ii:Z[i][j]+=weight*x[i]*x[j]
 def word(weight,u,w):charge(weight,u);charge(weight,w)
 def a(k):return v(arity*k) if k<n else zero
 def raw_two(p,r,n,omega):
  word(cu,o1,o2)
  for k in range(n):
   z=[zero,a(k)]+[v(arity*k+j-1) for j in range(2,p)]+[a(k+1)]
   d=v(arity*k+p-1)
   for j,x in enumerate(z[1:-1]):charge(cv if (k,j)==(0,0) else c,plus(o1,x))
   charge(c/(1+p**(2*r)),plus(ob,d))
   for j in range(p):
    u=gauge(z[j],zero); t=gauge(z[j+1],d)
    word(cu,plus(o1,u[0]),plus(o2,u[1]))
    word(cv,plus(o1,t[0]),plus(o2,t[1]))
    word(omega*F(126**2,p**(2*(k+r))),sub(t[0],u[0]),sub(t[1],u[1]))
 raw_two(p,r,n,omega)
 return Z
def entry(A,I,J):return [[A[i][j] for j in J] for i in I]
def schur(A,I,J):
 z=entry(A,I,I)
 if not J:return z
 t=mm(mm(entry(A,I,J),inv(entry(A,J,J))),entry(A,J,I))
 return [[x-y for x,y in zip(a,b)]for a,b in zip(z,t)]
def positive2(A):
 return A[0][0]>=0 and A[1][1]>=0 and A[0][0]*A[1][1]>=A[0][1]**2
def physical_controls():
 cases=triple=0
 record=[]
 for p,r,nmax in [(2,1,6),(2,3,5),(7,1,4),(7,3,3)]:
  for omega in (0,1):
   last=None
   for n in range(1,nmax+1):
    Z=exact_model(p,r,n,omega); N=len(Z); nx=N-2
    P=schur(Z,[0,nx,nx+1],list(range(1,nx)))
    cb=P[0][0]/126**2
    C=schur(P,[0],[1,2])[0][0]/126**2
    assert C==schur(Z,[0],list(range(1,N)))[0][0]/126**2
    assert C>=F(1,6) and C<=cb
    if last is not None:assert cb<=last
    last=cb
    S=[[P[i+1][j+1]-(n*cs[0] if i==j else 0) for j in range(2)] for i in range(2)]
    assert positive2(S)
    G=[[F(1,p**2),-F(1,p**(r+2))],[-F(1,p**(r+2)),C+F(1,p**(2*r+2))]]
    assert G[0][0]*G[1][1]-G[0][1]**2==C/p**2
    cases+=1
    if p==2 and r==1 and n in (1,2):
     assert cb>C
     record.append((p,r,n,omega,cb,C))
     if n==1 and omega==0:
      assert 1149<cb<1150 and 603<C<604
    if r>=3:
     b=1 if p==2 else 2
     D=2*r-2
     def raw(H):return min(H,1+D)
     def fresh(H):
      B=max(0,H-1-b)
      d=max(0,min(H,r)-1,min(B,r),min(B,n+2*r-2)-n)
      return min(H,1+d)
     end=n+2*r-1+b
     assert fresh(r+1)<raw(r+1) and fresh(end-1)<raw(end-1) and fresh(end)==raw(end)
     triple+=1
 print(f'EL stock word/slack quotients: {cases} exact joint and origin checks; {triple} arithmetic delay checks.')
 for p,r,n,o,a,c in record:
  if n==1 and o==0:print('EL (2,1,1) word-only grounded coefficient in (1149,1150), free coefficient in (603,604), exact.')
 print('EL counts use the exact signed stock; numerical convergence is not inferred from these finite cases.')


if __name__=='__main__':
 import sys
 if len(sys.argv)==3 and sys.argv[1]=='--stock':
  verify_actual_stock(sys.argv[2])
 elif len(sys.argv)!=1:
  raise SystemExit('usage: verify.py [--stock exact-checkout]')
 physical_controls()
