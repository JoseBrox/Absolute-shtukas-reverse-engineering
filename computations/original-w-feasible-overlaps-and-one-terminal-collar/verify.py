from fractions import Fraction as F
from itertools import product
from random import Random

r=F(1,48000*4000)
geom=0
for m,om,la,sgn in product((1,2,7,31,97),(r/9,r/7,r/4-r/500),
                           (r/99,r/320),(-1,0,1)):
    th=sgn*la/128
    si=[om*i/m for i in range(m+1)]
    L=[-2*r+s for s in si]; R=[2*r+s for s in si]
    tl=[F(0)]*m+[-r+la/2]; tr=[F(0)]*m+[r-la/2]
    A=lambda x,y:(min(x,y)+r-th,max(x,y)-r+th)
    T=lambda x,y:(max(x,y)-r+th,min(x,y)+r-th)
    H=[A(x,y) for x,y in zip(L,R)]
    assert H[0][0]==-r-th and H[-1][1]==r+om+th
    for i in range(m):
        assert T(tl[i],tr[i])==(-r+th,r-th)
        assert H[i][0]<H[i+1][0]<-r/8<r/8<H[i][1]<H[i+1][1]
        assert A(R[i],L[i+1])==(H[i+1][0],H[i][1])
    assert T(tl[m],tr[m])==(-la/2+th,la/2-th)
    assert -la < -la/2+th < la/2-th < la
    ti=T(tr[m-1],tl[m])
    assert ti[0]<-r/2-r/16<-r/2+r/16<ti[1]
    assert ti[0]<=-la/2+th and la/2-th<=ti[1]
    ab=A(R[m-1],R[m]);assert ab[1]<ab[0]
    assert max(map(abs,L+R))<9*r/4
    assert 3*r/4+23*r/60==F(17,30)*2*r
    geom+=1

def bits(a,b):return tuple(range(a,b))
def proj(v,X):return tuple(v[i] for i in X)
def image(V,X):return {proj(v,X) for v in V}
def compatible(G,heads,loc):
    return {v for v in G if all(proj(v,X) in I for X,I in zip(heads,loc))}
def iadd(a,b,mod):return tuple((x+y)%mod for x,y in zip(a,b))
def addset(a,b,mod):return {iadd(x,y,mod) for x in a for y in b}
cases=steps=0
for (prime,h),A,(heads,terms) in product(
    ((2,1),(2,2),(3,1),(3,2),(3,3),(7,1)),
    (((1,1,1),(3,1,0),(0,1,2),(1,0,1)),
     ((1,0,3),(1,1,0),(0,0,1),(1,1,1))),
    ((((0,1),(1,2),(2,3)),((0,1,2),(1,2),(1,))),
     (((0,1,2),(1,2,3),(1,2)),((0,1),(1,2),(1,))),
     (((0,1),(1,2),(2,3)),((0,1),(1,2),(0,1))),
     (((0,1,2),(1,2),(2,3)),((0,1,2),(1,),(0,1,2))))):
    j=max(0,h-int(prime==3));md=prime**j
    G=set(product(range(md),repeat=4))
    broad=tuple(sorted(set.union(*(set(X) for X in terms))))
    base=tuple(sorted(set.intersection(*(set(X) for X in terms))))
    def vals(term):
        return {tuple(sum(row[k]*v0 for k,v0 in zip(term,v))%md for row in A)
                for v in product(range(md),repeat=len(term))}
    S=vals(base);Sstar=vals(broad)
    loc=[image(vals(t),a) for a,t in zip(heads,terms)]
    star=[image(Sstar,a) for a in heads]
    Q=compatible(G,heads,loc); QS=compatible(G,heads,star)
    U=tuple();qp={()};mp={()}
    for idx,(ai,ti) in enumerate(zip(heads,terms)):
        O=tuple(sorted(set(U)&set(ai)));Z=tuple(sorted(set(ai)-set(U)))
        V=tuple(sorted(set(U)|set(ai)));oldU=U
        nxt=image(compatible(G,heads[:idx+1],loc[:idx+1]),V); mn=image(S,V)
        if idx:
            li={tuple(v[oldU.index(k)] for k in O) for v in qp}
            ri=image(vals(ti),O); bi=li&ri
            N=image({v for v in vals(ti) if all(v[k]==0 for k in O)},Z)
            NT=image({v for v in S if all(v[k]==0 for k in U)},Z)
            assert NT<=N and len(nxt)*len(mp)*len(li)*len(NT)==len(qp)*len(mn)*len(bi)*len(N)
            steps+=1
        U,qp,mp=V,nxt,mn
    assert U==tuple(range(4)) and qp==Q and mp==S
    assert S<=Q<=QS and Sstar<=QS
    DQS=len(QS)//len(Q);DM=len(Sstar)//len(Q&Sstar)
    assert len(Q)*DQS==len(QS) and DQS%DM==0
    Qplus=addset(Q,Sstar,md)
    assert Qplus<=QS and len(Qplus)*len(Q&Sstar)==len(Q)*len(Sstar)
    assert len(QS)*DM==len(Qplus)*DQS
    collar=tuple(k for k in broad if k not in base)
    carried={v for v in vals(collar) if all(proj(v,ai) in V for ai,V in zip(heads,loc))}
    assert addset(carried,S,md)==Q&Sstar
    cases+=1

# Pure-gate transfer with actual nested earlier supports and a literal paid W shift.
Rng=Random(344); pure=0
for prime,h in ((2,2),(3,1),(3,2),(3,3),(7,1)):
    md=prime**h; paid={3*i%md for i in range(md)}
    for a,b,c,d in product(range(1,4),range(2,5),range(6,9),range(7,10)):
        f=12;e=14; n=16
        H=set(range(a+1,b+1))
        I=set(range(b+1,a+1)); J=set(range(d+1,c+1))
        K0=set(range(b+1,f+1))-I-J
        for _ in range(10):
            ai=Rng.randrange(a,5); bi=Rng.randrange(1,b+1)
            ci=Rng.randrange(c,10); di=Rng.randrange(6,d+1)
            fi=Rng.randrange(11,13)
            W=[Rng.randrange(md) if i<=f else 0 for i in range(n)]
            Y=[Rng.randrange(md) if i<=min(c,d) else 0 for i in range(n)]
            for i in H|K0|set(range(fi+1,f+1)):
                W[i]=(Y[i]+Rng.choice(sorted(paid)))%md
            Wi=[W[i] if i<=fi else 0 for i in range(n)]
            Yi=[Y[i] if i<=di else 0 for i in range(n)]
            Ii=set(range(bi+1,ai+1)); Ji=set(range(di+1,ci+1))
            Ki0=set(range(bi+1,fi+1))-Ii-Ji
            assert all((W[i]-Wi[i])%md in paid for i in range(n))
            assert all((Wi[i]-Yi[i])%md in paid for i in Ki0)
            pure+=1
print(f"EN actual envelope/margin guards: {geom}; finite prefix steps: {steps}; collar controls: {cases}")
print(f"EN finite literal paid shift/pure splice controls: {pure}")
print("Algebra controls only; no evaluation of the remaining native quotient.")
