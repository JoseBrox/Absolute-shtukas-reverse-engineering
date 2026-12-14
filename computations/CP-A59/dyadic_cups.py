# CP-A59: dyadic local cup via an explicit unramified quartic comparison.
# All rational local root signs and all marked frame/orientation alternatives retained.
from odd_cups import *
from common import local_bits,hilbits
from dataclasses import dataclass
from functools import lru_cache

places=[(-1,0,0),(5,1,0),(1,2,0),(1,0,1)]
M=1<<64

def vp(x,p=2):return L.vp(F(x),p)
def umod(x,n):x=F(x);assert x.denominator%2;return x.numerator*pow(x.denominator,-1,n)%n
def decomp(x):
    v,u=vp(x);a=umod(u,256);s=int(a%4==3)
    j=next(j for j in range(64) if pow(5,j,256)==(-1)**s*a%256)
    z=u/((-1)**s*5**j);assert umod(z,256)==1
    return v,s,j,z

def sqrt_unit(z):
    x=umod(z,M);assert x%8==1
    roots=[1,5]
    for n in range(4,65):
        roots=[a for r in roots for a in (r,r+(1<<(n-1))) if (a*a-x)%(1<<n)==0]
        assert len(roots)==2
    a=min(roots);assert (a*a-x)%M==0 and a%4==1
    return a

