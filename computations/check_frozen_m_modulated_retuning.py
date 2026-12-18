#!/usr/bin/env python3
"""Frozen numeric 207: exact modulated-gap witness and sharp trace budget."""
from fractions import Fraction as Q
from itertools import product, permutations
from pathlib import Path
import runpy
import sympy as S

old=runpy.run_path(Path(__file__).with_name("check_resonant_frozen_m_retiming.py"))
I,Add,Sub,Mul,Sc,Sq,Sqrt=[old[k] for k in ("I","Add","Sub","Mul","Sc","Sq","Sqrt")]
p,q0,G0,mu=[old[k] for k in ("P","qO","GO","mu")]
def Inv(a):
    assert a[0]>0
    return I(1/a[1],1/a[0])
def Div(a,b):return Mul(a,Inv(b))
def show(a):return tuple(float(v) for v in a)

# Symbolic weighted rank comparison, before any choice of constants.
s,t,g,h,w,G,Delta,p0,X0,P0=S.symbols("s t g h w G Delta p X0 P0")
labs=list(product(range(3),(-1,1),(-1,1)))
for i,si,ti in labs:
    for j,sj,tj in labs:
        ordinary=rich=0
        for m in range(3):
            ki,kj=1-2*(m==i),1-2*(m==j)
            if si*ki!=sj*kj:continue
            if (i,ti)!=(j,tj):rich+=h*h/3
            for r in product((-1,1),repeat=3):
                if ti*r[i]==tj*r[j]:continue
                ordinary+=(g+ti*w*r[i]*ki)*(g+tj*w*r[j]*kj)/24
        loss=s*ordinary+t*rich
        if i==j:
            want=(s*(g*g-w*w)+t*h*h) if si==sj and ti!=tj else 0
        else:
            P=(s*g*g+2*t*h*h)/3
            want=P/2-s*w*w/6 if si==sj else P+s*w*w/3
        assert S.expand(loss-want)==0, (i,si,ti,j,sj,tj)
print("144 exact weighted local losses (all labels and both orientations)")

# The actual calibration equations, not mere equality of table classes.
R=S.Symbol("R")
oldW,newW=2*G,2*(G-2*R/3)
oldU,oldV=Delta+5*G,Delta-G
newU,newV=oldU-R/3,oldV-4*R/3
P,Qm=(oldU+2*oldV)/3,(newU+2*newV)/3
assert S.expand(newU+newV-R-(2*Delta+2*newW))==0
assert S.expand(p0*p0+G-2*R/3-(Qm/2-R/6)-(p0*p0+G-P/2))==0
assert S.expand(p0*p0+G-2*R/3-(Qm+R/3)-(p0*p0+G-P))==0
source,ta,tb=S.symbols("u a b")
d1,d2=ta-source,tb-source
q_per=2*(d1*d1+d2*d2)
trace_min=(S.Rational(2,9))*((d1*d1+d2*d2+(ta-tb)**2))
assert S.expand(9*trace_min-q_per-2*(ta-tb)**2)==0
assert S.expand(trace_min.subs({source:S.Rational(2,3),ta:-S.Rational(1,3),tb:-S.Rational(1,3)}))==S.Rational(4,9)
print("fixed old numerical K,M and sharp transverse charge identities")

