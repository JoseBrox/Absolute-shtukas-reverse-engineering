#!/usr/bin/env python3
"""Literal two-edge, two-orientation rank atlas: exact root, ledgers and tables."""
from fractions import Fraction as Q
from itertools import product, combinations, combinations_with_replacement, permutations
from functools import cache
import sympy as S

s,u,v=Q(132,10000),Q(47,10000),Q(312,10000)
n=20000
def q(x): return S.Rational(x.numerator,x.denominator) if isinstance(x,Q) else S.sympify(x)
s0,u0,v0=map(q,(s,u,v))
p,a,b,c,K,M=S.symbols("p a b c K M")
d=p*(5*p-2)
q0=s0*a+u0*b
L=3-8*v0
W=6*(s0*a*a+u0*b*b+v0*c*c)-16*q0*q0-16*(v0*c)**2
G=6*s0*a*a-16*q0*q0
A=2*p+3*a-8*q0; B=2*p+3*b-8*q0; C=2*p+L*c
P=s0*A*A; X=P+u0*B*B; Y=v0*C*C
F=[S.expand(z) for z in (X-2*d-2*W, Y-2*d-2*W, P/2-d-G)]
V=(a,b,c); H=S.Matrix(F).jacobian(V)
def logbox(k,N=36):
    x=Q(k-1,k+1)
    l=2*sum(x**(2*j+1)/Q(2*j+1) for j in range(N))
    return l,l+2*x**(2*N+1)/((2*N+1)*(1-x*x))
l2,h2=logbox(2);l3,h3=logbox(3)
pL,pH=1-Q(3,8)*h3/l2,1-Q(3,8)*l3/h2
p0=(pL+pH)/2
I=lambda x:(Q(x),Q(x))
def plus(U,V): return U[0]+V[0],U[1]+V[1]
def mult(U,V):
    l=[x*y for x,y in product(U,V)]
    return min(l),max(l)
def norm(U): return max(map(abs,U))
def evali(f,Y):
    z=I(0)
    for deg,co in S.Poly(f,p,*V).terms():
        w=I(co)
        for g,j in zip((p,*V),deg):
            for _ in range(j): w=mult(w,Y[g])
        z=plus(z,w)
    return z
z0=tuple(map(Q,(".28483553",".10572591",".12067819")))
r=Q(1,10**6)
box={p:(pL,pH),**{g:(z-r,z+r) for g,z in zip(V,z0)}}
thin={p:(pL,pH),**{g:I(z) for g,z in zip(V,z0)}}
D=H.subs({p:q(p0),**{g:q(z) for g,z in zip(V,z0)}}).inv()
DH=S.eye(3)-D*H
DF=D*S.Matrix(F)
con=max(sum(norm(evali(DH[i,j],box)) for j in range(3)) for i in range(3))
step=max(norm(evali(t,thin)) for t in DF)
assert con<Q(1,100) and step<r/10 and con*r+step<r
assert all(evali(g,box)[0]>1 and evali(8*p-g,box)[0]>0 for g in (A,B,C))
assert evali(2*p-4*p*p-W,box)[0]>0
assert all(min(z)>0 for z in box.values())
print("constant proof: contraction < 1/100, image step < 10^-7; no floating-point root accepted")

# Exact elementary local specialization for the disjoint tensor check.
t=Q(1,40); l=3-8*t
def f1(h):
    return evali(q(t)*(2*p+q(l*h))**2-q(8*t*l*h*h)-2*d,{p:(pL,pH)})
assert f1(Q(6,100))[1]<0<f1(Q(8,100))[0]
assert 2*pH+l*Q(8,100)<8*pL
assert 2*pL-4*pH*pH>4*t*l*Q(8,100)**2
assert 80*t==2 and 4*80*t<=80//4
assert 80*(Q(1,4)-8*t)==4
# Exact covariance identities modulo only the three displayed calibration equations.
rawadj=6*p*p-2*p+2*W
rawopp=2*p-4*p*p
assert S.expand(rawadj-X-rawopp+F[0])==0
assert S.expand(rawadj-Y-rawopp+F[1])==0
assert S.expand(p*p+G-P/2-rawopp+F[2])==0
assert S.expand(2*p*p+2*p*p+W+(2*p-4*p*p-W)-2*p)==0
print("single-edge IVT, filling and exact covariance reductions certified")

# The literal physical ledger: (x,y,z,w) and four diagonal scores
# in the order D_fx,D_fy,D_gx,D_gz.
atoms=list(product((1,-1),repeat=4))
E=[(0,1),(0,2)]
rank={row:0 for row in atoms}
Dmom=[[0]*4 for _ in range(4)]
Dsum={row:[0]*4 for row in atoms}
def put(row,ds,m):
    assert m>=0 and m==int(m)
    rank[row]+=m
    for i in range(4):
        Dsum[row][i]+=m*ds[i]
        for j in range(4): Dmom[i][j]+=m*ds[i]*ds[j]
