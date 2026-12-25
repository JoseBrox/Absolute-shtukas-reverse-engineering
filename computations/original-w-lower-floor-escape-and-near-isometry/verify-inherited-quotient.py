#!/usr/bin/env python3
"""EY exact inherited-quotient / near-literal-orthogonality controls."""
from fractions import Fraction as F
from itertools import product

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def tr(A):return list(zip(*A))
def mul(A,B):return [[dot(a,b) for b in tr(B)]for a in A]
def add(A,B):return [[x+y for x,y in zip(a,b)]for a,b in zip(A,B)]
def sub(A,B):return [[x-y for x,y in zip(a,b)]for a,b in zip(A,B)]
def smul(c,A):return [[c*x for x in a]for a in A]
def diag(d):return [[x if i==j else F(0) for j in range(len(d))]for i,x in enumerate(d)]
def eye(n):return diag([F(1)]*n)
def subm(A,I,J):return [[A[i][j] for j in J]for i in I]
def inv(M):
 n=len(M)
 A=[list(map(F,r))+[int(i==j) for j in range(n)] for i,r in enumerate(M)]
 for i in range(n):
  j=next(j for j in range(i,n) if A[j][i]); A[i],A[j]=A[j],A[i]
  g=A[i][i]; A[i]=[x/g for x in A[i]]
  for j in range(n):
   if j!=i and A[j][i]:
    g=A[j][i]; A[j]=[x-g*y for x,y in zip(A[j],A[i])]
 return [row[n:] for row in A]
def schur(A,I,J):
 return sub(subm(A,I,I),mul(mul(subm(A,I,J),inv(subm(A,J,J))),subm(A,J,I)))
def psd(A):
 A=[list(map(F,a)) for a in A]
 while A:
  assert A==[list(a) for a in tr(A)]
  n=len(A)
  if A[0][0]<0:return False
  if A[0][0]==0:
   if any(A[0]):return False
   A=[a[1:]for a in A[1:]]
  else:
   v=A[0][0]
   A=[[A[i][j]-A[i][0]*A[0][j]/v for j in range(1,n)]for i in range(1,n)]
 return True
def block(a,b,c,d):return [list(x)+list(y)for x,y in zip(a,b)]+[list(x)+list(y)for x,y in zip(c,d)]
def normleq(B,C,D,k):
 # map with norm of input C and output D
 return psd(sub(smul(k*k,C),mul(mul(tr(B),D),B)))
def crossleq(C,D,E,x):
 return psd(block(smul(x,C),E,tr(E),smul(x,D)))

letters=0
for x,y in product(range(2),repeat=2):
 a,b=x,x^y
 assert (a,a^b)==(x,y) and (a,b,a^b)==(x,x^y,y)
 letters+=1

pairs=0
for eps,k0 in product((-1,1),(F(3,2),F(6,5),F(10,9),F(101,100),F(1001,1000))):
 # ET primitive selected quotient parity arrow, in its actual integral basis.
 L=[[-eps,1],[0,eps]]
 a=(k0-1/k0)**2
 G=diag([a,F(1)])
 D=mul(mul(tr(L),G),L)
 sv=mul(inv(G),D)
 assert mul(L,L)==eye(2) and sv[0][0]+sv[1][1]==k0*k0+k0**-2
 assert sv[0][0]*sv[1][1]-sv[0][1]*sv[1][0]==1
 assert a*a/(a*1)==(k0-k0**-1)**2
 assert normleq(L,G,G,k0)
 pairs+=1

controlled=0
for eps,depth_n,case in product((-1,1),(1,3,7,30,100),(0,1,2)):
 # Finite algebra control of the actual flag incidence, not a physical W stock.
 # There are 1 lower-floor direction, 1 bounded lower block and two strips of rank 5.
 m=5
 r,aa,bb=((F(0),F(0),F(0)) if case==0 else
           (F(1,12),F(1,20),F(1,20)) if case==1 else (F(1,16),F(1,7),F(1,9)))
 D0=[0]; Z0=[1]; A=[0,1]; X=list(range(2,7));Y=list(range(7,12))
 P=eye(12)
 P[0][X[0]]=depth_n
 P[0][Y[0]]=-depth_n     # opposite large floor projections
 P[1][X[1]]=aa;P[1][Y[1]]=bb
 P[X[0]][Y[0]]=depth_n**2; P[X[2]][Y[2]]=r
 G=mul(tr(P),P)
 Gx,Gy,Gz=(subm(G,I,I) for I in (X,Y,Z0))
 assert crossleq(Gz,Gx,subm(G,Z0,X),abs(aa))
 assert crossleq(Gz,Gy,subm(G,Z0,Y),abs(bb))
 gamma=max(abs(aa*bb),abs(r))
 assert crossleq(Gx,Gy,subm(G,X,Y),gamma)
 C=schur(G,X+Y,A)
 G1,cm,gy2=(subm(C,range(5),range(5)),subm(C,range(5),range(5,10)),subm(C,range(5,10),range(5,10)))
 Sch=schur(C,range(5,10),range(5))
 assert G1==Sch==eye(5)
 R=subm(P,X,Y); assert cm==R
 # Defect block B obtained from the literal arrow L, not from projection
 # of g to an already declared pair of orthogonal physical strips.
 L=diag([eps*(1-2*depth_n**2),1,1,1,1])
 B=add(L,smul(2*eps,R))
 Ge=eye(12)
 for x,y,gx,gy in zip(X,Y,diag([-eps]*m),diag([eps]*m)):
  for k,j in enumerate(X):Ge[x][j]=gx[k]
  for k,j in enumerate(Y):Ge[y][j]=gy[k]
 for i,x in enumerate(X):
  for j,y in enumerate(Y):Ge[x][y]=B[i][j]
 O=mul(mul(inv(P),Ge),P)
 assert mul(O,O)==eye(12) and subm(O,X,Y)==L
 assert normleq(O,G,G,F(2))
 # The small floor product and the literal cross combine before quotient norm.
 Q=diag([F(0),F(0),r,F(0),F(0)])
 Alpha=gamma+abs(aa*bb)
 Delta=(1-aa*aa)*(1-bb*bb)-Alpha**2
 assert Delta>0 and psd(sub(smul(Alpha**2/Delta,eye(5)),mul(tr(Q),Q)))
 assert sub(R,Q)==diag([depth_n**2,0,0,0,0])
 # Skew defect's upper block in the actual orthogonal quotient is exactly B.
 skew=sub(subm(Ge,X+Y,X+Y),[list(x)for x in tr(subm(Ge,X+Y,X+Y))])
 assert subm(skew,range(5),range(5,10))==B
 assert dot([x for row in skew for x in row],[x for row in skew for x in row])==2*sum(x*x for row in B for x in row)
 # Uniform angle-free estimate retains a non-empty 4d residual. The native
 # floor-supported direction can have arbitrarily small inherited angles.
 assert min(abs(L[i][i])for i in range(5))==1 and all(L[i][i]%3 for i in range(5))
 assert G[X[0]][X[0]]==1+depth_n**2 and G[Y[0]][Y[0]]==1+depth_n**2+depth_n**4
 controlled+=1
print(f'EY {letters} original bit letters, {pairs} exact captured parity norm tests.')
print(f'EY {controlled} rational flag/near-orthogonality controls, including inherited-angle degeneration.')
print('EY operator magnitudes are form-dependent; fixtures are not a native W norm or Gaussian energy estimate.')
