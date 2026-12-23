#!/usr/bin/env python3
"""Finite signed coefficient control for the literal moving-band selection.
Source: the-prime-seven-rate-at-a-critical-endpoint-slope.md, published
0af11a9fbbdeef2084f17851fe8ba615caaff4b8. No score differentiation here.
"""
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form
from itertools import combinations
from fractions import Fraction

R={'1+':(1,2,0),'1-':(1,0,0),'2+':(1,1,1),'2-':(0,1,0),'3+':(1,0,3),'3-':(0,0,1)}
P={'1+','1-'}
BAND={
 'P1': (('1+','2+','3+'),'1-','2+'),
 'H12':(('1-','2+','3+'),'1+','2+'),
 'H23':(('1-','2-','3+'),'1+','2-'),
}

def column(r,l):
 c=((1,0),(0,1),(1,1),(1,7 if r=='2+' else 2))[l-1]
 return tuple(x*y for x in R[r] for y in c)
def table(band,leaf,repair):
 names,incoming,receiver=BAND[band]
 s_0=[(n,j) for n in names for j in ((1,4) if leaf=='P_V' or n in P else (1,3))]
 if not repair:return s_0
 s=s_0[:];s[s.index((receiver,4 if leaf=='P_V' else 3))]=(incoming,4)
 return s

def matrix(named,rows=tuple(range(6))):
 return Matrix([[column(*n)[i] for n in named] for i in rows])
def SNF(A):
 T=smith_normal_form(A,domain=ZZ);return tuple(abs(int(T[j,j])) for j in range(min(T.shape)) if T[j,j])
def vp(a,p):
 n=0
 while a%p==0:a//=p;n+=1
 return n

def caps(s):return {p:tuple(sum(min(h,vp(d,p)) for d in s) for h in (1,2,3)) for p in (2,3,7)}
expected_det={
 ('P1','P_V'):(28,48),('P1','B'):(2,24),
 ('H12','P_V'):(252,144),('H12','B'):(18,72),
 ('H23','P_V'):(72,144),('H23','B'):(18,72),
}
for band in BAND:
 for leaf in ('P_V','B'):
  old,new=[table(band,leaf,t) for t in (False,True)]; A,B=matrix(old),matrix(new)
  assert (A.det(),B.det())==expected_det[band,leaf]
  a,b=SNF(A),SNF(B)
  assert len(a)==len(b)==6
  print(band,leaf,'old det',A.det(),'new det',B.det(),'actual ratio',Fraction(B.det(),A.det()))
  print('  old names',old,'new names',new)
  print('  old Smith',a,'new Smith',b,'old/new caps (h=1,2,3)',caps(a),caps(b))
  delta=0; ex=None
  for d in range(1,7):
   for T in combinations(range(6),d):
    p,q=SNF(matrix(old,T)),SNF(matrix(new,T))
    assert len(p)==len(q)==d
    if caps(p)!=caps(q):
     delta+=1
     if ex is None:ex=T,p,q,caps(p),caps(q)
  print('  differing clipped row subsets',delta,'/63; first',ex)
