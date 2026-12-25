"""Exact FG controls; no native W directional rank evaluated."""
from fractions import Fraction as F
from itertools import product
from random import Random

r=1/F(48000*4000);kap=F(1,16); G=0
for n,t,om,theta in product((9,17,29),(1,2,4),(r/9,r/32),(-r/16384,0,r/16384)):
    if not 1<=t<n/2:continue
    s=[i*om/n for i in range(n+1)]; l,k=t-1,n-t+1
    a=[-F(3,2)*r+x-theta for x in s]
    b=[F(3,2)*r+x+theta for x in s]
    f=[-r+kap*x+theta for x in s]
    e=[r-kap*x-theta for x in s]
    assert a[l]<a[t]<a[k]<=a[n]<b[0]<=b[l]<b[n-t]<b[k]<=b[n]
    assert f[0]<=f[l]<f[k]<=f[n]<e[n]<=e[k]<e[l]<=e[0]
    assert b[l]-b[0]==a[l]-a[0]==a[n]-a[k]==om*(t-1)/n
    assert f[l]-f[0]==e[0]-e[l]==f[n]-f[k]==kap*om*(t-1)/n
    assert a[t]-a[0]==b[n]-b[n-t]==om*t/n
    if t==1:
        assert (a[0],b[l],f[0],e[l])==(a[0],b[0],f[0],e[0])
        assert (a[k],b[n],f[k],e[n])==(a[n],b[n],f[n],e[n])
    G+=1
assert G==54
assert F(199,500)*(1-F(1,8)+F(1,128)-F(1,3072))>F(35,100)
q=F(81,200)
assert F(2,5)/(1+q+q*q/2)<F(28,100)
assert F(28,100)*kap/F(35,100)==F(1,20)

def add(a,b,m):return tuple((x+y)%m for x,y in zip(a,b))
def sumset(a,b,m):return {add(x,y,m) for x in a for y in b}
rng=Random(270709)
checks=inc=out=0
for m,trial in product((2,3,4),range(12)):
    # Read rows: BLo, BLi, internal JR, common core, internal JL, BRi, BRo.
    # This is abstract coefficient algebra, not a reconstruction of W.
    A=[[rng.randrange(m) for i in range(7)] for j in range(7)]
    def entries(n):
        for x in product(range(m),repeat=n):
            yield (x,tuple(sum(u*v for u,v in zip(row,x))%m for row in A))
    def solve(n,zeros):
        return [(x,y) for x,y in entries(n) if not any(y[i] for i in zeros)]
    def im(Z,idx):return {tuple(y[i] for i in idx) for _,y in Z}
    def fc(Z,j):return {(x[j],) for x,y in Z}
    def both(Z,which,j):
        return {tuple(y[i] for i in which)+(x[j],) for x,y in Z}
    L=(0,1);R=(5,6)
    S0=solve(7,(2,3)); NL=solve(6,(2,3,4)); UL0=solve(5,(2,3,4))
    P0=im(S0,L);WL=im(NL,L);UL=im(UL0,L)
    allowed_L={y[1] for x,y in UL0}
    VL={b for b in P0 if b[1] in allowed_L}
    assert UL<=VL&WL and WL<=P0
    assert len(WL)*len(fc([(x,y) for x,y in NL if not any(y[i] for i in L)],5))==len(UL)*len(fc(NL,5))
    assert len(P0)*len(both([(x,y) for x,y in S0 if not any(y[i] for i in L)],(4,),6))==len(WL)*len(both(S0,(4,),6))
    vopt={b for b in VL if b[1]==0}
    assert len(VL)*len(vopt&WL)==len(VL&WL)*len(vopt)
    Sn=solve(1,(3,4)); NR=solve(2,(2,3,4)); UR0=solve(1,(2,3,4))
    Pn=im(Sn,R);WR=Pn&im(NR,R);UR=im(UR0,R)
    allowed_R={y[5] for x,y in solve(3,(2,3,4))}
    VR={b for b in Pn if b[0] in allowed_R}
    assert UR<=VR&WR
    Nw=[(x,y) for x,y in NR if tuple(y[i] for i in R) in WR]
    assert len(WR)*len(fc([(x,y) for x,y in NR if not any(y[i] for i in R)],1))==len(UR)*len(fc(Nw,1))
    LR=im(solve(2,(3,4,5,6)),(2,)); JR=im(Sn,(2,))
    assert len(Pn)*len(JR&LR)==len(WR)*len(JR)
    inc+=int(WL!=WL&VL)+int(WR!=WR&VR)
    out+=int(VL!=VL&WL)+int(VR!=VR&WR)
    checks+=1
assert checks==36

floors=0
for p,trial in product((2,3),range(30)):
    m=p*p
    def gen():
        a=(rng.randrange(m),rng.randrange(m));b=(rng.randrange(m),rng.randrange(m))
        return {((i*a[0]+j*b[0])%m,(i*a[1]+j*b[1])%m)
                        for i,j in product(range(m),repeat=2)}
    V,W=gen(),gen()
    floor={(p*i,p*j) for i,j in product(range(p),repeat=2)}
    Vf=sumset(V,floor,m)
    Vr={(x%p,y%p) for x,y in V}; Wr={(x%p,y%p) for x,y in W}
    assert len(W)*len(Vr&Wr)==len(W&Vf)*len(Wr)
    assert len({(3*x%(3*m),3*y%(3*m)) for x,y in W})==len(W)
    floors+=1
assert floors==60 and inc>0 and out>0
print(f"FG: {G} exact original band/width controls; {checks} bilateral finite neutral-quotient controls.")
print(f"{floors} nonnested ambient floor and paid-injection controls.")
print("No native directional discrepancy or real metric evaluated.")
