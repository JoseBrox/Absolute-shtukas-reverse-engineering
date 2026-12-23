from fractions import Fraction as F
from itertools import product
from sympy import Matrix, zeros
b=F(1,4800); v0=F(2,3); a0=F(3,4)
points=list(product((-b,b),(-b,b),(-b/32,0),(F(407,480),F(408,480)),(F(403,480),F(405,480))))+[(F(0),F(0),F(0),F(408,480),F(404,480)),(b/3,-b/4,-b/64,F(815,960),F(404,480))]
def av(p):
 u,y,s,A1,A2=p
 return (F(2,3)+s,a0+u,F(5,6)+s),(v0+8*s-4*u-(F(7,2)+6*u+6*s)*y,v0+y,v0-8*s+4*u+(F(5,2)+6*u+6*s)*y),(A1,A2,F(400,480))
rgrid=sorted({x for pt in points for x in av(pt)[0]})
vstar=F(133,200); w=F(17,20)
lgrid=sorted({vstar,*[x for pt in points for rr in av(pt)[1:] for x in rr]})
def bands(grid):return [grid[0]]+[y-x for x,y in zip(grid,grid[1:])]+[1-grid[-1]]
rb,lb=bands(rgrid),bands(lgrid)
rla=rb[:];rla[0]=rla[-1]=rgrid[0]+1-rgrid[-1]
lla=lb[:];lla[0]=lla[-1]=lgrid[0]+1-lgrid[-1]
assert rla[0]==F(5,6)-b/32 and lla[0]==F(163,200)
Q=(2,7,7,2,2,7)
B=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
D={(r,i): Matrix([v*w for v in B[r] for w in ((1,0),(0,1),(1,1),(1,Q[r]))[i]]) for r,i in product(range(6),range(4))}
price={(r,i):F(2+r*r+i*r+i,1+(r+i)%3) for r,i in D}
H={k:price[k]*D[k]*D[k].T for k in D}
def gram(ids):
 out=zeros(6)
 for j in ids:out+=H[j]
 return out
G0=gram(D); checks=0; cache={}; tight=set()
def vp(n,p):
 n=abs(int(n));v=0;assert n
 while n%p==0:v+=1;n//=p
 return v
for pt in points:
 aa,vv,A=av(pt);dr=tuple(x for a in aa for x in (a,1-a))
 cap={z:F(0) for z in D}; marg=cap.copy(); Gsub=zeros(6); rate=[F(0)]*3
 for i,j in product(range(len(rb)),range(len(lb))):
  R=tuple(2*r+(0 if i<len(rgrid) and rgrid[i]<=aa[r] else 1) for r in range(3))
  pair=lambda r: (0,3) if j==0 or (j<len(lgrid) and lgrid[j]<=vv[r//2]) else ((0,2) if j<len(lgrid) and lgrid[j]<=A[r//2] else (1,2))
  ids=tuple((r,k) for r in R for k in pair(r))
  lam=rla[i]*lla[j]+(F(1,60) if (i,j)==(0,0) else 0)
  t=rb[i]*lb[j]
  if ids not in cache:
   det=int(Matrix.hstack(*(D[k] for k in ids)).det())
   expected=int(Matrix.hstack(*(Matrix(B[r]) for r in R)).det())**2
   for r in R:
    pp=pair(r);expected*=Q[r] if pp==(0,3) else (-1 if pp==(1,2) else 1)
   assert det==expected!=0
   cache[ids]=det,gram(ids)
  det, GG=cache[ids]; checks+=1
  for k in ids:cap[k]+=lam;marg[k]+=t
  Gsub+=lam*GG
  for l,p in enumerate((2,3,7)):rate[l]+=t*vp(det,p)
 assert all(x<=1 for x in cap.values())
 assert all(marg[r,i]==dr[r]*(A[r//2],1-A[r//2],1-vv[r//2],vv[r//2])[i] for r,i in D)
 rest=zeros(6)
 for k in D:rest+=(1-cap[k])*H[k]
 assert G0-Gsub==rest
 assert rate==list(map(F,('7/6','1/3','5/6')))
 tight.update(k for k in D if cap[k]==1)
print('readings',len(points),'right/left bands',len(rb),len(lb))
print('exact signed sectors',checks,'original label masses/caps',len(points)*24,'priced Gram identities',len(points))
print('tight labels zero-based right/left:',sorted(tight))
