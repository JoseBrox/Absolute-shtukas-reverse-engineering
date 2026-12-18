#!/usr/bin/env python3
"""Exact frozen-numeric 207 payload optimum with varying shear gaps."""
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from pathlib import Path
import runpy
import sympy as S
b=runpy.run_path(Path(__file__).with_name("check_resonant_frozen_m_retiming.py"))
I,Add,Sub,Mul,Sc,Sq,Sqrt=[b[k] for k in ("I","Add","Sub","Mul","Sc","Sq","Sqrt")]
p,q0,G0,mu=[b[k] for k in ("P","qO","GO","mu")]
def Rec(a):
    assert a[0]>0
    return I(1/a[1],1/a[0])
def Div(a,b):return Mul(a,Rec(b))
def Abs(a):return max(map(abs,a))
def show(a):return tuple(float(v) for v in a)
def inb(x,lo,hi):assert Q(lo)<x[0]<=x[1]<Q(hi),(x,lo,hi)
kap=3-8*mu; aC=24-64*mu
delta=Mul(p,Sub(Sc(5,p),I(2)))
U0=Add(delta,Sc(5,G0));V0=Sub(delta,G0)
R=Q(1,2)-Q(64,3)*mu;zmax=Sc(3*R,Sq(p))
def Cdiff(q):
    return Mul(Sub(q,q0),Sub(Sc(12-32*mu,p),Sc(aC,Add(q,q0))))
def Cprime_over_kap(q):return Sc(1/kap,Sub(Sc(12-32*mu,p),Sc(2*aC,q)))
def data(s,z):
    t=mu-s
    U=Add(U0,Sc(Q(9,2),z));V=Sub(V0,Sc(Q(3,2),z))
    A=Sqrt(Sc(1/s,U));B=Sqrt(Sc(1/t,V))
    q=Sc(1/kap,Sub(Add(Sc(s,A),Sc(t,B)),Sc(2*mu,p)))
    k=Cprime_over_kap(q)
    al=Sub(Rec(A),Sc(Q(1,2),Rec(B)))
    be=Sc(Q(3,2),Sub(Rec(B),Rec(A)))
    a0=Sub(Mul(k,al),I(1))
    b0=Sub(Sc(4,Mul(k,al)),I(Q(5,2)));d0=Mul(k,be)
    lam=Add(b0,d0);o=Add(b0,Sc(2,d0))
    slope=Add(a0,Sc(Q(1,2),lam))
    H=Sc(Q(2,3),Sub(Cdiff(q),Sc(Q(9,4),z)))
    return (slope,H,lam,o,k,A,B,q)
for ss,zl,zh,hl,hh in [
    (".0192",".00028400",".00028405",".00000971",".00000989"),
    (".0191",".00023415",".00023420",".00002382",".00002400"),
    (".0190",".00018497",".00018503",".00003748",".00003771"),
]:
    s=Q(ss);theta=(Q(zl),Q(zh))
    assert 0<theta[0]<theta[1]<zmax[0]
    assert data(s,I(theta[0]))[0][0]>0
    assert data(s,I(theta[1]))[0][1]<0
    slope,H,lam,o,k,A,B,q=data(s,theta)
    assert k[0]>0 and lam[0]>0 and Abs(o)<2*lam[0]
    mid=(theta[0]+theta[1])/2
    Hmid=data(s,I(mid))[1]
    rad=Q(2,3)*Abs(slope)*(theta[1]-theta[0])/2
    H=Add(Hmid,I(-rad,rad))
    inb(H,hl,hh)
    d=Sqrt(Div(Sc(Q(3,8)/s,theta),Sq(p)))
    assert d[1]<1
    amp=[Sc(Q(1,3),Add(Sub(g,Sc(2,p)),Sc(8,q))) for g in (A,B)]
    assert all(v[0]>Q(1,10) for v in amp)
    assert Sub(A,Sc(2,Mul(p,d)))[0]>2*p[1]
    assert Add(A,Sc(2,Mul(p,d)))[1]<6*p[0]
    assert B[0]>2*p[1] and B[1]<6*p[0]
    G=Add(G0,Sc(Q(1,2),theta))
    assert Sub(Sub(Sc(2,p),Sc(4,Sq(p))),Sc(2,G))[0]>0
    print(s,"optimal modulation interval",show(theta),"optimal ordinary variance",show(H),"dual slopes",show(lam),show(o))
# Unique scalar optimizer whenever certified: q''<0 because U,V are
# positive affine with nonzero slopes and the square root is strictly concave.
# k>0 is explicitly certified on the bracket.
X0=Add(U0,V0)
qg=Sc(1/kap,Sub(Sqrt(Sc(mu,X0)),Sc(2*mu,p)))
Hg=Sc(Q(2,3),Cdiff(qg))
kg=Cprime_over_kap(qg)
al=Sc(Q(1,2),Sqrt(Div(I(mu),X0)))
aa=Sub(Mul(kg,al),I(1));bb=Sub(Sc(4,Mul(kg,al)),I(Q(5,2)))
assert bb[0]>0 and Add(aa,Sc(Q(1,2),bb))[1]<0
inb(Hg,".00017470",".00017476")
print("global variable-mass optimum",show(Hg),"strict transverse dual",show(Add(aa,Sc(Q(1,2),bb))))
# Exact algebra for all 144 weighted phase choices of the new positive family.
s,t,g,h,w,G,Delta,p0=S.symbols("s t g h w G Delta p")
labs=list(product(range(3),(-1,1),(-1,1)))
z=2*s*w*w/3
for i,si,ti in labs:
    for j,sj,tj in labs:
        ordinary=rich=0
        for m in range(3):
            ki,kj=1-2*(m==i),1-2*(m==j)
            maj=[a for a in range(3) if a!=m]
            v={m:0,maj[0]:w,maj[1]:-w}
            if si*ki!=sj*kj:continue
            if (i,ti)!=(j,tj):rich+=h*h/3
            for r in product((-1,1),repeat=3):
                if ti*r[i]==tj*r[j]:continue
                ordinary+=(g+ti*r[i]*v[i])*(g+tj*r[j]*v[j])/24
        loss=s*ordinary+t*rich
        if i==j:
            want=s*g*g+t*h*h-z if si==sj and ti!=tj else 0
        else:
            P=(s*g*g+2*t*h*h)/3
            want=P/2+z/4 if si==sj else P
        assert S.expand(loss-want)==0, (i,si,ti,j,sj,tj)
