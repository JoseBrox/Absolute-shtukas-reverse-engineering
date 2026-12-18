#!/usr/bin/env python3
"""Literal all-six-edge, two-orientation rank atlas: exact root, ledgers and tables."""
from fractions import Fraction as Q
from itertools import product, combinations, combinations_with_replacement, permutations
from functools import cache
import sympy as S

s,t=Q(192,10000),Q(42,10000)
n=20000
def q(x): return S.Rational(x.numerator,x.denominator) if isinstance(x,Q) else S.sympify(x)
s0,t0=map(q,(s,t))
p,a,b,K,M=S.symbols("p a b K M")
d=p*(5*p-2)
q0=s0*a+t0*b
G=6*(s0*a*a+t0*b*b)-16*q0*q0
W=2*G
A=2*p+3*a-8*q0; B=2*p+3*b-8*q0
P=(s0*A*A+2*t0*B*B)/3; X=s0*A*A+t0*B*B
F=[S.expand(z) for z in (s0*A*A-d-5*G, t0*B*B-d+G)]
V=(a,b); H=S.Matrix(F).jacobian(V)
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
z0=tuple(map(Q,(".11070236",".22344843")))
r=Q(1,10**6)
box={p:(pL,pH),**{g:(z-r,z+r) for g,z in zip(V,z0)}}
thin={p:(pL,pH),**{g:I(z) for g,z in zip(V,z0)}}
D=H.subs({p:q(p0),**{g:q(z) for g,z in zip(V,z0)}}).inv()
DH=S.eye(2)-D*H
DF=D*S.Matrix(F)
con=max(sum(norm(evali(DH[i,j],box)) for j in range(2)) for i in range(2))
step=max(norm(evali(t,thin)) for t in DF)
assert con<Q(1,100) and step<r/10 and con*r+step<r
assert all(evali(g,box)[0]>1 and evali(8*p-g,box)[0]>0 for g in (A,B))
assert evali(2*p-4*p*p-W,box)[0]>0
assert all(min(z)>0 for z in box.values())
print("constant proof: contraction < 1/100, image step < 10^-7; no floating-point root accepted")



rawadj=6*p*p-2*p+2*W; K0=2*p-4*p*p
assert S.expand(rawadj-X-K0+sum(F))==0
assert S.expand(p*p+G-P-K0+(F[0]+2*F[1])/3)==0
assert S.expand(4*p*p+W+(2*p-4*p*p-W)-2*p)==0
print("exact full-six covariance reductions certified")
# Twelve incidence axes indexed by (moving vertex, neighbor), exact ledger.
atoms=list(product((1,-1),repeat=4))
I=tuple((i,j) for i in range(4) for j in range(4) if j!=i)
def word(t0):return tuple(1 if j=="1" else -1 for j in t0)
arcs=list(map(lambda z:tuple(map(word,z)),[("0000","1000"),("1001","1101"),("0100","0110"),("1010","1011")]))
assert len(set(sum((list(x) for x in arcs),[])))==8
rank=dict.fromkeys(atoms,0); mean={z:[0]*12 for z in atoms};mom=[[0]*12 for _ in range(12)]
def put(z,v,k):
    assert int(k)==k and k>=0
    rank[z]+=k
    for i in range(12):
        mean[z][i]+=v[i]*k
        for j in range(12):mom[i][j]+=v[i]*v[j]*k
for i,(src,targ) in enumerate(arcs):
    assert src[i]==-1 and targ[i]==1 and all(src[j]==targ[j] for j in range(4) if j!=i)
    for m in range(4):
        if m==i:continue
        D0=tuple((2 if k!=m else -2) if h==i else 0 for h,k in I)
        put(src,(0,)*12,(s+t)*n/3)
        put(targ,D0,(s+t)*n/3);put(targ,tuple(-w for w in D0),(s+t)*n/3)
