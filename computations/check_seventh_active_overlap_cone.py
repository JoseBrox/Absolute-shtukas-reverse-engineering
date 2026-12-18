#!/usr/bin/env python3
"""Exact table tests for orbit seven and the saturated eighth obstruction."""
from pathlib import Path
import runpy
import sympy as S
from itertools import product
from collections import Counter
Q=runpy.run_path(Path(__file__).with_name('check_three_more_same_private_orbits.py'))
J=Q['J'];W=J['W'];p=J['p']; es=Q['es']; hp,ht,nt=Q['AA'],Q['BB'],Q['CC']
Y,Z,T=Q['YY'],Q['ZZ'],Q['TT']; A4,A5,A6=Q['R']
def fold(w,pi):
 a=list(w);f=(w[0],w[1],w[0]*w[1]);a[0],a[1]=f[pi[0]],f[pi[1]];return tuple(a)
def orbit2(key):
 r=tuple(int(c,16)for c in key)
 return [J['canon'](r[W.index(fold(w[2:]+w[:2] if d else w,pi))]for w in W)
         for d,pi in product((0,1),((0,1,2),(1,0,2),(2,0,1)))]
R7=orbit2('0111123451116111');R8=orbit2('0123044450006000')
H=es(R7[0]);H8=es(R8[0]); h6=Q['h'][2]
assert H==J['h0'] and H8==h6
assert len(set(R7+R8+A6))==18
def sect(w):return (int((w[0]+w[1]+2)/2),int((w[2]+w[3]+2)/2))
def gM(w):return sect(w)==(1,1)
def gL(w):return sect(w)in ((1,0),(2,0))
def gO(w):return sect(w)==(0,0)
assert [sum(s(w)for w in W)for s in (gM,gL,gO)]==[4,3,1]
for i in range(4):
 for w in W:
    t=i^1; sp=tuple(w[k]for k in range(4)if k not in (i,t))
    if w[i]==-1 and w[t]==1 and sp[0]==sp[1]:
        z=list(w);z[i]=1;z=tuple(z)
        assert all(g(w)==g(z) for g in (gM,gL,gO))
d=S.sqrt(S.Rational(3,7)); low=2/S.sqrt(7)
vals=[2*d*int(gM(w))+(4*low/S.sqrt(3))*int(gL(w))for w in W]
assert S.simplify(sum(v*v for v in vals)/16)==1
assert S.simplify(sum(vals)/16-d)==0 and sum(x*int(gO(w))for x,w in zip(vals,W))==0
assert S.simplify(sum(2*x*int(gM(w))for x,w in zip(vals,W))/16-d)==0
eta_A=(0,1,4); eta_B=(1,4,5)
assert tuple(sorted((5,1,3,2,4,0)[i]for i in eta_A))==eta_B

N=H-H*H/4;s7=S.sqrt(2*N/3)
V=Q['V'];la,mu=Q['la'],Q['mu']
M={'Y':(hp/2,0,S.sqrt(hp-hp*hp/2),d),
   'Z':(hp/2,0,S.sqrt(hp-hp*hp/2),d),
   'T':(ht/4,ht/4,S.sqrt(2*nt/3),0),
   '4':(Q['a'][0],Q['b'][0],S.sqrt(V[0]),d),
   '5':(Q['a'][1],Q['b'][1],S.sqrt(V[1]),la*d),
   '6':(Q['a'][2],Q['b'][2],S.sqrt(V[2]),d)}
K={};comp=0
def rec(P,Q,z):
 global comp
 X,Y0=tuple(sorted(Counter(P).values())),tuple(sorted(Counter(Q).values()))
 key=(X,Y0,J['signature'](P,Q))
 if X==Y0:key=min(key,(Y0,X,J['signature'](Q,P)))
 assert S.expand(K.setdefault(key,z)-z)==0,(key,K[key],z)
 f,g,ind=J['relations'](P,Q)
 assert not ind and (not f or S.expand(z-es(P))==0) and (not g or S.expand(z-es(Q))==0)
 comp+=int(f or g)
for i,P in enumerate(R7):
 d0,k=divmod(i,3)
 for _,Q,v in J['old']:
    a,b,u,v=v; rec(P,Q,H/4*(a+b+p*(u+v)))
 for j,Q in enumerate(J['base']+J['R']):
    rec(P,Q,H/4*(J['baseh'][j] if j<4 else J['h']))
 for fam,RR in zip(M,(Y,Z,T,A4,A5,A6)):
    a,b,s,m=M[fam]
    for j,Q in enumerate(RR):
        d1,k1=divmod(j,3)
        rec(P,Q,H/2*(a+b)+(s*s7*m*(1 if k==k1 else -1)if d0==d1 else 0))
 for j,Q in enumerate(R7):
    if j>i:rec(P,Q,H*H/4-N/3)
assert (len(K),comp)==(59,6),(len(K),comp)

# Distinct old split labels have the same physical pair table with the
# eighth candidate. In the word+invisible-grade family they pin x=y:
# (x/2+y)=(3y/2), then full J pins x+y=H8/2.
r,u,z,y,t=R8[0],A6[0],Z[0],Y[0],T[0]
name1=('C',2,0,1,()); name2=('C',2,3,1,())
C1=next(P for name,P,v in J['old']if name==name1)
C2=next(P for name,P,v in J['old']if name==name2)
assert J['signature'](r,C1)==J['signature'](r,C2)
assert J['signature'](r,z)==J['signature'](u,y)
assert J['relations'](r,t)==(False,True,False)
print("seventh: 59 exact physical classes, 6 comparable instances; eighth: exact full-base alias and obstruction witnesses")
