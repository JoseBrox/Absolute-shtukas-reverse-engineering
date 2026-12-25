#!/usr/bin/env python3
"""FC exact true-strip geometry and finite conditional stencil controls."""
from fractions import Fraction as F
from itertools import product
r=F(1,192000000); ka=F(1,16); omega=r/9; lam=r/256; eta=lam/32
a0=F(43,100);t0=F(97,100)
def contains(x,y):return x[0]<=y[0]<=y[1]<=x[1]
def width(x):return x[1]-x[0]
guards=0
for n in (9,10,16,27,64,256):
 for t in (1,2,(n-1)//2):
  if not 1<=t<n/2:continue
  i0=n-t+1
  for theta in (-eta/8,0,eta/8):
   s=[i*omega/n for i in range(n+1)]
   L=[a0-3*r/2+x-theta for x in s]
   R=[a0+3*r/2+x+theta for x in s]
   f=[t0-r+ka*x+theta for x in s]
   e=[t0+r-ka*x-theta for x in s]
   C=(L[t],R[n-t]); Bound=(R[n-t],R[n])
   H=(L[0],R[n]);T=(t0-lam/2+theta,t0+lam/2-theta)
   E=(L[i0],R[n]);TE=(f[i0],e[n]);Tn=(f[n],e[n])
   Star=(L[t],R[n]);TS=(T[0],e[n])
   D=(L[n],R[n-t]);J=(L[i0],L[n])
   assert L[t]<=L[i0]<=L[n]<R[n-t]<R[n]
   assert f[i0]<=f[n]<T[0]<T[1]<e[n]
   assert contains(H,Star) and contains(Star,E)
   assert contains(Tn,TS) and contains(TS,T) and contains(TE,Tn)
   assert width((f[i0],f[n]))==ka*omega*(t-1)/n
   assert width(J)==omega*(t-1)/n and width(Bound)==omega*t/n
   assert (E[0],C[1])==(J[0],D[1]) and J[1]==D[0]
   for i in range(i0,n+1):
    Ai=(L[i],R[i]);Ti=(f[i],e[i])
    assert contains(E,Ai) and contains(Star,Ai) and contains(Ti,TS)
    assert contains(Ti,Tn)
    assert (L[i],R[n-t])==(min(L[i],D[0]),D[1])
   if t==1:assert E==(L[n],R[n]) and TE==Tn and width(J)==0
   guards+=1
# Six earlier coordinates J0,J1,D,b0,b1,b2. Three live right-head template
# rows and shared terminal elementary columns: n input, far-left E collar,
# and upper moving input admitted at the two earlier heads but not E.
A0=[0,1,2,3]; A1=[1,2,3,4]; An=[2,3,4,5]; E=range(6)
B=[3,4,5];D=[2];J=[0,1]
cols_cases=[
 [(0,1,0,0,1,0),(0,-1,0,0,0,0),(1,0,0,0,0,1)],
 [(0,1,0,0,1,0),(1,0,0,0,0,0),(0,-1,0,0,0,0)],
 [(1,1,1,2,1,0),(1,-1,0,1,0,1),(0,0,1,0,2,1)],
 [(1,-2,0,1,1,2),(2,0,1,1,0,1),(1,1,0,2,-1,0)],
 [(2,0,1,1,2,0),(0,1,0,1,0,0),(1,-1,2,0,2,0)],
 [(0,2,0,0,1,0),(0,0,0,1,0,1),(0,-2,0,0,0,1)],
 [(0,2,0,1,0,0),(2,-2,0,0,2,0),(0,1,2,1,1,0)],
 [(1,0,2,0,0,1),(0,0,0,0,1,2),(2,1,-1,0,1,0)]
]
def pick(x,I):return tuple(x[i] for i in I)
def output(C,v,P):return tuple(sum(a*b for a,b in zip(row,v))%P for row in zip(*C))
def image(C,P,I,k=None):
 return {pick(output(C,v,P),I)for v in product(range(P),repeat=len(C))}
def neutral(C,P,Z,I):
 return {pick(z,I) for v in product(range(P),repeat=len(C))
          if not any(pick(z:=output(C,v,P),Z))}
def paid(X,p,j):
 h=j+(p==3);mod=p**h
 return {tuple((3*z)%mod for z in v)for v in X}
checks=pos=neg=0
for p,j in [(2,1),(2,2),(2,3),(3,1),(3,2),(7,1)]:
 P=p**j
 for cols in cols_cases:
  Tn=cols[:1];TE=cols[:2];Tmid=[cols[0],cols[2]];Ti=cols
  S=neutral(Tn,P,D,B)
  U0=neutral(Tn,P,D+J,B)
  Ve=neutral(TE,P,D+J,B)
  W=S&Ve
  I0=image(Ti,P,A0);I1=image(Tmid,P,A1)
  Old={b for b in S if pick((0,0,0)+b,A0) in I0 and pick((0,0,0)+b,A1) in I1}
  assert U0<=W&Old
  # Exact quotient from the one E terminal collar, and exact internal-strip quotient.
  l=[]; s=[]
  for t in product(range(P),repeat=2):
   x=output(TE,t,P)
   if not any(pick(x,D+J)):l.append((t[1],pick(x,B)))
  for v in range(P):
   x=output(Tn,(v,),P)
   if not any(pick(x,D)):s.append((pick(x,J),pick(x,B)))
  assert len(Ve)//len(U0)==len({x for x,b in l})//len({x for x,b in l if not any(b)})
  assert len(S)//len(U0)==len({x for x,b in s})//len({x for x,b in s if not any(b)})
  assert len(W)//len(W&Old)<=len(Ve)//len(U0)<=P
  assert len(Old)//len(W&Old)<=len(S)//len(U0)<=P**2
  assert paid(W&Old,p,j)==paid(W,p,j)&paid(Old,p,j)
  assert len(paid(W,p,j))==len(W) and len(paid(Old,p,j))==len(Old)
  if cols is cols_cases[0]:assert W-Old and not Old-W
  if cols is cols_cases[1]:assert Old-W and not W-Old
  checks+=1;pos+=W!=W&Old;neg+=Old!=W&Old
print(f'FC {guards} exact original cross/head/terminal guards, including t=1.')
print(f'FC {checks} finite conditional stencil controls ({pos} positive, {neg} negative discrepancies), exact paid injections.')
print('FC finite incidence controls are not native W signs or source realizations.')
