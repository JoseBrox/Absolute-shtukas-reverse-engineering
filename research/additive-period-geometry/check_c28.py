"""Exact C28 certificates: finite Kummer overgroup, lag, and totient bound."""
from itertools import product
from math import comb, gcd, isqrt
import numpy as np

N=32
ID=(1,0,0,1)
GEN=[(31,0,0,1),(1,2,0,1),(1,0,2,1),(5,0,0,1)]
STEP=np.array([16,2,4,4,1,1,1],dtype=np.int64)

def add(P,Q,p,l):
    if P is None:return Q
    if Q is None:return P
    x,y=P;u,v=Q
    if x==u and (y+v)%p==0:return None
    m=((v-y)*pow(u-x,-1,p) if x!=u else (3*x*x-2*(1+l)*x+l)*pow(2*y,-1,p))%p
    z=(m*m+1+l-x-u)%p
    return z,(m*(x-z)-y)%p

def mul(n,P,p,l):
    Q=None
    while n:
        if n&1:Q=add(Q,P,p,l)
        P=add(P,P,p,l);n//=2
    return Q

def mm(a,b,n=N):
    x,y,z,w=a;u,v,s,t=b
    return ((x*u+y*s)%n,(x*v+y*t)%n,(z*u+w*s)%n,(z*v+w*t)%n)

def det(a):return (a[0]*a[3]-a[1]*a[2])%N

def sections():
    p=2857;l=96*pow(215,-1,p)%p;A=(231,2726);B=(262,2508)
    assert all(p%d for d in range(2,isqrt(p)+1)) and l==625
    for P,e in [(A,0),(B,1)]:
        x,y=P;assert (y*y-x*(x-1)*(x-l))%p==0
        assert mul(4,P,p,l)==(e,0) and mul(8,P,p,l) is None
    pt={(a,b):add(mul(a,A,p,l),mul(b,B,p,l),p,l) for a,b in product(range(8),repeat=2)}
    assert len(set(pt.values()))==64
    def root(e,P):
        x,y=P;other=[(r-e)%p for r in (0,1,l) if r!=e]
        return ((x-e)**2-other[0]*other[1])*pow(2*y,-1,p)%p
    ra,rb=root(0,A),root(1,B)
    assert pow(ra,4,p)==l and pow(rb,4,p)==(1-l)%p
    i=next(i for i in range(2,p) if i*i%p==p-1);assert i==896
    logs={pow(i,k,p):k for k in range(4)};sec={}
    for a,b,c,d in product(range(8),repeat=4):
        if a%2==0 or d%4!=1 or b%2 or c%2:continue
        ka=logs[root(0,pt[a,c])*pow(ra,-1,p)%p];kb=logs[root(1,pt[b,d])*pow(rb,-1,p)%p]
        assert ka%2==c//2%2 and kb%2==b//2%2
        sec[(a,b,c,d)]=(ka,kb)
    assert len(sec)==128
    for g,(ka,kb) in sec.items():
        for h,(la,lb) in sec.items():
            assert sec[mm(g,h,8)]==((ka+det(g)*la)%4,(kb+det(g)*lb)%4)
    return sec

