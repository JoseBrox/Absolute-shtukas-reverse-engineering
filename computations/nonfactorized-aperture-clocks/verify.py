#!/usr/bin/env python3
"""Exact replay of the original cyclic aperture with q=(2,3,7,2,3,7)."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from sympy import Matrix, ZZ, diag, eye
from sympy.matrices.normalforms import hermite_normal_form as hnf, smith_normal_form

names=('1+','1-','2+','2-','3+','3-')
q=dict(zip(names,(2,3,7,2,3,7)))
r=dict(zip(names,((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))))
triples=(('1+','2+','3+'),('1-','2+','3+'),('1-','2-','3+'),('1-','2-','3-'))
allm={1,2,3}
masks=[{j+1 for j,z in enumerate(B) if z} for B in product((0,1),repeat=3)]
def integer(A):
    assert all(x.q==1 for x in A)
    return A.applyfunc(int)
def B(k,mask):
    return Matrix.hstack(*(Matrix(r[nm])*(q[nm] if int(nm[0]) in mask else 1)
                           for nm in triples[k]))
def vp(a,p):
    a=abs(int(a)); assert a
    v=0
    while a%p==0:
        a//=p; v+=1
    return v
def sd(A,p,sh=0):
    D=smith_normal_form(integer(A),domain=ZZ)
    return tuple(vp(D[i,i],p)-sh for i in range(A.rows))

# Original left source lists, same integral chart for all three q values.
# These finite primitive models include genuine nonzero earlier and crossed graph spills.
n=24; I=eye(n); Vlo,Vhi,Alo,Ahi=14,16,17,23
rg={j:I[:,j]+I[:,n-1-j] for j in range(Vlo,n)}
rg[17]+=I[:,14];rg[19]+=I[:,17]+I[:,15];rg[22]+=I[:,19]+I[:,16]
C=I.copy()
for j in range(Vlo,Ahi): C[:,j]=rg[j]
Ci=C.inv(); E=list(range(Alo,Ahi))
G=Matrix.hstack(*(Ci*I[:,j] for j in E))
T=G[Alo:Ahi,:]; K=G[Vlo:Vhi,:]; kap=G[:Vlo,:]
assert C.det()==1 and T.det()==1 and T!=eye(len(E)) and any(K)
pivot={n-1-j for j in E}; free=[j for j in range(Vlo) if j not in pivot]
PF=Matrix.hstack(kap,*(eye(Vlo)[:,j] for j in free)); Fi=PF.inv(); Ti=T.inv()
assert abs(PF.det())==1
def chart(col):
    x,y=col[:n,0],col[n:,0]
    spill=x[Ahi]*I[:,0]
    x,y=Ci*(x-spill),Ci*(y-spill)
    coeff=Fi*y[:Vlo,0]; z=coeff[:len(E),0]
    t=z-Ti*(y[Alo:Ahi,0]-x[Alo:Ahi,0])
    eta=y[Vlo:Vhi,0]-K*z
    return Matrix(list(x)+list(z)+list(t)+list(eta)+list(coeff[len(E):,0])+[y[Vhi],y[Ahi]])
J=eye(2*n); Z=Matrix.hstack(*(chart(J[:,i]) for i in range(2*n))); assert abs(Z.det())==1
top=n+2*len(E); Fstart=top+Vhi-Vlo
def left_paid(a,v):
    return ({n+i if j<a else n+len(E)+i for i,j in enumerate(E)}
        |set(range(top,top+v-Vlo))|set(range(Fstart,Fstart+len(free))))
def left_source(a,v,s):
    groups=(([I[:,j] for j in range(a)],(1,0)),([I[:,j] for j in range(a,n)],(0,1)),
            ([rg[j] for j in range(v,n)],(1,1)),([I[:,j] for j in range(v)],(1,s)))
    return Matrix.hstack(*(Matrix.vstack(x*z,y*z) for bb,(x,y) in groups for z in bb))
for a,v,s in product((17,20,23),(14,15,16),(2,3,7)):
    paid=left_paid(a,v)
    assert hnf(integer(Z*left_source(a,v,s)))==diag(*(s if j in paid else 1 for j in range(2*n)))
for v1,v3 in product((14,15,16),repeat=2):
    assert len(left_paid(23,v1)|left_paid(17,v3))==max(v1,v3)+6
print('27 literal left raw Hermite forms and 9 paid-axis unions')

# Full literal right source graphs, two own readings, all left-axis charge masks.
# Last right name uses Q_3, not the R_3 graph used by the first two.
n=18; I=eye(n); e=[I[:,j] for j in range(n)]
rg={j:e[j]+e[n-1-j] for j in range(10,n)}
rg[15]+=e[12];rg[16]+=e[10]
def col(nm,x,mask):
    a=q[nm] if int(nm[0]) in mask else 1
    return Matrix.vstack(*(a*c*x for c in r[nm]))
for t1,t2,t3 in ((11,13,16),(10,14,15)):
    L=(e[:t1],[rg[j] for j in range(t1,n)],
       e[:t2],[rg[j] for j in range(t2,n)],e[:t3],e[t3:])
    a0=I.copy(); a2=I.copy()
    for j in range(t1,n): a0[:,j]=rg[j]
    for j in range(t1,t3): a2[:,j]=rg[j]
    C=diag(a0.inv(),a0.inv(),a2.inv())
    assert C.det()==1
    atoms=[0]*t1+[1]*(t2-t1)+[2]*(t3-t2)+[3]*(n-t3)
    for mask in masks:
        original=Matrix.hstack(*(col(nm,z,mask) for nm,bb in zip(names,L) for z in bb))
        model=Matrix.hstack(*(col(nm,e[j],mask) for j,k in enumerate(atoms) for nm in triples[k]))
        assert hnf(integer(C*original))==hnf(model)
        integer(126*original.inv())
print('16 complete right raw Hermite forms with moving, nonzero terminal spill')

# Ordinary one-block Smith factors and all relative 3-adic charged configurations.
for k,mask in product(range(4),masks):
    S=B(k,mask); integer(126*S.inv())
    for p in (2,3,7):
        nc=sum(q[nm]==p and int(nm[0]) in mask for nm in triples[k])
        if p==3 and k in (1,2): expected=((0,0,1),(0,0,2),(0,1,2))[nc]
        else: expected=(0,)*(3-nc)+(1,)*nc
        assert sd(S,p)==expected
assert any(x.q!=1 for x in 42*B(1,{1}).inv())
for i,j,k,l in product((0,1),repeat=4):
    a={nm for nm,z in ((1,i),(3,j)) if z}; b={nm for nm,z in ((1,k),(3,l)) if z}
    assert sd(9*B(2,a).inv()*B(1,b),3,2)==(-1-max(i,j),k*l-i*j,1+max(k,l))
print('96 one-block prime Smith lists; conductor 126, not 42; 16 signed relative cases')

# Exact rational compensated cube, original rank weights and the two-reading benchmark.
b=F(1,48000); v=F(2,3)
A=(F(408,480),F(404,480),F(400,480)); g=A[0]-A[2]
def prm(x,u,z):
    a=(F(2,3)+x,F(3,4)+u,F(5,6)+z); a1,a2,a3=a
    W=((a1,1-a2,0),(1-a1,0,a3),(0,a2,1-a3))
    assert abs(Matrix(W).det())>F(1,8)
    split=Matrix(W).inv()*Matrix((-v*(x-u),4*v*(x-z),-v*(u-z)))
    V=tuple(v+F(y) for y in split)
    means=tuple((sum(a*z for a,z in zip(Wi,V))+(2*(a3-a1) if p==3 else 0))/6
                for p,Wi in zip((2,3,7),W))
    assert means==(F(11,108),F(5,27),F(11,108))
    return a,V
for x,u,z in tuple(product((-b,b),repeat=3))+((0,0,0),(0,b,0)):
    prm(x,u,z)
a,V0=prm(0,0,0); _,V1=prm(0,b,0)
Lp=40*b/(31+36*b); Km=16*b/(31+36*b)
assert V1==(v+Lp,v-24*b/(31+36*b),v-Km)
vs=sorted(set(V0+V1))
left=[(vs[0]-g,allm,allm),(2-vs[-1]-g,set(),set())]
for x,y in zip(vs,vs[1:]):
    left.append((y-x,*({j+1 for j,t in enumerate(V) if t>=y} for V in (V0,V1))))
for x,y in zip(A[:0:-1],A[1::-1]):
    mask={j+1 for j,t in enumerate(A) if t>=y}
    left.extend(((y-x,mask,mask),(y-x,allm-mask,allm-mask)))
a1,a2,a3=a
right=((a1,0,0),(a2-a1,1,1),(b,2,1),(a3-a2-b,2,2),(1-a3,3,3))
assert sum(x[0] for x in left)==2 and sum(x[0] for x in right)==1
for p,mu in zip((2,3,7),(F(11,108),F(5,27),F(11,108))):
    ls=[defaultdict(F),defaultdict(F)]; ly=defaultdict(F)
    for (w,k,j),(z,m,f) in product(right,left):
        S,T=B(k,m),B(j,f)
        for d in sd(126*S.inv()*T,p,vp(126,p)): ly[d]+=w*z/6
        for P,l in zip((S,T),ls):
            for d in sd(P,p): l[d]+=w*z/6
    assert sum(ly.values())==1 and sum(k*z for k,z in ly.items())==0
    for l,V in zip(ls,(V0,V1)):
        assert sum(l.values())==1 and sum(k*z for k,z in l.items())==mu
        s=(a3-a1)*(max(V[0],V[2])+g)/6 if p==3 else 0
        assert l[2]==s and l[1]==mu-2*s and l[0]==1-mu+s
    if p==3:
        U0=v+g
        assert ls[0][2]==F(41,2160) and ls[1][2]-ls[0][2]==F(5,6696162)
        assert tuple(ly[k] for k in (-2,2,-1,1))==(
            b*U0/6,b*(U0+Lp)/6,(b*(2-U0)+a3*Km)/6,
            (b*(2-U0)+(1-a1-2*b)*Lp)/6)
        assert sum(k*k*z for k,z in ly.items())==F(33332929,1071385920000)
print('10 genuine compensated quantile points, exact depth-1 gap, p3 relative clock variance')
