# CP-A59: actual odd-place summands in A294, with the original strict primitive.
import sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(root/'CP-A58'),str(root/'CP-A57')]
import locallead3 as L
from common import solve,dual
from collections import Counter
import numpy as np
from itertools import product
from fractions import Fraction as F

# Actual S8 mod4 from the previously certified IR16.14 generator values.
gens=[(1,0,2,1),(15,0,0,1),(5,0,0,1),(1,0,0,5),(1,2,0,1)]
S4={(1,0,0,1):0}; todo=list(S4)
for g in todo:
    l,m=L.phases[g]
    for h,s in zip(gens,[0,0,1,0,3]):
        gh=L.mm(g,h,16); v=(S4[g]+s-L.det(g)*l*L.phases[h][1])%4
        if gh not in S4:S4[gh]=v;todo.append(gh)
        assert S4[gh]==v
assert len(S4)==2048
print('S4 phase edges',len(S4)*len(gens),flush=True)

# Local generators at the precision actually needed for the original full strict witness.
def frames(p,sw):
    B=(0,1,1,0) if p==3 else (0,1,1,-1) if p in (5,43) else (1,0,0,1)
    B=L.mm(B,(1,0,0,sw),512)
    gs=[L.mm(L.mm(L.invg(B,512),g,512),B,512) for g in [(p,0,0,1),(1,2,0,1)]]
    return [tuple((-a if g[3]%4==3 else a)%512 for a in g) for g in gs]

Hmods=np.array([16,32,64,256,32])
Qmods=2*Hmods
Jmods=np.array([1,2,4,16,2])
eye=np.eye(5,dtype=np.int64)
def mixed(g,n):
    return (L.P1@L.rho(g,int(max(n)))@L.Pinv)%n[:,None]

def kap(T,a,i,o,n,other=None):
    if other is None: other=a
    v=T.div(T.act(other,i),a)
    assert v[0]==0
    k=v[1]*n/T.N
    assert k.denominator==1,(T.p,n,v)
    return int(k*o)%n