print("144 exact minority-zero/majority-opposite loss comparisons")
# Four-site incidence algebra, including every gauge relation used in the dual.
edges=list(combinations(range(4),2)); vv=list(S.symbols("c0:4")); xy=list(S.symbols("f0:6"))
C=S.Matrix(4,4,lambda i,j:vv[i] if i==j else xy[edges.index(tuple(sorted((i,j))))])
B=S.Matrix([[int(j in e) for j in range(4)] for e in edges]); Gram=B*C*B.T
dis=[Gram[e,f] for e,f in combinations(range(6),2) if not set(edges[e])&set(edges[f])]
sol=S.solve(dis,xy[:3],dict=True)
assert len(sol)==1
Cc=C.subs(sol[0]); Gram=B*Cc*B.T
Ls=[sum(Cc[i,j] for j in range(4) if j!=i) for i in range(4)]
assert S.expand(sum(Ls))==0
for ee,e in enumerate(edges):
    i,j=e
    assert S.expand(Cc[i,j]-(Ls[i]+Ls[j])/2)==0
    assert S.expand(Gram[ee,ee]-vv[i]-vv[j]-Ls[i]-Ls[j])==0
    for ff,f in enumerate(edges):
        inter=set(e)&set(f)
        if ff!=ee and inter:
            v=next(iter(inter)); miss=next(iter(set(range(4))-set(e)-set(f)))
            assert S.expand(Gram[ee,ff]-vv[v]+Ls[miss])==0
assert S.expand(sum(Gram[ee,ee] for ee in range(6))-3*sum(vv))==0
print("exact complete-graph incidence and disjoint comparison dual identities")
# Actual row ledger: arbitrary real amplitude k, exactly compensated formal moment.
K=S.Symbol("d")
N=240000;arcs=((0,8),(9,13),(4,6),(10,11)); J=list(permutations(range(4),2)); ix={g:j for j,g in enumerate(J)}
r0=R/2
for s in map(Q,(".0192",".0191",".0190")):
    t=mu-s;rank=[0]*16;cond=S.zeros(16,12);D=S.zeros(12)
    def integ(x):
        assert Q(x).denominator==1
        return int(x)
    def place(z,v,n):
        n=integ(n);rank[z]+=n
        nz=[i for i in range(12) if v[i]]
        for i in nz:
            cond[z,i]+=n*v[i]
            for j in nz:D[i,j]+=n*v[i]*v[j]
    for i,(src,targ) in enumerate(arcs):
        assert src^(1<<(3-i))==targ
        nbs=[j for j in range(4) if j!=i]
        for m in nbs:
            maj=[j for j in nbs if j!=m];phase={m:0,maj[0]:1,maj[1]:-1}
            for selectors in product((-1,1),repeat=3):
                v0,v1,v2=([0]*12 for _ in range(3))
                for j,r in zip(nbs,selectors):
                    v0[ix[j,i]]=Q(2,3)*K*r*phase[j]
                    v1[ix[j,i]]=v2[ix[j,i]]=-Q(1,3)*K*r*phase[j]
                    v1[ix[i,j]]=2*(1-2*(j==m));v2[ix[i,j]]=-v1[ix[i,j]]
                for slot,v in ((src,v0),(targ,v1),(targ,v2)):place(slot,v,N*s/24)
            v1,v2=([0]*12 for _ in range(2))
            for j in nbs:
                v1[ix[i,j]]=2*(1-2*(j==m));v2[ix[i,j]]=-v1[ix[i,j]]
            for slot,v in ((src,[0]*12),(targ,v1),(targ,v2)):place(slot,v,N*t/3)
    def vacant(n):
        n=integ(n);assert n%2==0
        rem=n//2
        for slot in range(16):
            use=min(rem,(N//16-rank[slot])//2);assert use>=0
            yield slot,use
            rem-=use
        assert not rem
    for i in range(4):
        v=[int(j==i) for j,_ in J]
        for slot,n in vacant(N*Q(8,3)*mu):place(slot,v,n);place(slot,[-x for x in v],n)
    for i in range(12):
        for slot,n in vacant(N*r0):
            rank[slot]+=2*n
            D[i,i]+=2*n*(1-S.Rational(Q(4,9)*s/r0)*K**2)
    assert max(rank)<=N//16
    assert all(S.expand(a)==0 for a in cond)
    assert all(S.expand(D[i,j])==S.Rational(N,4)*(i==j) for i,j in product(range(12),repeat=2))
    print("literal row ledger, equal physical slots after zero padding, exact conditional centering and I12/4",s)
