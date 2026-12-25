from fractions import Fraction as Q
from itertools import product
from random import Random

def add(A,B,m):
    return {tuple((x+y)%m for x,y in zip(a,b)) for a in A for b in B}

def size(A,p):
    n=len(A)
    out=0
    while n>1:
        assert n%p==0
        n//=p
        out+=1
    return out

def combine(parts,d,m):
    z={(0,)*d}
    for G in parts: z=add(z,G,m)
    return z

def kappa(E,F,K,p,m):
    A=add(E,K,m)
    B=add(F,K,m)
    J=add(A,B,m)
    val=size(A,p)+size(B,p)-size(J,p)-size(K,p)
    assert val==size(A&B,p)-size(K,p)
    return val

# Exact actual affine signs and scalar soft clipping; no signed f_p evaluated.
r=Q(1,192000000)
a0,t0=Q(43,100),Q(97,100)-Q(1,96000)
signs=clips=0
for theta in (Q(0),r/256,-r/256,r/1024,-r/1024):
    a,b=a0-r/2-theta,a0+r/2+theta
    s,t,u,v=t0-Q(7,8)*r+theta,t0-r/2-theta,t0+r/2+theta,t0+Q(7,8)*r-theta
    cuts=(a,b,s,t,u,v)
    for ell in sorted(set(cuts+tuple(z+d for z in cuts for d in (-r/20,r/20)))):
        gs=(ell-t0+Q(7,8)*r-theta,t0-r/2-ell-theta,
            ell-t0-r/2-theta,t0+Q(7,8)*r-ell-theta,
            a0-r/2-ell-theta,ell-a0-r/2-theta)
        assert gs==(ell-s,t-ell,ell-u,v-ell,a-ell,ell-b)
        assert [x>=0 for x in gs]==[ell>=s,ell<=t,ell>=u,ell<=v,ell<=a,ell>=b]
        signs+=1
        for depth in (1,2,3):
            previous=None
            hard=tuple(depth*int(x>=0) for x in gs)
            for L in (Q(1),1/r,10/r,100/r):
                now=tuple(min(depth,max(0,depth+L*g)) for g in gs)
                assert all(x>=y for x,y in zip(now,hard))
                if previous is not None: assert all(x>=y for x,y in zip(previous,now))
                for op,I in ((min,(0,1)),(min,(2,3)),(max,(4,5))):
                    difference=op(now[i] for i in I)-op(hard[i] for i in I)
                    assert 0<=difference<=sum(now[i]-hard[i] for i in I)
                    clips+=1
                previous=now

# Literal shared-denominator identity, incl. nontrivial source/denominator variation.
rng=Random(270406)
def subgroup(gens,m):
    d=len(gens[0]) if gens else 2
    return combine(({tuple(k*x%m for x in v) for k in range(m)} for v in gens),d,m)

shared=directed=pos=neg=0
for p,depth in ((2,1),(2,2),(2,3),(3,1),(3,2),(5,1)):
    m=p**depth
    for _ in range(84):
        draw=lambda: tuple(rng.randrange(m) for _ in range(2))
        A=subgroup([draw() for _ in range(rng.randrange(3))],m)
        B=subgroup([draw() for _ in range(rng.randrange(3))],m)
        K0=subgroup([draw() for _ in range(rng.randrange(2))],m)
        W=subgroup([draw() for _ in range(rng.randrange(3))],m)
        K1=add(K0,W,m)
        Am=add(A,K0,m); Bm=add(B,K0,m)
        W=K1
        diff=kappa(A,B,K1,p,m)-kappa(A,B,K0,p,m)
        assert diff==size(add(Am,Bm,m)&W,p)-size(Am&W,p)-size(Bm&W,p)+size(K0,p)
        d=size(K1,p)-size(K0,p)
        assert -d<=diff<=d
        shared+=1;pos+=diff>0;neg+=diff<0
        A1=add(A,subgroup([draw()],m),m)
        B1=add(B,subgroup([draw()],m),m)
        e=size(A1,p)-size(A,p)+size(B1,p)-size(B,p)
        diff=kappa(A1,B1,K1,p,m)-kappa(A,B,K0,p,m)
        assert -d<=diff<=e+d
        directed+=1
assert pos and neg

# Check common primitive held grade can enter only the denominator.
held=0
for p,m in ((2,4),(3,3),(3,9),(5,5)):
    for slope in range(m):
        U={(slope*y%m,y,z) for y,z in product(range(m),repeat=2)}
        V0={(0,0,z) for z in range(m)}
        earlier={(slope*y%m,y,0) for y in range(m)}
        assert U==add(V0,earlier,m)
        E=subgroup([(1,slope,0),(0,0,p)],m)
        F=subgroup([(p,1,0),(0,0,1)],m)
        EC={e for e in E if e[2]==0}; FC={f for f in F if f[2]==0}
        proj=lambda A:{(x-slope*y)%m for x,y,z in A}
        assert proj(E)==proj(EC) and proj(F)==proj(FC)
        assert size(proj(E)&proj(F),p)==kappa(E,F,U,p,m)
        held+=1

# Verify (7) by directly enumerating its image over finite cyclic O/p^j.
graphs=0
for p,depth in ((2,2),(2,3),(3,1),(3,2),(5,1),(7,1)):
    m=p**depth
    for _ in range(18):
        valuations=[rng.randrange(depth+1) for _ in range(6)]
        cuts=[{p**v*k%m for k in range(m)} for v in valuations]
        K={(x+y)%m for x in cuts[4] for y in cuts[5]}
        for J in ((0,),(1,),(0,1)):
            inputs=sum(([cuts[2*i],cuts[2*i+1]] for i in J),[])
            image={tuple((v[2*k]-v[2*k+1])%m for k in range(len(J)))+
                         ((sum(v[::2])+z)%m,) for v in product(*inputs) for z in K}
            proj={v[:-1] for v in image}
            vert={v[-1] for v in image if not any(v[:-1])}
            active={0}
            for i in J:
                active={(x+y)%m for x in active for y in cuts[2*i]&cuts[2*i+1]}
            assert vert=={(x+y)%m for x in active for y in K}
            assert len(image)==len(vert)*len(proj)
            nprod=1
            for i in J: nprod*=len({(a-b)%m for a in cuts[2*i] for b in cuts[2*i+1]})
            assert len(proj)==nprod
            graphs+=1

print(f"{signs} exact affine name checks; {clips} directed soft-clipping checks")
print(f"{held} common-grade denominator controls; {graphs} graph-query image and explicit horizontal controls")
print(f"{shared} one-denominator identities ({pos} positive, {neg} negative); {directed} directed enclosures")
print("Signed spectral values not evaluated; no native W common class inferred.")
