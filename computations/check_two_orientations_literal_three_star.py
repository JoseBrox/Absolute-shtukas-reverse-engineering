#!/usr/bin/env python3
"""Literal three-edge, two-orientation rank atlas: exact root, ledgers and tables."""
from fractions import Fraction as Q
from itertools import product, combinations, combinations_with_replacement, permutations
from functools import cache
import sympy as S

s,t,v=Q(48,10000),Q(186,10000),Q(304,10000)
n=40000
def q(x): return S.Rational(x.numerator,x.denominator) if isinstance(x,Q) else S.sympify(x)
s0,t0,v0=map(q,(s,t,v))
p,a,b,c,K,M=S.symbols("p a b c K M")
d=p*(5*p-2)
q0=s0*a+t0*b
L=3-8*v0
W=6*(s0*a*a+t0*b*b+v0*c*c)-16*q0*q0-16*(v0*c)**2
G=6*(s0*a*a+t0*b*b)-16*q0*q0
A=2*p+3*a-8*q0; B=2*p+3*b-8*q0; C=2*p+L*c
P=(2*s0*A*A+t0*B*B)/3; X=t0*B*B; Y=v0*C*C
F=[S.expand(z) for z in (X-2*d-2*W, Y-2*d-2*W, P-d-G)]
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
z0=tuple(map(Q,(".11967442",".24339374",".13150497")))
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


# Exact covariance identities modulo only the three calibration equations.
rawadj=6*p*p-2*p+2*W
rawopp=2*p-4*p*p
assert S.expand(rawadj-X-rawopp+F[0])==0
assert S.expand(rawadj-Y-rawopp+F[1])==0
assert S.expand(p*p+G-P-rawopp+F[2])==0
assert S.expand(4*p*p+W+(2*p-4*p*p-W)-2*p)==0
print("exact symbolic covariance reductions certified")

# Rank 40,000 row reserve: x triples follow the three cyclic minority choices,
# smoothing selectors are independent across all three edges.
atoms=list(product((1,-1),repeat=4))
E=[(0,1),(0,2),(0,3)]
rank={row:0 for row in atoms}; Dsum={row:[0]*6 for row in atoms}
Dmom=[[0]*6 for _ in range(6)]
def put(row,vec,count):
    assert count>=0 and count==int(count)
    rank[row]+=count
    for i in range(6):
        Dsum[row][i]+=count*vec[i]
        for j in range(6):Dmom[i][j]+=count*vec[i]*vec[j]
pppp=(1,1,1,1); mppp=(-1,1,1,1); pmmm=(1,-1,-1,-1); mmmm=(-1,-1,-1,-1)
for m in range(3):
    V0=tuple(2*(-1 if i==m else 1) if i<3 else 0 for i in range(6))
    put(pppp,V0,s*n/3+t*n/3);put(pppp,tuple(-j for j in V0),s*n/3+t*n/3)
    put(mppp,(0,)*6,s*n/3+t*n/3)
assert s*n%3==0 and t*n%24==0
for i,target,src in ((0,(1,1,-1,-1),pmmm),(1,(1,-1,1,-1),pmmm),(2,(-1,-1,-1,1),mmmm)):
    V0=tuple(2*int(j==3+i) for j in range(6))
    put(target,V0,v*n);put(target,tuple(-j for j in V0),v*n);put(src,(0,)*6,v*n)
def allocate(ds,nr):
    assert nr%2==0
    rem=nr//2
    for row in atoms:
        use=min(rem,(n//16-rank[row])//2)
        assert use>=0
        put(row,ds,use);put(row,tuple(-d for d in ds),use)
        rem-=use
    assert not rem
allocate((1,1,1,0,0,0),8*(s+t)*n/3)
for j in range(6):
    use=(Q(1,4)-(Q(32,3)*(s+t) if j<3 else 8*v))*n
    allocate(tuple(int(i==j) for i in range(6)),use)
for row in atoms:
    assert rank[row]<=n//16
    put(row,(0,)*6,n//16-rank[row])
assert all(r0==n//16 for r0 in rank.values())
assert all(not any(x) for x in Dsum.values())
assert all(Dmom[i][j]==(n//4)*int(i==j) for i,j in product(range(6),repeat=2))
print("row ledger, six independent split axes and exact pair-sign proportions certified at rank",n)
# Each mark (edge,sigma,tau) has orientation as shown. Two labels lose only
# if their orientations agree and their shear statuses differ.
labels=list(product(range(3),(-1,1),(-1,1)))
Csets=list(range(3))
Tsets=list(product(range(3),product((-1,1),repeat=3)))
def defect(kind,item,U,V):
    i,si,ti=U;j,sj,tj=V
    if kind=="shared":
        m=item
        return int(si*(-1 if i==m else 1)==sj*(-1 if j==m else 1) and (i==m)!=(j==m))
    m,r=item
    return int(si*(-1 if i==m else 1)==sj*(-1 if j==m else 1) and (ti==r[i])!=(tj==r[j]))
for U,V in product(labels,repeat=2):
    i,si,ti=U;j,sj,tj=V
    ds=sum(defect("shared",m,U,V) for m in Csets)*Q(1,3)
    dt=sum(defect("smooth",w,U,V) for w in Tsets)*Q(1,24)
    if i==j:
        assert ds==0 and dt==int(si==sj and ti!=tj)
    elif si==sj:
        assert ds==0 and dt==Q(1,6)
    else:
        assert ds==Q(2,3) and dt==Q(1,3)
print("all 144 shared and smoothing shear-frequency pairs certified")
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
    positive,_=basis(orient,1,1); minus,_=basis(orient,1,-1)
    bits=(I3[0],I3[1],I3[2])
    assert dims(raw,bits)[2][2]==dims(good,bits)[2][2]==dims(positive,bits)[2][2]==1
    assert dims(minus,bits)[2][2]==2
    assert pairs(positive,raw)!=pairs(good,raw)
print("all 16 rank-three relative permutations are primitive; both nonzero-grade failure signs checked")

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
for edges,expected in (([(0,1),(0,2),(0,3)],229),):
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
