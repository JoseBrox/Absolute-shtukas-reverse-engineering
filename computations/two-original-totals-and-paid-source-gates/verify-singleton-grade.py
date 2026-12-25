#!/usr/bin/env python3
"""Exact DC marked-coefficient and grade algebra controls, not physical rank."""
from fractions import Fraction as Q
from itertools import product

n=6
def e(i):return tuple(int(i==j) for j in range(n))
o=e(-1)
def add(*u):return tuple(sum(s) for s in zip(*u))
def sc(k,u):return tuple(k*a for a in u)
def P(k,u):return tuple(a if i<k else 0 for i,a in enumerate(u))
def eq(u,v,m):return all((a-b)%m==0 for a,b in zip(u,v))
def z(u,m):return eq(u,o,m)
def in_p(u,k,m):return eq(P(k,u),u,m)
def in_r(u,k,m):return z(P(k,u),m)
def rows(T):
 a,b,c,d,e0,f=T
 return add(a,b,c,e0),add(sc(2,a),c,d),add(c,sc(3,e0),f)

# Split-frame algebra control: true terminal N has distinct complement;
# its transition input and elementary earlier axes are not the same basis.
X=add(e(0),e(2),e(3));Y=add(e(1),e(4));F=add(e(0),e(5))
def N(u):return add(sc(u[3],X),sc(u[4],Y),sc(u[5],F))
assert N(X)==X and N(Y)==Y and N(F)==F and N(e(0))==o
assert P(3,N(X))==add(e(0),e(2)) and N(P(3,X))==o
assert P(1,X)==e(0) and P(1,Y)==o

# Exact one-frame support inequalities in normalized comparison units.
d0,d1,tl,l0,l1=map(Q,('0','1/100','19/20','99/100','21/20'))
below=(d1+tl)/2; above=(d0+l0)/2; top=(d1+l1)/2
assert d1-d0<l0-tl and below<above
interval=((below+above)/2,top+Q(1,100))
assert below<interval[0]<above<=top<interval[1]

full=paid=projected_fail=0
for p,h in product((2,3,7),range(1,7)):
 m=p**h
 for a,b in product((0,1,2,-1,p**(h-1)),repeat=2):
  u=add(sc(a,X),sc(b,Y))
  pm=P(2,u);q=add(u,sc(-1,pm))
  old=(o,sc(2,q),sc(3,pm),sc(3,q),sc(-1,pm),F)
  assert rows(old)==(sc(2,u),sc(3,u),F)
  assert in_r(old[1],1,m) and in_p(old[2],2,m) and in_r(old[3],2,m)
  assert in_p(old[4],3,m) and N(old[5])==old[5]
  force_grade=(o,sc(2,u),o,sc(3,u),o,F)
  assert rows(force_grade)==rows(old)
  assert all(N(v)==v for v in force_grade)
  legal=isinstance(m,int) and in_r(force_grade[1],1,m) and in_r(force_grade[3],2,m)
  assert legal==(((2*a)%m==0) and (3*a)%m==0 and (3*b)%m==0)
  assert legal==(z(sc(2,P(1,u)),m) and z(sc(3,P(2,u)),m))
  if p==3 and h in (1,2) and a==1 and b==0:
   assert not legal
   if h==2:assert all(not z(y,m) for y in rows(old))
  full+=1
  if z(sc(3,u),m):
   earlier=P(3,u);B=add(u,sc(-1,earlier))
   repaired=(o,B,o,o,earlier,o)
   assert in_r(B,1,m) and in_p(earlier,3,m)
   assert all(eq(x,y,m) for x,y in zip(rows(repaired),(u,o,sc(3,u))))
   refined=tuple(N(v) for v in repaired)
   assert refined==(o,u,o,o,o,o)
   assert all(eq(x,y,m) for x,y in zip(rows(refined),rows(repaired)))
   if not in_r(u,1,m):projected_fail+=1
   paid+=1
assert full==450 and projected_fail>0
print(f"{full} exact full-row grade gates; first-3 and depth-9 same ordinary output controls.")
print(f"{paid} paid repair controls with the same raw output; {projected_fail} forbidden projected earlier amplitudes.")
print("Overlapping total bands and earlier-projector noncommutation are distinct; native positivity uses AV, not this fixture.")