SEC=sections()
def section(a):return np.array([(det(a)-1)//2,int(det(a)%8 in (3,5)),*SEC[tuple(x%8 for x in a)],0,0,0],dtype=np.int64)

def rho(a):
    x,y,z,w=a;out=np.zeros((5,5),dtype=np.int64)
    for j in range(5):
        for i in range(5):
            out[i,j]=sum(comb(4-j,l)*comb(j,i-l)*x**(4-j-l)*z**l*y**(j-i+l)*w**(i-l) for l in range(max(0,i-j),min(i,4-j)+1))*(x*w-y*z)%32
    return out

def cb81(g,k):
    _,a,L,M,f,s,r=map(int,k);th=L+f+r-5*a;sv=M+f+r-s
    X=g[2]//2%2;Y=g[1]//2%2;h=(g[3]-1)//4%2
    return np.array([M-2*(3*f+s+3*sv+7*r),8*(h+a%2),8*((X*Y+th+s+r)%2),8*(h+X*Y+f+s+sv+r),L-2*(6*a+4*th)],dtype=np.int64)%16

def verify():
    V=np.array([[0,0,4,0,2],[1,8,0,8,0],[0,0,4,0,3],[0,8,0,0,0]])
    W=np.array([[0,0,0,0,0],[0,0,0,0,0],[0,0,8,0,4],[4,0,8,0,0],[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0]])
    U=np.array([cb81(g,section(g)) for g in GEN]);Z=np.array([cb81(ID,np.eye(7,dtype=np.int64)[i]*d) for i,d in enumerate(STEP)])
    R=np.array([rho(g) for g in GEN]);eye=np.eye(5,dtype=np.int64)
    for mod,K in [(32,W),(16,Z)]:
        for i,d in enumerate(STEP):
            assert np.all((32//d*K[i])%mod==0)
            for g,r in zip(GEN,R):assert np.all((r@K[i]-det(g)*K[i])%mod==0)
    gs=[ID];ix={ID:0};ks=[np.zeros(7,dtype=np.int64)];vs=[np.zeros(5,dtype=np.int64)];us=[np.zeros(5,dtype=np.int64)]
    se=[section(g) for g in GEN];edges=0
    for n,g in enumerate(gs):
        r=rho(g);assert np.all(us[n]%16==cb81(g,ks[n]))
        for j,a in enumerate(GEN):
            gg=mm(g,a);kk=(ks[n]+det(g)*se[j])%32
            vv=(vs[n]+r@V[j])%32;uu=(us[n]+r@U[j])%16
            if gg not in ix:ix[gg]=len(gs);gs.append(gg);ks.append(kk);vs.append(vv);us.append(uu)
            k=ix[gg];delta=(kk-ks[k])%32;assert np.all(delta%STEP==0)
            assert np.all((vv-vs[k]-(delta//STEP)@W)%32==0)
            assert np.all((uu-us[k]-(delta//STEP)@Z)%16==0)
            edges+=1
    assert len(gs)==32768 and edges==131072
    def word(word):
        g=ID;k=np.zeros(7,dtype=np.int64);v=np.zeros(5,dtype=np.int64)
        for j in word:
            v=(v+rho(g)@U[j])%32;k=(k+det(g)*se[j])%32;g=mm(g,GEN[j])
        return g,k,v
    g,k,v=word([2,2,0,3]);h,l,u=word([0,2,3,2]);d=(k-l)%32
    assert g==h==(27,0,12,1) and list(d)==[0,0,24,0,0,0,0]
    assert list((v-u-6*Z[2])%32)==[0,0,16,0,0]
    print('Kummer sections 16384; group 32768; edges',edges,'; CB81 relation defect verified')

def lag():
    count=0
    for n in range(1,23):
        mask=(1<<n)-1
        def mulr(a,b):
            c=0
            while b:
                if b&1:c^=a
                a<<=1;b>>=1
            return c&mask
        def mulp(a,b):
            c=[0]*24
            for i,x in enumerate(a):
                if x:
                    for j,y in enumerate(b[:24-i]):
                        if y:c[i+j]^=mulr(x,y)
            return c
        def compose(f,g):
            v=[0]*24
            for a in reversed(f):v=mulp(v,g);v[0]^=a
            return v
        for av in [0,*range(2,n),n]:
            a=(1<<av)&mask
            for b in [1,3&mask]:
                f=[0]*24;f[2]=a;f[4]=b;f[6]=mask;f[8]=b;f[10]=1
                g=f
                for _ in range(2):g=compose(f,g)
                def pw(x,e):
                    y=1
                    for _ in range(e):y=mulr(y,x)
                    return y
                assert g[8]==pw(a,7)
                assert g[16]==mulr(pw(a,3),pw(b,4))^mulr(pw(a,9),pw(b,2))^mulr(pw(a,12),b)
                assert not any(x for j,x in enumerate(g) if j not in (8,16))
                g4=compose(f,g);g5=compose(f,g4)
                assert not any(g5)
                if av==0:assert g4[16]==1
                else:assert not any(g4) and (not any(g))==(3*av>=n)
                count+=1
    print('thick lag tests',count)

def totient():
    count=0
    for w in [3,5,7,11,17,31]:
        for s in range(9):
            ds=[2**j*d for j in range(s+1) for d in (1,w)]
            ph={d:sum(gcd(i,d)==1 for i in range(1,d+1)) for d in ds}
            for y in range(1,w*2**s+1):
                assert sum(ph[d] for d in ds if d<=y)<=2*y
                count+=1
    print('totient cutoff tests',count)

if __name__=='__main__':verify();lag();totient()
