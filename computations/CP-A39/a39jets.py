from a39 import *
from math import prod

def basis(k):return [(k-a-b-c,a,b,c) for a in range(k+1) for b in range(k+1-a) for c in range(k+1-a-b)]
def act(k,sh,chi,m):
 B=basis(k);ind={v:i for i,v in enumerate(B)};A=[[0]*len(B) for v in B]
 for j,(d,a,b,c) in enumerate(B):
  for i0 in range(a+1):
   for i1 in range(b+1):
    for i2 in range(c+1):
     i=ind[d+i0+i1+i2,a-i0,b-i1,c-i2];A[i][j]=(chi**(d+1)*comb(a,i0)*comb(b,i1)*comb(c,i2)*sh[0]**i0*sh[1]**i1*sh[2]**i2)%m
 return A

def smith(A,m):
 n=len(A[0]);N=len(A);A=[r[:] for r in A];out=[]
 for k in range(min(n,N)):
  d,i,j=min(((x&-x,i,j) for i in range(k,N) for j in range(k,n) if (x:=A[i][j]%m)),default=(m,-1,-1))
  if d==m:break
  A[i],A[k]=A[k],A[i]
  for r in A:r[j],r[k]=r[k],r[j]
  u=pow(A[k][k]//d,-1,m//d);A[k]=[x*u%m for x in A[k]]
  for i in range(k+1,N):
   q=A[i][k]//d;A[i]=[(x-q*y)%m for x,y in zip(A[i],A[k])]
  for j in range(k+1,n):A[k][j]=0
  out.append(d.bit_length()-1)
 return out

def nome(x_num,x_den,p,N):
 v=0
 while x_num%p==0:x_num//=p;v+=1
 if p==2:v-=4;u=x_num*pow(x_den,-1,p**N)%p**N
 else:u=x_num*pow(16*x_den,-1,p**N)%p**N
 assert v>0
 M=p**N;t=0
 for _ in range(N+2):
  f=1;j=1
  while (2*j-1)*v<N:
   f=f*(1+pow(t,2*j,M))*pow(1+pow(t,2*j-1,M),-1,M)%M;j+=1
  t=p**v*u*pow(pow(f,8,M),-1,M)%M
 return v,t//p**v

def exponent5(u,N):
 M=2**N;u=u%M;u=-u%M if u%4==3 else u;v=0
 for j in range(N-2):
  if pow(5,v,2**(j+3))!=u%2**(j+3):v+=2**j
 assert pow(5,v,M)==u
 return v

def data2(N):
 a,c=96,215;ps=[(a,c),(a*a,c*c),(c*c-(c-a)**2,c*c)];ds=[];es=[]
 for u,v in ps:
  d,t=nome(u,v,2,N+10);ds.append(d);es.append(exponent5(t,N))
 return ds,es

def inv_quotient(k,p,N=40):
 m=2**N;B=basis(k);J=[i for i,v in enumerate(B) if sum(a>0 for a in v[1:])>=2];S=[i for i in range(len(B)) if i not in J];r=len(J);q=[]
 if p==2:
  ds,es=data2(N);print('actual depths',ds,'unit exponents mod 256',[e%256 for e in es]);acts=[(-1,[0]*3),(5,[2*d for d in ds]),(1,[4*d for d in ds]),(1,[2*e for e in es])];bcar=1
 else:
  bcar=2 if p in (5,17) else 1
  acts=[(p,[0,0,(p-1)*(bcar-1)]),(1,[2*bcar,2*p*bcar,4*bcar])]
 for chi,sh in acts:
  A=act(k,sh,chi,m)
  assert all(A[i][j]%m==0 for i in J for j in S)
  q.extend([[(A[i][j]-int(i==j))%m for j in J] for i in J])
 es=smith(q,m);assert len(es)==r
 return es
if __name__=='__main__':
 for k in (2,4,6):
  for p in (2,3,5,7,17,43):
   es=inv_quotient(k,p,32);s=k if p in (5,17) else 0
   print(k,p,'quotient rank',len(es),'max',max(es,default=0),'sum',sum(es),'bound',max(es,default=0)+s,'smith',es if k==4 else '')

def invariant_data(k,p,N=16):
 m=2**N;B=basis(k);J=[i for i,v in enumerate(B) if sum(a>0 for a in v[1:])>=2];S=[i for i in range(len(B)) if i not in J];r=len(J);q=[];w=[]
 if p==2:
  ds,es=data2(N);acts=[(-1,[0]*3),(5,[2*d for d in ds]),(1,[4*d for d in ds]),(1,[2*e for e in es])]
 else:
  bcar=2 if p in (5,17) else 1;acts=[(p,[0,0,(p-1)*(bcar-1)]),(1,[2*bcar,2*p*bcar,4*bcar])]
 for chi,sh in acts:
  A=act(k,sh,chi,m);q.extend([[(A[i][j]-int(i==j))%m for j in J] for i in J]);w.extend(add(A,eye(len(B)),m,-1))
 z,Q,dq=kernel(q,[0]*len(q),m);z,W,dw=kernel(w,[0]*len(w),m);assert len(dq)==r and len(dw)==len(B)
 W=[[x[i] for i in J] for x in W];W=[x for x in W if any(x)];Q=[x for x in Q if any(x)]
 assert all(not any(matv(q,x,m)) for x in W+Q)
 def image_log(gen):
  es=smith(list(map(list,zip(*gen))) if gen else [[0] for _ in J],m);return len(es)*N-sum(es)
 im=image_log(W);tot=image_log(Q);assert tot==sum(x.bit_length()-1 for x in dq)
 def cokerlog(e):return image_log(W+[[2**e*t%m for t in x] for x in Q])-im
 logs=[cokerlog(e) for e in range(1+max(x.bit_length()-1 for x in dq))];assert logs[0]==tot-im and logs[-1]==0
 print('invariants exact coker',p,'J length',sum(x.bit_length()-1 for x in dw),'Q length',tot,'image length',im,'2^e image logs',logs)
 return logs
if __name__=='__main__':
 for p in (2,3,5,7,17,43):invariant_data(4,p)

def free_kernel(A,m):
 n=len(A[0]);N=len(A);A=[r[:] for r in A];V=eye(n);digs=[]
 for k in range(min(n,N)):
  d,i,j=min(((x&-x,i,j) for i in range(k,N) for j in range(k,n) if (x:=A[i][j]%m)),default=(m,-1,-1))
  if d==m:break
  A[i],A[k]=A[k],A[i]
  for r in A:r[j],r[k]=r[k],r[j]
  for r in V:r[j],r[k]=r[k],r[j]
  u=pow(A[k][k]//d,-1,m//d);A[k]=[x*u%m for x in A[k]]
  for i in range(k+1,N):
   q=A[i][k]//d;A[i]=[(x-q*y)%m for x,y in zip(A[i],A[k])]
  for j in range(k+1,n):
   q=A[k][j]//d;A[k][j]=0
   for i in range(n):V[i][j]=(V[i][j]-q*V[i][k])%m
  digs.append(d.bit_length()-1)
 return [r[len(digs):] for r in V],digs

def dual_act(k,sh,chi,m):
 iv=pow(chi,-1,m);return [[chi*x%m for x in r] for r in zip(*act(k,[-s*iv%m for s in sh],iv,m))]
def direct_odd(k,p,N=24):
 M=2**N;B=basis(k);S=[i for i,v in enumerate(B) if sum(a>0 for a in v[1:])<2];m=2 if p in (5,17) else 1;n=len(S);h=len(B)
 fs=[0,0,(p-1)*(m-1)//m];iss=[2,2*p,4]
 # full target dual; source saturated primal matrix restricted to S; original U dual includes rescaled old bottom.
 F=dual_act(k,[m*v for v in fs],p,M);I=dual_act(k,[m*v for v in iss],1,M)
 Fu=[[F[i][j]*pow(m,B[i][0]-B[j][0],M) % M if m==1 else 0 for j in S] for i in S] if m==1 else None
 # For original U: restrict primal full joint with OLD bottom then Tate dual; action of original (unscaled) tops is exact.
 X=dual_act(k,fs,p,M);Y=dual_act(k,iss,1,M);Fu=[[X[i][j] for j in S] for i in S];Iu=[[Y[i][j] for j in S] for i in S]
 def relation(F,I,n):
  P=eye(n);sumI=[[0]*n for _ in range(n)]
  for j in range(p):sumI=add(sumI,P,M);P=mul(P,I,M)
  return [a+b for a,b in zip(add(eye(n),P,M,-1),add(F,sumI,M,-1))]
 RJ=relation(F,I,h);RU=relation(Fu,Iu,n);Kj,sj=free_kernel(RJ,M);Ku,su=free_kernel(RU,M);assert len(sj)==h and len(su)==n
 # Precision reduction to ensure actual kernel lattice and not finite accidental kernel.
 prec=N-max(sj+su);m0=2**prec
 P=[[m**B[i][0]*v%m0 for v in Kj[i]] for i in S]+[[m**B[i][0]*v%m0 for v in Kj[h+i]] for i in S]
 C0=add(Fu,eye(n),m0,-1)+add(Iu,eye(n),m0,-1)
 G=[a+b for a,b in zip(P,C0)]
 assert all(not any(r) for r in mul(RU,G,m0))
 es=smith(G,m0);assert len(es)==n and max(es)<prec
 print('direct full dual coker',p,'R max',max(sj),max(su),'exponents',[x for x in es if x], 'prec',prec)
 return es
if __name__=='__main__':
 for p in (3,5,7,17,43):direct_odd(4,p)
if __name__=='__main__':
 expected={3:[1],5:[1]*6+[2]*4,7:[1],17:[1]*4+[2]*3+[3]*2,43:[1]}
 for p in expected:
  a=direct_odd(4,p,20);b=direct_odd(4,p,28)
  assert a==b and [x for x in a if x]==expected[p]
 for p in (2,3,5,7,17,43):
  a=invariant_data(4,p,12);b=invariant_data(4,p,20);assert a==b
  if p==2:assert a==[5,1,0,0]
 print('full dual coker cross-precision checks passed')