def ref(T,G,klist,sw,ori,off):
    # Recover the *actual* M8 and the linked sqrt(1-r). A sign choice of their
    # square roots does not affect the exponents mod 16 or mod 4, respectively.
    L8,M8=L.p3_lead(T,sw,ori) if T.p==3 else T.lead(sw,ori)
    xi=T.power(L8,-1); x=T.power(xi,2); zz=T.zeta(8,ori)
    if T.p==3:
        h=T.div(T.mul(L8,T.mul(T.rational(2),(F(1,8),F(0)))),T.mul(T.power(zz,3),T.sqrt2(ori)))
    elif T.p in (7,17):
        h=T.mul(T.mul(T.zeta(4,ori),x),T.sqrt2(1))
    else:h=T.mul(T.zeta(4,ori),x)
    hm=T.power(h,F(1,2));hp=T.div(T.power(M8,2),hm)
    # Choose the fourth-root phase of 30 with square sqrt2 sqrt3 sqrt5.
    r30=T.mul(T.sqrt2(ori),T.mul(T.root(T.rational(3),off[3],ori),T.root(T.rational(5),off[4],ori)))
    assert T.power(r30,2)==T.rational(30)
    R30=T.power(r30,F(1,2))
    ans=[]
    for i,(g,k) in enumerate(zip(G,klist)):
        a,b,c,d=g;gg=tuple(x%16 for x in g)
        A=c//2%2;B=b//2%2;chi=L.det(g);j=((d-1)//4+int(chi%8 in (3,5)))%2
        m=kap(T,T.power(M8,F(1,2)),i,ori,16)
        J=kap(T,hm,i,ori,4,hp if A else hm)
        K=kap(T,R30,i,ori,4)
        assert m%8==L.phases[gg][1] and J%2==j
        y1=-4*J+8*(int(k[3])%2); y3=m+4*K+8*j*B+8*((int(k[0])+int(k[5]))%2)
        y4=-4*m*m
        PS=8*((3*m*m-m)//2+S4[gg]) # only mod 32 needed
        z=(PS-y4-4*y1-4*y3)%32
        assert z%2==0
        y2=(z//2*pow(3,-1,16))%16
        Y=np.array([0,y1,y2,y3,y4],dtype=np.int64)%16
        assert Y[1]%4==Y[2]%4==0 and (Y[1]-Y[2])%8==0 and (Y[4]-4*Y[3])%8==0
        ans.append(Y)
    return ans

def local_lift(p,G,B1):
    # first choose the least mixed representatives, then choose the least
    # possible change of the inertia coordinate in the central Z/4 kernel.
    vF,vI=[np.array(v,dtype=np.int64).copy() for v in B1]
    DF,DI=[mixed(g,Hmods) for g in G]
    T=eye.copy();S=np.zeros((5,5),dtype=np.int64)
    for _ in range(p):
        S=(S+T)%Hmods[:,None]; T=T@DI%Hmods[:,None]
    z=((eye-T)@vF+(DF-S)@vI)%Hmods
    assert all(z[j]==0 for j in (0,1,2,4)) and z[3]%64==0
    r=int(z[3]//64)
    ks=[k for k in range(4) if (r+(1-p)*k)%4==0]
    assert ks,(p,r)
    vI[3]+=64*ks[0]
    assert np.all(((eye-T)@vF+(DF-S)@vI)%Hmods==0)
    return [vF,vI],ks[0]

def qlocal(G,kk,Bh):
    D=np.vstack([L.rho(g,32)-eye for g in G])
    xx=2*np.stack([L.beta(g,k) for g,k in zip(G,kk)]).ravel()
    v=solve(D,xx,32)
    assert v is not None and np.all((D@v-xx)%32==0)
    out=[]
    for g,B in zip(G,Bh):
        q=(2*B-L.P1@(L.rho(g,512)-eye)@v)%Qmods
        assert np.all(q%32==0),(q,G,B,v)
        out.append(q//32)
    return out,v

def pair(y,q):
    return int(y@L.Pinv@q)%16

def invcup(p,ori,G,Y,Q):
    # Evaluate the cup extension on FI and I^p F, whose base components agree.
    yF,yI=Y;qF,qI=Q
    DF,DI=[dual(g,16) for g in G]; RF,RI=[mixed(g,Jmods) for g in G]
    y=np.zeros(5,dtype=np.int64);q=y.copy();D=eye.copy();R=eye.copy();z=0
    for _ in range(p):
        w=R@qI%Jmods;z=(z+pair(y,w))%16
        y=(y+D@yI)%16;q=(q+w)%Jmods;D=D@DI%16;R=R@RI%Jmods[:,None]
    assert np.all((yF+DF@yI-y-D@yF)%16==0),(p,'dual tame relation',Y,G)
    assert np.all((qF+RF@qI-q-R@qF)%Jmods==0),(p,'primal tame relation')
    defect=(pair(yF,RF@qI%Jmods)-z-pair(y,R@qF%Jmods))%16
    return -defect*pow(p*ori,-1,16)%16

def run(p):
    T=L.Tame(p)
    base=np.array([[int(T.rational(x)[1]//(p+1)),int(T.rational(x)[0])] for x in L.pars],dtype=np.int64).T
    z=T.rational(F(96,215));base[:,1]=[-int(z[1]//(p+1)),-int(z[0])]
    mu=T.rational(F(119,215));mv=int(mu[0]);ml=int(mu[1]//(p+1));art=(mv,mv*(p-1)//2-ml)
    cnt=Counter();examples={};cals=0
    for sw in (1,3):
        G=frames(p,sw);chi=np.array([L.det(g)%64 for g in G]);ph=np.array([L.phases[tuple(x%16 for x in g)] for g in G]);Es=np.array([L.eps6(g) for g in G])
        for ori in range(1,64,2):
            K=ori*base
            opts=[[o for o in range(s) if np.all((K[:,i]+(chi-1)*o-Es[:,i])%L.STEP[i]==0)] for i,s in enumerate([2,8,8,2,2,2])]
            for off in product(*opts):
                kk=(K+(chi-1)[:,None]*np.array(off)[None,:])%64
                if not np.all(kk[:,1:3]%8==ph) or not T.lead_ok(sw,ori,off):continue
                label=sw*ori%16
                # label 7 at 5,17's negative 9; or the other linked orientation.
                global_label=label if p in (3,5,43) else (-label)%16
                assert global_label in (7,15)
                sC,sA=T.normsigns(ori,off);B1=[]
                for i,(g,k) in enumerate(zip(G,kk)):
                    v=L.evR(tuple(g),tuple(k)).copy()
                    v[2]^=32*int(sC[i]);v[3]^=32*int(sA[i])
                    if global_label==7:
                        v[3]^=32*((int(k[0])+int(k[1])+int(k[3])+int(k[4]))%2) # chi43
                    else:
                        v[3]^=32*(int(k[5])%2);v[2]^=32*(int(k[0])%2)
                    B1.append(v)
                Bh,adj=local_lift(p,G,B1)
                Y=ref(T,G,kk,sw,ori,off);Q,v=qlocal(G,kk,Bh)
                val=invcup(p,ori,G,Y,Q)
                # Independent calibration of the coefficient inclusion and
                # sign against every local ordinary order-four character.
                for f,i in product(range(4),repeat=2):
                    if (p-1)*i%4:continue
                    delta=[np.array([0,0,0,4*x,0],dtype=np.int64) for x in (f,i)]
                    v2=invcup(p,ori,G,Y,[(a+b)%Jmods for a,b in zip(Q,delta)])
                    assert (v2-val)%16==4*(art[0]*f+art[1]*i)%16,(p,ori,art,val,v2,f,i)
                    cals+=1
                cnt[(global_label,val,adj)]+=1
                examples.setdefault((global_label,val,adj),(sw,ori,off))
    assert sum(cnt.values())==128,(p,cnt)
    print('ODD',p,'artin',art,'cases',sum(cnt.values()),'calibrations',cals,'table',sorted(cnt.items()),'examples',sorted(examples.items()),flush=True)
if __name__=='__main__':
    for p in (3,5,7,17,43):run(p)
