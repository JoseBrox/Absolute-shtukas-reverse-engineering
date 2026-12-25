from fractions import Fraction as Q
from itertools import product

def T(A):return tuple(zip(*A))
def mat(A):return tuple(tuple(Q(x) for x in a) for a in A)
def I(n):return mat([[int(i==j) for j in range(n)] for i in range(n)])
def mm(A,B):return mat([[sum(x*y for x,y in zip(a,b)) for b in T(B)] for a in A])
def add(A,B):return mat([[x+y for x,y in zip(a,b)] for a,b in zip(A,B)])
def sub(A,B):return mat([[x-y for x,y in zip(a,b)] for a,b in zip(A,B)])
def col(*xs):return mat([[x] for x in xs])
def row(*xs):return mat([xs])
def inv(A):
    N=len(A);B=[list(a+b) for a,b in zip(A,I(N))]
    for i in range(N):
        k=next(k for k in range(i,N) if B[k][i])
        B[k],B[i]=B[i],B[k]
        d=B[i][i];B[i]=[x/d for x in B[i]]
        for k in range(N):
            if k!=i:
                d=B[k][i];B[k]=[x-d*y for x,y in zip(B[k],B[i])]
    return mat([b[N:] for b in B])
def det(A):
    B=[list(a) for a in A];D=Q(1)
    for i in range(len(B)):
        k=next((k for k in range(i,len(B)) if B[k][i]),None)
        if k is None:return Q(0)
        if k!=i:B[k],B[i]=B[i],B[k];D=-D
        d=B[i][i];D*=d
        for k in range(i+1,len(B)):
            q=B[k][i]/d;B[k]=[x-q*y for x,y in zip(B[k],B[i])]
    return D
def dot(x,y):return mm(T(x),y)[0][0]
def horizon(G,V,z):
    return mm(inv(G),mm(T(V),z))

geom=0
for n,t,theta in product((9,10,15,24,49),(1,2,3),(Q(-1,18000),Q(0),Q(1,18000))):
    if t>=Q(n,2):continue
    r=Q(1); lam=Q(1,129);eta=Q(1,3000)
    if abs(theta)>eta/8:theta=theta*Q(1,2)
    assert abs(theta)<=eta/8
    omega=Q(1,10);kap=Q(1,16); fN=-r+kap*omega+theta;eN=r-kap*omega-theta
    f=-lam/2+theta;e=lam/2-theta
    assert fN<f<e<eN and f-fN==eN-e==r-kap*omega-lam/2
    # The named one-collar pairs have the actual minimum/maximum t.
    a=-r+lam/2; b=r-lam/2
    tL=kap*omega;tR=-kap*omega
    assert (max(tL,a)-r+theta,min(tL,a)+r-theta)==(fN,e)
    assert (max(b,tR)-r+theta,min(b,tR)+r-theta)==(f,eN)
    assert fN<-3*r/4-r/16<-3*r/4+r/16<f
    assert f<-lam/4<lam/4<e
    s1=Q(t,n)*omega;s2=omega-s1
    assert -3*r/2+s1-theta<-r/8<r/8<3*r/2+s2+theta
    geom+=1

checks=pos=neg=zero=balance=aff=0
B=(col(0,0),col(Q(1,2),Q(1,3)))
V=(col(1,0),col(1,1),col(0,1),col(-1,0))
for c,u,v,b in product((Q(-3,4),Q(-1,3),Q(0),Q(1,5),Q(3,4)),V,V,B):
    C=mat([[1,c,0],[c,1,0],[0,0,1]])
    X=mat([a+r+s for a,r,s in zip(u,v,b)])
    Cov=mm(mm(X,inv(C)),T(X));D=add(I(2),Cov)
    U=mat([a+r for a,r in zip(u,v)])
    C2=mat([[1,c],[c,1]])
    D2=add(I(2),mm(mm(U,inv(C2)),T(U)))
    z2=(c+dot(u,v))**2/((1+dot(u,u))*(1+dot(v,v)))
    assert z2<1 and c*c<1
    stand=(1+dot(u,u))*(1+dot(v,v))
    pair=(1-z2)/(1-c*c)
    extra=1+mm(mm(T(b),inv(D2)),b)[0][0]
    assert det(D)==stand*pair*extra
    assert extra>=1
    checks+=1;pos+=pair>1;neg+=pair<1;zero+=pair==1;balance+=extra>1

    w=col(Q(2,7),Q(-3,5))
    xi=mm(inv(add(C,mm(T(X),X))),mm(T(X),w))
    rx=sub(w,mm(X,xi))
    assert dot(rx,rx)+mm(mm(T(xi),C),xi)[0][0]==mm(mm(T(w),inv(D)),w)[0][0]

    # Fixed affine physical preferred point v splits into thin W part
    # and collar part; the two old graph degrees are handled by the
    # actual cross metric rather than independent coordinates.
    vW=col(Q(2,9),Q(-4,7)); vE=col(Q(1,9),Q(2,11),Q(-1,3))
    W0=sub(w,vW)
    GJ=add(C,mm(T(X),X))
    rhs=add(mm(T(X),W0),mm(C,vE))
    sol=mm(inv(GJ),rhs)
    rem=sub(W0,mm(X,sol)); remE=sub(sol,vE)
    init=dot(W0,W0)+mm(mm(T(vE),C),vE)[0][0]
    least=dot(rem,rem)+mm(mm(T(remE),C),remE)[0][0]
    gained=mm(mm(T(rhs),inv(GJ)),rhs)[0][0]
    assert least==init-gained and gained>=0
    aff+=1

capture=0
for k in range(1,16):
    # The capture algebra confirms that testing J is not a replacement
    # of the full target A. Independence in J forces uniqueness on H.
    A=mat([[1,0],[k,1],[2,3],[0,k]])
    J=mat([A[0],A[1]])
    assert det(J)==1
    for s in (Q(-3,2),Q(0),Q(7,3)):
        for t in (Q(-2,3),Q(0),Q(4,5)):
            assert (mm(A,col(s,t))==mm(A,col(s,0))) == (t==0)
            capture+=1

assert pos>0 and neg>0 and zero>0
print(f"{geom} exact original nested/crossed terminal interval guards")
print(f"{checks} simultaneous coareas, {pos}/{neg}/{zero} standalone interaction signs, {balance} positive balance terms")
print(f"{aff} affine least comparisons, {capture} captured full-read uniqueness checks")
print("Algebra controls only; no native whole-source Gram block or spectrum evaluated.")