delta=Mul(p,Sub(Sc(5,p),I(2)))
U0=Add(delta,Sc(5,G0));V0=Sub(delta,G0)
aC=24-64*mu
ell=Sub(Sc(12-32*mu,p),Sc(2*aC,q0))
assert ell[0]>4
k=S.Symbol("k") # formal real borrowing amplitude; k² rational.
N=240000
arcs=((0,8),(9,13),(4,6),(10,11)) # zero-indexed words 0000..1111
J=list(permutations(range(4),2));ix={g:j for j,g in enumerate(J)}
assert len(J)==12 and N%16==0
r0=Q(1,4)-Q(32,3)*mu
for s,d2,lex in [(Q(191,10000),Q(1,400),"nearby"),(Q(185,10000),Q(6,185),"saturated")]:
    t=mu-s; d=Sqrt(I(d2));kap=Sc(4*s*d2,Sq(p))
    gg=Sub(G0,Sc(Q(2,3),kap)); U=Sub(U0,Sc(Q(1,3),kap));V=Sub(V0,Sc(Q(4,3),kap))
    drop=Sc(Q(2,3),kap)
    x=Div(Sc(2,drop),Add(ell,Sqrt(Add(Sq(ell),Sc(4*aC,drop)))))
    q=Sub(q0,x)
    D=Sc(Q(1,6),Add(gg,Sc(16,Sq(q))))
    a=Sc(Q(1,3),Add(Sub(Sqrt(Sc(1/s,U)),Sc(2,p)),Sc(8,q)))
    b=Sc(1/t,Sub(q,Sc(s,a)))
    h2=Sub(Sc(1/t,Sub(D,Sc(s,Sq(a)))),Sq(b))
    h0=Sqrt(h2)
    arms=(a,Sub(b,h0),Add(b,h0))
    assert min(A[0] for A in arms)>Q(1,10)
    dc=Sub(Sc(2,p),Sc(8,q));mod=Sc(2,Mul(p,d))
    for j,A in enumerate(arms):
        gap=Add(dc,Sc(3,A));var=mod if j==0 else I(0)
        assert Sub(gap,var)[0]>2*p[1]
        assert Add(gap,var)[1]<6*p[0]
    assert Sub(Sub(Sc(2,p),Sc(4,Sq(p))),Sc(2,gg))[0]>0

    # Physical row ledger; moments carry the formal borrowing amplitude.
    def integer(x):
        assert x.denominator==1
        return int(x)
    cnt=[0]*16
    means=[[0]*12 for _ in cnt]
    mom=S.zeros(12)
    def put(z,v,n):
        n=integer(Q(n)); cnt[z]+=n
        nz=[i for i in range(12) if v[i]]
        for i in nz:
            means[z][i]+=n*v[i]
            for j in nz:mom[i,j]+=n*v[i]*v[j]
    for i,(z,Z) in enumerate(arcs):
        assert (z^(1<<(3-i)))==Z
        nbs=[j for j in range(4) if j!=i]
        for m in nbs:
            ki={j:1-2*(j==m) for j in nbs}
            for selectors in product((-1,1),repeat=3):
                phase={j:r*ki[j] for j,r in zip(nbs,selectors)}
                src=[0]*12;up=[0]*12;down=[0]*12
                for j in nbs:
                    src[ix[j,i]]=Q(2,3)*k*phase[j]
                    up[ix[j,i]]=down[ix[j,i]]=-Q(1,3)*k*phase[j]
                    up[ix[i,j]]=2*ki[j];down[ix[i,j]]=-2*ki[j]
                for word,v in ((z,src),(Z,up),(Z,down)):
                    put(word,v,N*s/24)
            for phase in (-1,1): # b±h equally often
                src=[0]*12;up=[0]*12;down=[0]*12
                for j in nbs:
                    up[ix[i,j]]=2*ki[j];down[ix[i,j]]=-2*ki[j]
                for word,v in ((z,src),(Z,up),(Z,down)):
                    put(word,v,N*t/6)
    def locations(nr):
        nr=integer(Q(nr));assert nr%2==0
        rem=nr//2
        for z in range(16):
            use=min(rem,(N//16-cnt[z])//2)
            assert use>=0
            yield z,use
            rem-=use
        assert not rem
    for i in range(4):
        v=[int(j==i) for j,_ in J]
        for z,use in locations(N*Q(8,3)*mu):
            put(z,v,use);put(z,[-a for a in v],use)
    borrowed=Q(2,3)*s*d2
    assert 0<borrowed<=r0 and (borrowed==r0)==(lex=="saturated")
    for j in range(12):
        # The base rows are unchanged; their new opposite scores have square
        # (r0-borrowed)/r0.  Their conditional sum is automatically zero.
        for z,use in locations(N*r0):
            cnt[z]+=2*use
            mom[j,j]+=2*use*S.Rational((r0-borrowed)/r0)
    for i in range(16):
        assert cnt[i]<=N//16
        put(i,[0]*12,N//16-cnt[i])
        assert cnt[i]==N//16
    assert all(S.expand(a)==0 for mean in means for a in mean)
    assert all(S.expand(mom[i,j]).subs(k*k,S.Rational(d2))==N*Q(1,4)*(i==j)
               for i,j in product(range(12),repeat=2))
    print(lex,"site G,Q",show(gg),show(kap),"; arms",[show(A) for A in arms])
    print("  exact physical conditional centering and I_12/4 at base rank",N)
print("the saturated example spends the entire transverse budget at every site")
