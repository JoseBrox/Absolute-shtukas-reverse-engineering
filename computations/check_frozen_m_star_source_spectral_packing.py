#!/usr/bin/env python3
"""Sharp four-site spectral packing for a local star, retaining exact numeric 207."""
from pathlib import Path
from itertools import product, permutations
import runpy
b=runpy.run_path(Path(__file__).with_name("check_frozen_m_modulated_payload_optimum.py"))
Q,S,I,Add,Sub,Mul,Sc,Sq,Abs,data,mu,zmax,p=[b[k] for k in ("Q","S","I","Add","Sub","Mul","Sc","Sq","Abs","data","mu","zmax","p")]
s=Q(".01885");t=mu-s;z=(Q(".00011241"),Q(".00011246"));m=Q(279,500000);center=Q(1,250);res=Q(1,100000)
assert data(s,I(z[0]))[0][0]>0>data(s,I(z[1]))[0][1]
slope,H,lam,o,k,A,B,q=data(s,z)
assert k[0]>0 and lam[0]>0 and Abs(o)<2*lam[0] and z[1]<zmax[0]
mid=I(sum(z)/2);M=data(s,mid)[1];radius=Q(2,3)*Abs(slope)*(z[1]-z[0])/2
H=Add(M,I(-radius,radius))
rich=Sc(Q(1,3),Add(Sub(B,Sc(2,p)),Sc(8,q)))
cost=Sc(Q(9,4)*(m+m*m/center),Sq(rich))
assert m*(2*rich[0])+center*(-2*rich[0]*m/center)==0
assert 0<cost[1]<H[0] and m<t/3
assert B[0]>2*p[1] and B[1]<6*p[0]
ordinary=Sc(Q(1,3),Add(Sub(A,Sc(2,p)),Sc(8,q)))
d=b["Sqrt"](b["Div"](Sc(Q(3,8)/s,z),Sq(p)))
mod=Sc(2,Mul(p,d))
assert d[1]<1 and Sub(A,mod)[0]>2*p[1] and Add(A,mod)[1]<6*p[0]
assert ordinary[0]>Q(1,10) and rich[0]>Q(1,10)
assert Sub(Add(Sc(2,p),Sc(8,q)),Sc(Q(3,2),rich))[0]>0
assert Sub(Sub(Sc(2,p),Sc(4,Sq(p))),Sc(2,Add(b["G0"],Sc(Q(1,2),z))))[0]>0
print("exact payload cost and allowed square amplitude",tuple(map(float,cost)),tuple(map(float,H)))
N=12000000
arcs=((7,15),(9,13),(4,6),(10,11)); J=list(permutations(range(4),2)); ix={g:j for j,g in enumerate(J)}
assert len(set(sum((list(g) for g in arcs),[])))==8
r0=Q(1,4)-Q(32,3)*mu
K=S.Symbol("d");rank=[0]*16;cond=S.zeros(16,12);D=S.zeros(12)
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
    for minority in nbs:
        maj=[j for j in nbs if j!=minority]
        phase={minority:0,maj[0]:1,maj[1]:-1}
        for selectors in product((-1,1),repeat=3):
            v0,v1,v2=([0]*12 for _ in range(3))
            for j,r in zip(nbs,selectors):
                v0[ix[j,i]]=Q(2,3)*K*r*phase[j]
                v1[ix[j,i]]=v2[ix[j,i]]=-Q(1,3)*K*r*phase[j]
                v1[ix[i,j]]=2*(1-2*(j==minority));v2[ix[i,j]]=-v1[ix[i,j]]
            for slot,v in ((src,v0),(targ,v1),(targ,v2)):place(slot,v,N*s/24)
        v1,v2=([0]*12 for _ in range(2))
        for j in nbs:
            v1[ix[i,j]]=2*(1-2*(j==minority));v2[ix[i,j]]=-v1[ix[i,j]]
        for slot,v in ((src,[0]*12),(targ,v1),(targ,v2)):place(slot,v,N*t/3)
words=[7^(1<<3)^(1<<(3-j)) for j in (1,2,3)]
assert words==[11,13,14]
for slot in words:place(slot,[0]*12,N*(m+center))
for slot in [0,2,3,5]:place(slot,[0]*12,N*2*res)
def vacant(n):
    n=integ(n);assert n%2==0
    rem=n//2
    for slot in range(16):
        use=min(rem,(N//16-rank[slot])//2);assert use>=0
        yield slot,use
        rem-=use
    assert not rem
for i in range(4):
    v=[int(j==i) for j,k in J]
    for slot,n in vacant(N*Q(8,3)*mu):place(slot,v,n);place(slot,[-x for x in v],n)
for i in range(12):
    for slot,n in vacant(N*r0):
        rank[slot]+=2*n
        D[i,i]+=2*n*(1-S.Rational(Q(4,9)*s/r0)*K**2)
assert max(rank)<=N//16
assert all(S.expand(a)==0 for a in cond)
assert all(S.expand(D[i,j])==S.Rational(N,4)*(i==j) for i,j in product(range(12),repeat=2))
assert 3*(m+center)+8*res<Q(1,64)
print("zero-incidence reserves for three mixed counterparts, all centering and I12/4 checked")
# Four local slots x,y1,y2,y3; the other two y's are pure ++ for a
# chosen parity. Direct summing both actual packet targets will preserve
# it since they too are pure ++ for all three parities.
V=S.eye(4); x=V[:,0]; Y=[V[:,j] for j in range(1,4)]
A4=S.Matrix.hstack(x+sum(Y,S.zeros(4,1)),*Y)
assert abs(A4.det())==1
for j,y in enumerate(Y):
    F=S.Matrix.hstack(x+y,*[tt for i,tt in enumerate(Y) if i!=j])
    Fnew=S.Matrix.hstack(*[A4[:,i] for i in range(4) if i!=j+1])
    assert F.rank()==Fnew.rank()==S.Matrix.hstack(F,Fnew).rank()==3
    assert S.Matrix.hstack(F,y).det() in (-1,1)
    true_src=7; false_src=words[j]
    pair=[(i>>3&1,i>>(2-j)&1) for i in [true_src,false_src]+[v for v in words if v!=false_src]+[15]]
    assert pair==[(0,1),(1,0),(1,1),(1,1),(1,1)]
print("unimodular simultaneous splitting of all three local Walsh graph flags")

Id=S.eye(4);U=S.Matrix.hstack(*[Id[:,0]+Id[:,j] for j in (1,2,3)])
J=S.ones(3); One=S.eye(3); P=One-J/6; W=One+J/3
F=U*P
assert U.T*U==One+J and W*W==U.T*U and F.T*F==One and F*W==U and S.trace(W)==4
bb=S.Symbol("b", real=True);V0=3*bb*F/2
assert V0.T*V0==9*bb*bb*One/4
assert all((U.T*V0)[j,j]==2*bb for j in range(3))
assert all((U.T*V0)[i,j]==bb/2 for i,j in product(range(3),repeat=2) if i!=j)
K=S.Matrix([1,-1,-1,-1])/2
assert K.T*K==S.eye(1) and U.T*K==S.zeros(3,1)
assert F*F.T+K*K.T==Id
h,kappa=S.symbols("h kappa")
assert S.expand(Id*h-kappa*V0*V0.T-(h-kappa*9*bb**2/4)*F*F.T-h*K*K.T)==S.zeros(4)
print("polar decomposition, sharp 6b/4 spectral bound, and exact PSD residual factorization")
