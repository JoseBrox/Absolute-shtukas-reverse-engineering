#!/usr/bin/env python3
"""Exact finite algebra checks for AJ; no physical metric is assigned to Gaussian W."""
from itertools import product
from sympy import Matrix, Rational as F, symbols, expand, factor, diff, eye, zeros, diag
from sympy import kronecker_product as K

def H(n):
    v=Matrix([1+j%2 for j in range(n)])
    return eye(n)+v*v.T

def flags(n):
    e=eye(n)
    def p(i):return e[:,:i]
    def q(i):return e[:,i:]
    def r(i):
        return Matrix.hstack(*(e[:,j]+e[:,0] for j in range(i,n)))
    return p,q,r

def angle2(P,Q,H):
    V=Matrix.hstack(P,Q)
    return (P.T*H*P).det()*(Q.T*H*Q).det()/(V.T*H*V).det()

bc=[Matrix(x) for x in [(1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1)]]
qs=(2,3,7,2,3,7)
colsL=lambda q:[Matrix(x) for x in [(1,0),(0,1),(1,1),(1,q)]]
B0=Matrix.hstack(*(K(B,C) for B,q in zip(bc,qs) for C in colsL(q)))
assert sum(x*x for x in B0)==424

def left_factor(n,A,V,q):
    p,qt,r=flags(n)
    D=(p(A),qt(A),r(V),p(V))
    L=Matrix.hstack(*(K(c,d) for c,d in zip(colsL(q),D)))
    E=diag(*D)
    return D,L,E*L.inv()

# Full left exact volume formula, genuine prefix/suffix tags.
n=5; HA=H(n); p,Q,R=flags(n)
rm=0
for A,V,q in product((3,4),(1,2),(2,3,7)):
    d0,F0,T0=left_factor(n,A,V,q)
    _,_,Tp=left_factor(n,A,2,q)
    S=Matrix.hstack(p(A),Q(A))
    B=Q(A)*S.inv()[A:,:]
    U=Matrix.vstack(Matrix.hstack(eye(n)-B,p(V)),Matrix.hstack(-B,p(V)))
    assert Tp[2*n:3*n,:]*U==zeros(n,U.cols)
    T=Tp*U
    actual=(T0.T*K(eye(4),HA)*T0).det()/HA.det()**2
    prefix=(T.T*K(eye(4),HA)*T).det()/(U.T*K(eye(2),HA)*U).det()
    assert actual==prefix*angle2(p(V),R(V),HA)*angle2(p(A),Q(A),HA)/angle2(p(V),Q(A),HA)
    assert all(x.q==1 for x in q*F0.inv())
    rm+=1

# Full six-row literal marked map and common induced tensor determinant.
nr,nl=4,3
HR,HL=H(nr),H(nl); pr,qr,rr=flags(nr); pl,ql,rl=flags(nl)
dr=(pr(1),rr(1),pr(2),rr(2),pr(3),qr(3))
FR=Matrix.hstack(*(K(c,d) for c,d in zip(bc,dr)))
sourceR=1
for d in dr:sourceR*=(d.T*HR*d).det()
invR=sourceR/(FR.det()**2*HR.det()**3)
angleR=angle2(dr[0],dr[1],HR)*angle2(dr[2],dr[3],HR)*angle2(dr[4],dr[5],HR)
assert invR==angleR/3**4
terms=[]; source=1; pred=invR**(2*nl); detpred=abs(FR.det())**(2*nl)
ang=angleR**(2*nl); markdims=[]
for b,d,q in zip(bc,dr,qs):
    dl,FL,_=left_factor(nl,2,1,q)
    sourceL=1
    for v,z in zip(colsL(q),dl):
        terms.append(K(K(b,v),K(d,z)))
        markdims.append(d.cols*z.cols)
        source*=((d.T*HR*d).det()**z.cols)*((z.T*HL*z).det()**d.cols)
        sourceL*=(z.T*HL*z).det()
    pred*=(sourceL/(FL.det()**2*HL.det()**2))**d.cols
    angleL=angle2(dl[0],dl[1],HL)*angle2(dl[3],dl[2],HL)
    assert sourceL/(FL.det()**2*HL.det()**2)==angleL/q**2
    ang*=angleL**d.cols
    detpred*=abs(FL.det())**d.cols
FULL=Matrix.hstack(*terms)
assert FULL.rows==FULL.cols==6*nr*nl
fd=FULL.det(method='domain-ge')
assert abs(fd)==detpred
assert source/(fd**2*HR.det()**(6*nl)*HL.det()**(6*nr))==pred
assert all(x.q==1 for x in 126*FULL.inv())
price=[F(j+1,j+2) for j in range(24)]
PZ=1
for q,dim in zip(price,markdims):PZ*=q**dim
Gram=B0*diag(*price)*B0.T
ref2=Gram.det()**(nr*nl)/PZ
residual_exp=ref2/detpred**2
lift2=ref2*pred
assert lift2/residual_exp==ang and ang>1

# Exact W compensators and derivative factorization on the actual cube.
u,z=symbols('u z'); b=F(1,48000)
D=72*u*z+36*u+30*z+31
T=144*u*z*z+144*u*z-20*u+60*z*z+124*z-31
R=144*z*z-102*z-31
U=1008*u*u+1824*u+713
raw=[-2*(72*u*z*z-60*u*z-20*u-18*z*z+9*z),
     -24*(2*u*z+u+4*z*z-2*z),
     -4*(36*u*z+4*u+23*z)]
df=((-8*(6*z+5)*R,-18*(4*u-1)*T),
    (24*(2*z+1)*R,-48*T),(16*R,-4*U))
for n,pair in zip(raw,df):
    for x,r in zip((u,z),pair):
        assert expand(diff(n,x)*D-n*diff(D,x)-r)==0
assert 31-72*b*b-66*b>30 and 144*b*b+102*b-31<0
assert 144*b**3+204*b*b+144*b-31<0 and 713-1824*b>0
W=Matrix([[F(2,3),F(1,4)-u,0],[F(1,3),0,F(5,6)+z],[0,F(3,4)+u,F(1,6)-z]])
rhs=Matrix([F(2,3)*u,-F(8,3)*z,F(2,3)*(z-u)])
assert all(expand(a)==0 for a in W*Matrix(raw)-D*rhs)
corners=list(product((0,b),repeat=2))
def mass(n,c):return (n/D).subs({u:c[0],z:c[1]})
assert [max(corners,key=lambda c:mass(r,c)) for r in raw]==[(b,0),(0,b),(0,0)]
assert [min(corners,key=lambda c:mass(r,c)) for r in raw]==[(0,b),(b,0),(b,b)]
print(f"{rm} exact left inverse/tag volume cases; full original q mixed six-row determinant and 126 membership; strict versus corrected priced residual identity")
print("W exact rational compensation derivatives and named [0,b]^2 corner extrema; forward constant sqrt(424)")