pppp=(1,1,1,1); mppp=(-1,1,1,1); pmp=(1,-1,1,1); ppm=(1,1,-1,1); pmm=(1,-1,-1,1)
reserve=[
    (s,pppp,mppp,(2,0,-2,0)),
    (u,pppp,mppp,(2,0,0,0)),
    (u,pppp,mppp,(0,0,2,0)),
    (v,ppm,pmm,(0,2,0,0)),
    (v,pmp,pmm,(0,0,0,2)),
]
for r0,target,source,ds in reserve:
    put(target,ds,n*r0);put(target,tuple(-j for j in ds),n*r0)
    put(source,(0,)*4,n*r0)
assert (n*s)%2==0
def allocate(ds,nr):
    assert nr%2==0
    rem=nr//2
    for row in atoms:
        use=min(rem,(n//16-rank[row])//2)
        assert use>=0
        put(row,ds,use);put(row,tuple(-d for d in ds),use)
        rem-=use
    assert not rem
allocate((1,0,1,0),8*s*n)
for j in range(4):
    use=(Q(1,4)-(8*(2*s+u) if j in (0,2) else 8*v))*n
    allocate(tuple(int(i==j) for i in range(4)),use)
for row in atoms:
    assert rank[row]<=n//16
    put(row,(0,)*4,n//16-rank[row])
assert all(r0==n//16 for r0 in rank.values())
assert all(not any(x) for x in Dsum.values())
assert all(Dmom[i][j]==(n//4)*int(i==j) for i,j in product(range(4),repeat=2))
print("literal common physical slots and all split residual moments certified at rank",n)

# Rank controls: two-step source graph, either shear, reversed orientation,
# and its two pure-coordinate reductions after nonzero relative root grade.
I3=((1,0,0),(0,1,0),(0,0,1))
def minors(A,k):
    return tuple(int(S.det(S.Matrix([[A[j][i] for j in C0] for i in R0])))
                 for R0 in combinations(range(3),k) for C0 in combinations(range(len(A)),k))
@cache
def rk(A):
    return next((k for k in (3,2,1) if any(minors(A,k))),0)
def dims(A,B):
    return tuple(tuple(i+j-rk(A[:i]+B[:j]) for j in range(4)) for i in range(4))
def pairs(A,B):
    r=dims(A,B)
    out=tuple((i,j) for i,j in product(range(3),repeat=2)
        if r[i+1][j+1]+r[i][j]-r[i+1][j]-r[i][j+1])
    assert len(out)==3
    return out
def basis(orient,shear,rel=0):
    order=(1,2,0) if orient==1 else (0,2,1)
    W0=list(I3)
    if shear and rel<=0: W0[2]=tuple(int(i==order[2] or (i==2 and rel==0)) for i in range(3))
    if rel<0 and shear: # complete the specialized graph by swapping source and low target
        W0[order[2]]=I3[2]
    return tuple(W0[i] for i in order),order
for o1,o2,z1,z2 in product((1,-1),(1,-1),(0,1),(0,1)):
    A0,i1=basis(o1,z1); B0,i2=basis(o2,z2)
    assert all(abs(x)<=1 for k in (1,2,3) for x in minors(A0+B0,k))
    perm=tuple((i1[i],i2[j]) for i,j in pairs(A0,B0))
    expected={(i,i) for i in range(3)}
    if o1==o2 and z1!=z2:
        low=i1[2]; expected={(a0,b0) for a0,b0 in expected if a0 not in (2,low)}|{(2,low),(low,2)}
    assert set(perm)==expected
for orient in (-1,1):
    raw,_=basis(orient,0); good,_=basis(orient,1)
    plus,_=basis(orient,1,1); minus,_=basis(orient,1,-1)
    bits=(I3[0],I3[1],I3[2])
    assert dims(raw,bits)[2][2]==dims(good,bits)[2][2]==dims(plus,bits)[2][2]==1
    assert dims(minus,bits)[2][2]==2
    assert pairs(plus,raw)!=pairs(good,raw)
print("all 16 rank-three relative permutations are primitive; both nonzero-grade failure signs checked")

# Expanded integer Smith checks of the actual sign-sensitive cut-sums.
from sympy.matrices.normalforms import smith_normal_form
from sympy.matrices.normalforms import ZZ
def shift(ell,N,j):
    if j is None: return S.zeros(N)
    return S.Matrix([[ell**((k+j)//N) if i==(k+j)%N else 0 for k in range(N)] for i in range(N)])
for ell,N in product((2,3,5),range(2,8)):
    for m in range(1-N,N):
        # Rows: high target, source, low target. Four columns in each sum.
        graph=(None,max(0,-m),max(0,m))
        hi=(0,None,None);src=(None,0,None);low=(None,None,0)
        for col in (low,src):
            cs=(hi,graph,hi,col)
            A0=S.BlockMatrix([[shift(ell,N,v[i]) for v in cs] for i in range(3)]).as_explicit()
            diag=smith_normal_form(A0,domain=ZZ).diagonal()
            v0=max(0,-m) if col==low else max(0,m)
            assert sorted(map(abs,diag))==[1]*(3*N-v0)+[ell]*v0
print("expanded prime-depth Smith gates checked at primes 2,3,5 and root lengths 2..7")

@cache
def canon(Table):
    def comps(T):
        unseen=set(range(len(T)));out=[]
        while unseen:
            rr={min(unseen)};cc=set()
            while True:
                nc={j for i in rr for j,a0 in enumerate(T[i]) if a0}
                nr={i for i,row in enumerate(T) if any(row[j] for j in nc)}
                if (nr,nc)==(rr,cc): break
                rr,cc=nr,nc
            unseen-=rr;out.append(tuple(tuple(T[i][j] for j in sorted(cc)) for i in sorted(rr)))
        return out
    def one(T):
        m,l=len(T),len(T[0]);A0=T if l<=m else tuple(zip(*T))
        return m,l,min(tuple(sorted(tuple(row[j] for j in ps) for row in A0)) for ps in permutations(range(len(A0[0]))))
    def whole(T):return len(T),len(T[0]),tuple(sorted(one(C0) for C0 in comps(T)))
    return min(whole(Table),whole(tuple(zip(*Table))))
def tab(A,B):
    return tuple(tuple(sum(x==a0 and y==b0 for x,y in zip(A,B)) for b0 in sorted(set(B))) for a0 in sorted(set(A)))
def all_marks(edges):
    labels={}
    for n0 in range(1,5):
        for J in combinations(range(4),n0):labels[('B',J)]=([tuple(t[j] for j in J) for t in atoms],[int(j in J) for j in range(4)],len(J))
    for i,e in enumerate(edges):
        K0=sorted(set(range(4))-set(e))
        for j in range(2):
            x,y=e[j],e[1-j]
            for sg in (-1,1):
                for m in range(3):
                    for J in combinations(K0,m):
                        labels['C',x,y,sg,J]=([(t[x],t[y] if t[x]==sg else 0,tuple(t[z] for z in J)) for t in atoms],
                          [1 if z==x or z in J else S.Rational(1,2) if z==y else 0 for z in range(4)],S.Rational(3,2)+len(J))
        x,y=e
        for sx,sy in product((-1,1),repeat=2):
            for m in range(3):
                for J in combinations(K0,m):
                    labels['U',x,y,sx,sy,J]=([(int(t[x]==sx and t[y]==sy),tuple(t[z] for z in J)) for t in atoms],
                       [p if z in e else 1 if z in J else 0 for z in range(4)],2*p+len(J))
    return labels
def cov(a,b,x,y):
    if a[0]=='U' and b[0]=='C':a,b=b,a
    val=sum(d*e for d,e in zip(x,y))
    if a[0]==b[0]=='C' and a[1:3]==b[1:3]: val+=S.Rational(a[3]*b[3],4)
    if a[0]=='C' and b[0]=='U' and set(a[1:3])==set(b[1:3]): val+=p*S.Rational(a[3]*b[3+int(a[1]==b[2])],2)
    if a[0]==b[0]=='U':
        if a[1:3]==b[1:3]:base=2*p if a[3:5]==b[3:5] else K
        elif a[1]==b[1]:base=M if a[3]==b[3] else K
        else:base=0
        val+=base-p*p*len(set(a[1:3])&set(b[1:3]))
    return S.expand(val)
for edges,expected in (([(0,1),(0,2)],229), ([(0,1),(2,3)],164), ([(0,1)],136)):
    marks=all_marks(edges)
    seen={};comp=ind=0
    for a0,b0 in combinations_with_replacement(marks,2):
        A0,d0,Na=marks[a0];B0,e0,Nb=marks[b0]
        T=tab(A0,B0); k=canon(T); V0=cov(a0,b0,d0,e0)
        val,A1,B1=seen.setdefault(k,(V0,a0,b0))
        assert val==V0,(a0,b0,A1,B1,T,V0,val)
        if all(sum(j!=0 for j in col)==1 for col in zip(*T)):
            assert V0==Na;comp+=1
        if a0!=b0 and all(sum(j!=0 for j in row)==1 for row in T):
            assert V0==Nb;comp+=1
        if all(T[i][j]*16==sum(T[i])*sum(row[j] for row in T) for i,j in product(range(len(T)),range(len(T[0])))):
            assert V0==0;ind+=1
    assert len(seen)==expected
    print(len(marks),"marks",len(marks)*(len(marks)+1)//2,"pairs",len(seen),"table classes;",comp,ind,"comparable/independent")