assert s*n%24==0 and t*n%3==0
def allocate(ds,nr):
    assert nr%2==0
    rem=nr//2
    for row in atoms:
        use=min(rem,(n//16-rank[row])//2)
        assert use>=0
        put(row,ds,use);put(row,tuple(-d0 for d0 in ds),use)
        rem-=use
    assert not rem
for i in range(4):
    allocate(tuple(int(i==h) for h,k in I),8*(s+t)*n/3)
for i in range(12):
    allocate(tuple(int(i==j) for j in range(12)),n*(Q(1,4)-Q(32,3)*(s+t)))
for z in atoms:
    assert rank[z]<=n//16
    put(z,(0,)*12,n//16-rank[z])
assert all(v0==n//16 for v0 in rank.values())
assert all(not any(v0) for v0 in mean.values())
assert all(mom[i][j]==(n//4)*int(i==j) for i,j in product(range(12),repeat=2))
print("literal all-six word ledger and I_12/4 residual covariance at base rank",n)

# Ring basis, all pairwise difference units, and actual source/target pivots.
x=S.Symbol("x")
phi=S.Poly(S.cyclotomic_poly(30,x),x)
assert phi.degree()==8 and phi.LC()==1
palette=(0,1,x,x**2,x**3,x**4)
def mul(poly):
    return S.Matrix(8,8,lambda i,j:S.rem(S.Poly(poly*x**j,x),phi).nth(i))
assert all(abs(int(mul(v0-u0).det()))==1 for v0,u0 in combinations(palette,2))
O=S.zeros(8); J=S.eye(8)
def det3(a0,b0,c0):
    M0=S.BlockMatrix((a0,b0,c0)).as_explicit()
    assert M0.rows==M0.cols==24
    return int(M0.det())
high=(O,J,O); low=(J,O,O)
def bund(T,o):
    U=mul(T)
    return (U,O,J) if o==1 else (O,U,J)
def sm(*blocks):
    return tuple(tuple(r[j] for r in blocks) for j in range(3))
for a0,b0 in product(palette,repeat=2):
    P0=bund(a0,1);P1=bund(b0,1)
    W0=bund(b0,-1)
    assert det3(*sm(high,P0,P1)) in (-1,1) if a0!=b0 else det3(*sm(high,P0,P1))==0
    # The displayed opposite product has the independent high/low targets
    # and common source adjusted by both optional integer unit maps.
    V0=tuple(P0[i]+W0[i] if i<2 else J for i in range(3))
    assert abs(det3(*sm(high,V0,low)))==1
print("Z[zeta_30], six-status all-prime unit differences and block pair pivots verified")

# Frequencies per actual incident edge chart, labels (edge,sigma,tau).
labels=list(product(range(3),(-1,1),(-1,1)))
ordset=list(product(range(3),product((-1,1),repeat=3)))
richset=range(3)
for U,V0 in product(labels,repeat=2):
    i,si,ti=U;j,sj,tj=V0
    def same(m):return si*(-1 if i==m else 1)==sj*(-1 if j==m else 1)
    T0=sum(same(m) and ((ti==r[i])!=(tj==r[j])) for m,r in ordset)*Q(1,24)
    T1=sum(same(m) and (2*i+int(ti==1)!=2*j+int(tj==1)) for m in richset)*Q(1,3)
    if i==j:
        assert T0==T1==int(si==sj and ti!=tj)
    elif si==sj:
        assert (T0,T1)==(Q(1,6),Q(1,3))
    else:
        assert (T0,T1)==(Q(1,3),Q(2,3))
print("all 144 ordinary and rich within-vertex shear-frequency pairs verified")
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
        elif set(a[1:3])&set(b[1:3]):
            ij=set(a[1:3]).intersection(b[1:3]).pop();base=M if a[3+a[1:3].index(ij)]==b[3+b[1:3].index(ij)] else K
        else:base=0
        val+=base-p*p*len(set(a[1:3])&set(b[1:3]))
    return S.expand(val)
for edges,expected in ((list(combinations(range(4),2)),257),):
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