@dataclass(frozen=True)
class Root:
    a:F; e:tuple
    def __mul__(self,y):
        if not isinstance(y,Root):return Root(self.a*F(y),self.e)
        s=tuple(x+z for x,z in zip(self.e,y.e))
        fac=F((-1)**(s[0]//2)*2**(s[1]//2)*5**(s[2]//2))
        return Root(self.a*y.a*fac,tuple(x%2 for x in s))
    def inv(self):
        fac=F((-1)**self.e[0]*2**self.e[1]*5**self.e[2])
        return Root(1/(self.a*fac),self.e)
    def __truediv__(self,y):
        if isinstance(y,Root):return self*y.inv()
        return Root(self.a/F(y),self.e)
    def rat(self):
        assert self.e==(0,0,0),self
        return self.a

@lru_cache(None)
def root(x,off):
    v,s,j,z=decomp(x)
    a=F((-1)**off*5**(j//2))*F(2)**(v//2)*sqrt_unit(z)
    r=Root(a,(s,v%2,j%2));xx=(r*r).rat()-F(x)
    assert xx==0 or vp(xx)[0]>=48
    return r
r5local=Root(F(1),(0,0,1))

def check_square(x,a):
    z=x*x-F(a);assert z==0 or vp(z)[0]>=45,(x,a,z)

def signclass(w):
    # All approximation errors below have valuation >45; this verifies
    # squareclass stability with a substantial margin.
    v,u=vp(w);assert v<35
    return ((-1)**int(umod(u,8)%4==3))*2**(v%2)*5**int(umod(u,8) in (3,5))

@lru_cache(None)
def local_w(off):
    r2=root(F(2),off[0]);rl=root(F(96,215),off[1]);rm=root(F(119,215),off[2])
    r21=root(F(3),off[3])*root(F(7),off[5])
    T=(rl*rm/(r2*r21)*F(215,4)).rat();Cu=(r2*rl/r5local*F(215,8)).rat();Cv=(r21/r5local).rat()
    check_square(T,17);check_square(Cu,129);check_square(Cv,F(21,5))
    return signclass(10+2*T),signclass(Cu-27+4*Cv)

def dyadframe(sw):
    B=L.mm((0,1,1,0),(1,0,0,sw),128)
    gs=[L.mm(L.mm(L.invg(B,128),(chi,2*(c2+85*c5),0,1),128),B,128) for chi,c2,c5 in places]
    return [tuple((-a if g[3]%4==3 else a)%128 for a in g) for g in gs]

def kbase(x,g):
    v,s,j,_=decomp(x);chi,c2,c5=g
    return (s*((chi-1)//2)+v*c2+j*c5)%64

def dyad():
    base=np.array([[kbase(x,g) for x in L.pars] for g in places],dtype=np.int64)
    # use inverse of the SAME positive lambda root (as in A57/A58).
    base[:,1]=[-kbase(F(96,215),g)%64 for g in places]
    table=Counter();examples={};qs=set();ws=set()
    for sw in (1,3):
        G=dyadframe(sw);ch=np.array([L.det(g)%64 for g in G])
        ph=np.array([L.phases[tuple(x%16 for x in g)] for g in G]);Es=np.array([L.eps6(g) for g in G])
        D=np.vstack([L.rho(g,128)-eye for g in G])
        for ori in range(1,64,2):
            label=sw*ori%16
            if label not in (7,15):continue
            K=ori*base
            opts=[[o for o in range(s) if np.all((K[:,i]+(ch-1)*o-Es[:,i])%L.STEP[i]==0)] for i,s in enumerate([2,8,8,2,2,2])]
            for off in product(*opts):
                if off[0]!=int(ori%8 in (3,5)):continue # actual marked sqrt2
                kk=(K+(ch-1)[:,None]*np.array(off)[None,:])%64
                if not np.all(kk[:,1:3]%8==ph):continue
                assert off[2]%4==0
                w4,w5=local_w(tuple(off));ws.add((w4,w5));f4=local_bits(F(w4),2);f5=local_bits(F(w5),2)
                xx=2*np.stack([L.beta(g,k) for g,k in zip(G,kk)]).ravel()
                v=solve(D,xx,32);assert v is not None and np.all((D@v-xx)%32==0)
                q=[];psi0=[]
                for j,(g,k) in enumerate(zip(G,kk)):
                    chi=places[j][0]%16;s=int(chi%4==3);t=int(chi%8 in (3,5))
                    u=(chi*(-1)**s-1+4*int(k[0])%16)%16;assert u in (0,8)
                    f1=u//8
                    v3=chi*(3 if t else 1)%16;assert v3 in (1,7,9,15)
                    f3=int(v3 in (7,9))
                    corr=(int(k[0])+int(k[1])+int(k[3])+int(k[4]))%2 if label==7 else int(k[5])%2
                    R=L.evR(tuple(g),tuple(k)).copy()
                    d=L.P1@(L.rho(g,128)-eye)@v
                    u=(2*R-d)%128;assert np.all(u%32==0),(u,g)
                    q.append((L.Pinv@(u//32))%2)
                    # subtract the ordinary unramified Z/4 character theta:
                    # 2 f_unr-theta = -chi_5. f2=0 on the actual dyadic group.
                    psi0.append(int(u[3]//32+2*(f1+f3+f4[j]+f5[j]+corr)-int(k[4])%2)%4)
                q=np.array(q);assert np.all(q[2,:]==0)
                assert psi0[2]==0 and psi0[0]%2==0 and psi0[3]%2==0,(psi0,off,ori,sw)
                # The remaining character is killed on an even unramified power.
                # 30 M^2 14^2 has class -200 modulo fourth powers.
                psi=(3+psi0[0]+2*psi0[1]+psi0[3])%4
                assert psi%2==hilbits(2,local_bits(F(-200),2),q[:,3]),(psi,q,psi0)
                qs.add(tuple(psi0))
                # J/2 is chi_-1 or chi_lambda, the two IR17 linked h phases.
                for h in (0,1):
                    a=F(5 if h==0 else 30)
                    binary=(hilbits(2,local_bits(a,2),q[:,1])+hilbits(2,local_bits(F(30),2),q[:,2]))%2
                    val=(8*binary+4*psi)%16
                    table[(label,h,psi,binary,val)]+=1
                    examples.setdefault((label,h,psi,binary,val),(sw,ori,off,psi0,w4,w5))
    print('DYAD tables',sorted(table.items()),'cases',sum(table.values())//2,'psi0',sorted(qs),'norm squareclasses',sorted(ws),'examples',sorted(examples.items()),flush=True)
if __name__=='__main__':dyad()
