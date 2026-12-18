#!/usr/bin/env python3
"""Exact table and coefficient checks for the next three common private orbits."""
from pathlib import Path
import runpy
from collections import Counter
import sympy as S
from itertools import product, permutations

T0=runpy.run_path(Path(__file__).with_name('check_third_active_reveal_five_orbit.py'))
P,J,YY,ZZ,TT,AA,BB,CC=map(T0.get,('P','J','YY','ZZ','T','hp','H','N'))
W=J['W'];p=J['p']; es=T0['es']; l7=T0['log7']; H0=J['h0']; Jforms=J['R']; Ubase=J['base']
def raw4(w,d,k,j):
 a,B=w[:2],w[2:]
 if d:a,B=B,a
 plus=(1,1);pos=(J['ray'](a,k)==1)
 if j==0:
    if a==plus:return (0,0)
    if pos:return (1,B)
    return (2,a) if B==plus else (0,1)
 if j==1:
    if a==plus:return (0,0)
    if pos and B!=plus:return (1,B)
    if not pos and B==plus:return (2,a)
    return (0,1)
 if a==plus:return (0,int(B!=plus))
 if pos and B!=plus:return (1,B)
 if not pos and B==plus:return (2,a)
 return (0,0)
R=[[J['canon'](raw4(w,d,k,j)for w in W)for d,k in product(range(2),range(3))]for j in range(3)]
assert [''.join(str(t)for t in V[0])for V in R]==['0000123456667666','0000123451116111','0111023450006000']
assert len(set(sum(R,[])))==18
h=[p+S.Rational(17,8),S.Rational(7,2)-7*l7/16,2+p/2]
assert all(es(P)==h[j]for j in range(3)for P in R[j])
for j,d,k in product(range(3),range(2),range(3)):
    for pi in permutations(range(3)):
        for t in range(2):
            assert J['canon'](raw4(P['fold'](w,t,pi),d,k,j)for w in W)==R[j][3*d+(pi[k] if t==d else k)]

# The variances are positive and beta_5<beta_4:
# 79/50<log2 3<8/5 and 2807/1000<log2 7<2808/1000.
assert 2**79<3**50<2**80 and 2**2807<7**1000<2**2808
p_lo,p_hi=1-S.Rational(3,8)*S.Rational(80,50),1-S.Rational(3,8)*S.Rational(79,50)
assert 2<S.Rational(7,2)-S.Rational(7,16)*S.Rational(2808,1000)
assert S.Rational(7,2)-S.Rational(7,16)*S.Rational(2807,1000)<p_lo+S.Rational(17,8)<p_hi+S.Rational(17,8)<4
a=[S.S(1),S.S(1),h[2]/4]; b=[h[0]/2-1,h[1]/2-1,h[2]/4]
V=[S.factor(H-2*(x*x+y*y))for H,x,y in zip(h,a,b)]
la2=b[1]*(1-b[0])/(b[0]*(1-b[1]));la=S.sqrt(la2); mu=S.sqrt(1-la2)
d=2*b[1]*(1-b[0])
assert S.factor(d*d-V[0]*V[1]*la2)==0
assert S.expand(2*(a[0]*a[1]+b[0]*b[1])+d-h[1])==0
# Two physical supports, masses 1/4 and 1/16, unit L2 amplitudes D and O.
DM=lambda w:sum(w[:2])==sum(w[2:])==0
Lo=lambda w:all(x==-1 for x in w)
assert sum(DM(w)for w in W)==4 and sum(Lo(w)for w in W)==1
assert all(not(DM(w)and Lo(w))for w in W)
for k in range(4):
    paired=k^1
    for w in W:
        far=tuple(w[i]for i in range(4)if i not in (k,paired))
        if w[k]==-1 and w[paired]==1 and far[0]==far[1]:
            q=list(w);q[k]=1
            assert not(DM(w)or Lo(w)or DM(q)or Lo(q))
Hid=[[S.Rational(1,2),1,0],
     [la/2+mu/4,la,mu],
     [1,S.Rational(1,2),S.Rational(1,4)]]
def coeff(j,k):
    if j==k:return V[j]
    if (j,k)==(0,1):return d
    if (j,k)==(0,2):return S.sqrt(V[j]*V[k])/2
    if (j,k)==(1,2):return S.sqrt(V[j]*V[k])*(la/2+mu/4)
    raise AssertionError((j,k))
profiles={}; comp={}
def record(P,Q,z,kind,swappable=False):
    key=J['signature'](P,Q)
    if swappable:key=min(key,J['signature'](Q,P))
    assert S.expand(profiles.setdefault(key,z)-z)==0,(kind,key,profiles[key],z)
    f,g,ind=J['relations'](P,Q)
    assert not ind and (not f or S.expand(z-es(P))==0) and (not g or S.expand(z-es(Q))==0),(kind,z,es(P),es(Q),f,g)
    if f or g: comp[kind]=comp.get(kind,0)+1
for j,RR in enumerate(R):
    for i,Q in enumerate(RR):
        d0,k=divmod(i,3);A,B=(a[j],b[j]) if not d0 else (b[j],a[j])
        for name,P,v in J['old']:
            x,y,u,v=v
            record(Q,P,A*(x+p*u)+B*(y+p*v),'old240')
        for s,P in enumerate(Ubase+Jforms):
            if s<4:x,y=J['basea'][s];z=2*(A*x+B*y)
            else:z=A+2*J['b']*B if s<7 else B+2*J['b']*A
            record(Q,P,z,'old nonlinear10')
        for s,P in enumerate(YY+ZZ+TT):
            m=s//6;d1,k1=divmod(s%6,3)
            z=(B if d1 else A)*AA if m<2 else BB*(A+B)/2
            oldvar=AA-AA**2/2 if m<2 else (BB-BB**2/4)*2/3
            if d0==d1:z+=S.sqrt(V[j]*oldvar)*Hid[j][m]*(1 if k==k1 else -1)
            record(Q,P,z,'old active18')
    for s,SS in enumerate(R[j:],j):
        for i,Q in enumerate(RR):
            d0,k=divmod(i,3);A,B=(a[j],b[j])if not d0 else (b[j],a[j])
            for t,P in enumerate(SS):
                if s==j and t<=i:continue
                d1,k1=divmod(t,3);x,y=(a[s],b[s])if not d1 else (b[s],a[s])
                z=2*(A*x+B*y)+(coeff(j,s)*(1 if k==k1 else -1)if d0==d1 else 0)
                record(Q,P,z,'new-new',swappable=True)
print("three more private orbits:",len(profiles),"complete new physical table types,",comp)
