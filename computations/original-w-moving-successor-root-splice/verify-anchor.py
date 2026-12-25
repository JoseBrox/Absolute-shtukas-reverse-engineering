#!/usr/bin/env python3
"""Synthetic anchor/one-correction and joint-floor controls, not native ranks."""
from itertools import product
from math import gcd,lcm
from random import Random
rng=Random(17073)
def mul(s,v):return tuple(s*x for x in v)
def add(*u):return tuple(map(sum,zip(*u)))
def minus(u,v):return add(u,mul(-1,v))

# Label order L,O_internal,D_n,B_old,R_entering,B_tail.
# T_n: anchor columns z_b,z_r,z_t, and an actual neutral at b=0.
zb=(1,0,0,1,0,0);zr=(2,0,0,0,1,0);zt=(6,0,0,0,0,1);z0=(6,0,0,0,0,0)
# T_+=T_n + a second entering donor and an independent inner donor.
ur=(14,0,0,0,1,0);uo=(7,1,0,0,0,0)
# T_i adds the unit lower or upper collar donor. Crossed source
# supplies the internal correction, with actual B_R and D_n zero.
uw=(1,0,0,0,0,0)
a_i=lambda v:v[:4]
a_plus=lambda v:v[1:5]
both=lambda v:v[:5]
B=lambda v:v[3:]
O=lambda v:v[1:4]
assert B(z0)==(0,0,0)
# Old zero O and successor zero produce distinct diagonal indices.
gwide=gcd(zr[0],zt[0],z0[0],ur[0],uw[0])
gnarr=gcd(zr[0],zt[0],z0[0],ur[0])
gone=gcd(zt[0],z0[0],ur[0]-zr[0])
assert (gwide,gnarr,gone)==(1,2,6)
cases=interchanges=unit_distinct=0
for b in product(range(-4,5),repeat=3):
 x=(0,0,0,*b);z_n=add(*(mul(a,w)for a,w in zip(b,(zb,zr,zt))))
 z=mul(z_n[0],uw)
 w0=(0,)*6
 assert B(z_n)==b and B(z)==(0,0,0) and a_plus(w0)==a_plus(z)
 d=z[0];cases+=1
 unit_distinct+=(d%gnarr==0 and d%gone!=0)
 # Actual same-b anchor and crossing mutations, nontrivial successor neutral.
 for _ in range(3):
  za=add(z_n,mul(rng.randrange(-8,9),z0))
  zz=mul(za[0],uw)
  w=add(mul(rng.randrange(-8,9),z0),mul(rng.randrange(-8,9),minus(ur,zr)),mul(rng.randrange(-8,9),zt))
  assert B(za)==b and B(zz)==(0,0,0) and a_plus(zz)==a_plus(w)
  assert (minus(zz,w)[0]-d)%gone==0
  interchanges+=1
 # Use explicit ordinary correction generators for all available classes.
 for g,generator,two in ((gwide,uw,False),(gnarr,zr,False),(gone,z0,True)):
  if d%g==0:
   fixed=minus(z_n,mul(d//g,generator))
   assert a_i(fixed)==a_i(x)
   if two:assert a_plus(fixed)==a_plus(x)
 assert ((d%gone==0) <= (d%gnarr==0)) and ((d%gnarr==0) <= (d%gwide==0))
print('Anchored integral coefficient cases:',cases,'; same-b representative changes:',interchanges,'; narrow but not common-source examples:',unit_distinct)

# Full observation couples a left name and old-prefix right name.
# Map (l, b_old,r,t) -> (l+b_old,r,t) mod m; left l runs p**s Z.
# Enumerate complete *ordinary* membership reducing to this ambient floor.
floors=absorbed=0
for p,j,s in product((2,3,5),(1,2),(0,1,2)):
 m=p**j; leftstep=gcd(m,p**s); H=(range(leftstep),range(m),range(m))
 def ambient(b):
  old,r,t=b
  return ((old%leftstep),r%m,t%m)
 observed={1:set(),2:set(),6:set()}
 # Extra multiples of m beyond observations use true ordinary residues mod gcd.
 zstep=lcm(m,gone)
 for old,r,t in product(range(zstep),repeat=3):
  a=ambient((old,r,t));d=old+2*r+6*t
  for g in observed:
   if d%g==0:observed[g].add(a)
 F=(leftstep,m,m)
 floor_gen=gcd(gone,F[0],2*F[1],6*F[2])
 gate_effective={g:gcd(g,floor_gen) for g in observed}
 for g in observed:
  assert observed[g]=={a for a in product(*H) if (a[0]+2*a[1]+6*a[2])%gate_effective[g]==0}
  assert len(observed[1])//len(observed[g])==gate_effective[g]
 assert len(observed[2])//len(observed[6])==gate_effective[6]//gate_effective[2]
 floors+=1;absorbed+=gate_effective[6]<gcd(gone,m)
print('Exact coupled observation/diagram quotients:',floors,'; strict credit vs split observation:',absorbed)
print('Scope: exact coefficient controls only; no native conditional rank or moving all-prime sum measured.')
