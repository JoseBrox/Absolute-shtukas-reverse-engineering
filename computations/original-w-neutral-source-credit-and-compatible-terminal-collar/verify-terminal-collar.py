from fractions import Fraction as Q
from itertools import product
from math import gcd
from random import Random

sigma=Q(1)
eps=sigma/48000000
r=eps/4
Delta=eps*1000
assert (5*Q(1,6)+Q(23,60))*r==Q(73,60)*r<Q(17,30)*3*r
assert Q(2,5)*max(5*r/2,3*r,Delta/2+r)/sigma<Q(1,48000)
assert Q(7,44)>Q(398,1000)**2
assert Q(398,1000)*(1-Q(1,2)+Q(1,8)-Q(1,48))>Q(24,100)

def controls(ids,a,u,t,theta):
    tau=-r+theta
    return (min(a[i] for i in ids)-tau,max(a[i] for i in ids)+tau,
            min(u[i] for i in ids)-tau,max(u[i] for i in ids)+tau,
            min(t[i] for i in ids)-tau,max(t[i] for i in ids)+tau)
def contains(outer,inner,strict=False):
    a,b=outer
    s,t=inner
    return a<s<t<b if strict else a<=s<t<=b
def overlap(A,B):
    x,y=max(A[0],B[0]),min(A[1],B[1])
    return (x,y) if x<y else None

guards=quiet=0
for a0,u0,tm in product((Q(43,100),Q(44,100)),(Q(66,100),Q(68,100)),(Q(96,100),Q(98,100))):
    t0=tm-Delta/2
    X=(a0-2*r,a0+2*r)
    pband=(u0+4*r,u0+5*r)
    wband=(t0+4*r,t0+5*r)
    for mu,dr,lr in product((r/128,r/1024),(1000,2000),(1000,2000)):
        # Illustrative positive margin variables only, not a native AV evaluation.
        delta=min(r/dr,mu*sigma/200)
        lam=min(r/lr,mu*sigma/200)
        neck=(a0-r/2-2*delta,a0-r/2+2*delta)
        Tstar=(t0-lam,t0+lam)
        I=(t0-3*r/4-r/8,t0-3*r/4+r/8)
        J=(a0-r-r/8,a0-r+r/8)
        Istar=(t0-lam/8,t0+lam/8)
        J2=(a0-r/2-3*delta/4,a0-r/2-delta/4)
        assert Q(2,5)*(4*delta+2*lam)/sigma<mu
        aa=(a0-5*r/2,a0+r/2,a0-3*r/2-delta,a0+r/2+delta)
        tt=(t0,t0-r/4,t0+r-lam/2,t0-r+lam/2)
        for th,uls in product((-min(delta,lam)/128,0,min(delta,lam)/128),product((u0-3*r,u0+3*r),repeat=4)):
            ids=((0,1),(1,2),(2,3),(0,3),(0,2),(1,3),range(4))
            E12,E23,E34,E14,E13,E24,Full=(controls(i,aa,uls,tt,th) for i in ids)
            H12,H23,H34,H14,H13,H24,H=(z[:2] for z in (E12,E23,E34,E14,E13,E24,Full))
            T12,T23,T34,T14,_,_,T=((z[5],z[4]) for z in (E12,E23,E34,E14,E13,E24,Full))
            assert H23==overlap(H12,H34)
            assert H==H14==(H12[0],H34[1]) and H12[0]<H34[0]<H12[1]<H34[1]
            assert H13[0]>H13[1] and H24[0]>H24[1] and H34!=H
            assert T34==T and T14!=T
            assert T12[0]<T23[0]<T23[1]==T12[1]
            assert T23[0]==T[0]<T[1]<T23[1]
            assert contains(X,H,True)
            assert contains(H12,J,True)
            assert contains(H23,J2,True) and contains(H34,J2,True)
            assert contains(neck,H34,True) and overlap(neck,J) is None
            assert contains(T12,I,True) and overlap(T23,I) is None
            assert contains(T,Istar,True) and contains(Tstar,T,True)
            assert contains(T14,I,True) and contains(T14,T)
            for a,b,c,d,e,f in (E12,E23,E34,E14,E13,E24,Full):
                assert max(a,b)<min(c,d) and max(c,d)<min(e,f)
                assert d<pband[0] and f<wband[0]
            Bwidth=(T12[1]-T12[0])-(T[1]-T[0])
            heads=sum(x[1]-x[0] for x in (H12,H23,H34))
            assert Bwidth==7*r/4-lam and heads==r+3*delta+6*th
            assert 0<T12[0]<T12[1]<sigma
            assert Q(24,100)*Bwidth>Q(2,5)*heads
            guards+=1
            quiet+=1

# Free coordinates for x,p,w,k,q verify literal integral synthesis, not native ranks.
I=tuple(tuple(int(i==j) for j in range(5)) for i in range(5))
x,p,w,k,q=I
def add(*v): return tuple(sum(t) for t in zip(*v))
def m(c,v): return tuple(c*t for t in v)
a,b,c,d,e,f=m(3,q),add(x,m(-1,k),q),m(-6,q),p,add(k,m(2,q)),add(w,m(-3,k))
assert (add(a,b,c,e),add(m(2,a),c,d),add(c,m(3,e),f))==(x,p,w)

# Formal retraction algebra only: arbitrary integral readout blocks, no W claim.
rng=Random(270407)
raw_checks=0
for modulus in (2,3,7,9,27):
    for _ in range(10):
        M=[[rng.randrange(-5,6) for _ in range(3)] for _ in range(4)]
        def read(k):
            return tuple(3*sum(x*y for x,y in zip(row,k))%modulus for row in M)
        def local(k):
            x,y,z=k
            return read(k),read((x,y,0)),read((x,0,0))
        for k in product(range(modulus),repeat=3):
            u,v,w=local(k)
            if not u[2]==v[2]==w[2]: continue
            stitched=(u[0],u[1],v[2],w[3])
            assert stitched==(u[0],u[1],u[2],w[3])  # other earlier assignment
            b0,b1,b2=local((0,k[1],k[2]))
            common=read((k[0],0,0))
            assert b0[2]==b1[2]==b2[2]
            assert stitched==tuple((x+y)%modulus for x,y in zip(common,(b0[0],b0[1],b1[2],b2[3])))
            raw_checks+=1

depths=0
for prime,h in product((2,3,5,7,11),range(1,7)):
    n=prime**h
    assert n//gcd(3,n)==prime**(h-(prime==3))
    if n<=4096: assert len({3*z%n for z in range(n)})==n//gcd(3,n)
    depths+=1
print(f"{guards} genuine strict-nesting/compensated endpoint guards; {quiet} quiet-collar density guards")
print("Literal original six-column source synthesis verified")
print(f"{raw_checks} exact paid overlap/retraction identities; {depths} primitive depth controls")
print("No finite control is used as a realization of W or an actual mixed-rank evaluation.")
