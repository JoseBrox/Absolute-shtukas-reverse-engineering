from fractions import Fraction as Q
from itertools import product
from math import gcd

sigma=Q(1)
eps=sigma/48000000
r=eps/4
Delta=1000*eps
assert (5*Q(1,6)+Q(23,60)*Q(3,2))*r < Q(17,30)*3*r
assert Q(2,5)*(Delta/2+3*r/2)/sigma < Q(1,48000)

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

covered=uncovered=0
# Rational corner controls uniformly on the original quantile brackets.
for a0,u0,tm in product((Q(43,100),Q(44,100)),(Q(66,100),Q(68,100)),(Q(96,100),Q(98,100))):
    t0=tm-Delta/2
    X=(a0-2*r,a0+2*r)
    pband=(u0+4*r,u0+5*r)
    wband=(t0+4*r,t0+5*r)
    for mu,dr,lr in product((r/128,r/1024),(64,128),(32,64)):
        # Illustrative positive margin parameters only; no native mu evaluated.
        delta=min(r/dr,mu*sigma/200)
        lam=min(r/lr,mu*sigma/200)
        neck=(a0-r/2-2*delta,a0-r/2+2*delta)
        Tstar=(t0-lam,t0+lam)
        I=(t0-r-r/8,t0-r+r/8)
        J=(a0-r-r/8,a0-r+r/8)
        Istar=(t0-lam/8,t0+lam/8)
        J2=(a0-r/2-3*delta/4,a0-r/2-delta/4)
        assert Q(2,5)*(4*delta+2*lam)/sigma<mu
        aa=(a0-5*r/2,a0+r/2,a0-3*r/2-delta,a0+r/2+delta)
        tt=(t0-r+lam/2,t0-r/2,t0+r/2,t0+r-lam/2)
        for th,uls in product((-min(delta,lam)/128,0,min(delta,lam)/128),((u0-3*r,)*4,(u0+3*r,)*4)):
            e12,e23,e34,e14=(controls(ids,aa,uls,tt,th) for ids in ((0,1),(1,2),(2,3),(0,3)))
            H12,H23,H34,H=(z[:2] for z in (e12,e23,e34,e14))
            assert H23==overlap(H12,H34)
            assert H==(H12[0],H34[1]) and H12[0]<H34[0]<H12[1]<H34[1]
            assert contains(X,H,True)
            assert contains(H12,J,True)
            assert contains(H23,J2,True) and contains(H34,J2,True)
            assert contains(neck,H34,True) and overlap(neck,J) is None
            T=[(z[5],z[4]) for z in (e12,e23,e34,e14)]
            assert contains(T[0],I,True)
            assert all(contains(z,Istar,True) for z in T)
            assert contains(Tstar,T[3],True)
            for i,j in ((0,2),(1,3)):
                a,b,*_=controls((i,j),aa,uls,tt,th)
                assert a>b
            for z in (e12,e23,e34,e14):
                a,b,c,d,e,f=z
                assert max(a,b)<min(c,d) and max(c,d)<min(e,f)
                assert d<pband[0] and f<wband[0]
            covered+=1
    aa=(a0-3*r/2,a0,a0+3*r/2)
    tt=(t0-3*r/2,t0,t0+3*r/2)
    for th,uls in product((-r/256,0,r/256),((u0-3*r,)*3,(u0+3*r,)*3)):
        for edge in ((0,1),(1,2),(0,2)):
            a,b,c,d,e,f=controls(edge,aa,uls,tt,th)
            assert max(a,b)<min(c,d) and max(c,d)<min(e,f)
            assert d<pband[0] and f<wband[0]
            if edge==(0,2):
                assert a<b and e<f and contains((a,b),(a0-r/4,a0+r/4),True)
                assert contains(X,(a,b),True)
            else:
                assert a>b and e>f
        uncovered+=1

# Free coordinates for x,p,w,k,q verify literal integral synthesis, not native ranks.
I=tuple(tuple(int(i==j) for j in range(5)) for i in range(5))
x,p,w,k,q=I
def add(*v): return tuple(sum(t) for t in zip(*v))
def m(c,v): return tuple(c*t for t in v)
a,b,c,d,e,f=m(3,q),add(x,m(-1,k),q),m(-6,q),p,add(k,m(2,q)),add(w,m(-3,k))
assert (add(a,b,c,e),add(m(2,a),c,d),add(c,m(3,e),f))==(x,p,w)

# Primitive payment count in an ordinary cyclic coordinate, all exact.
depths=0
for prime,h in product((2,3,5,7,11),range(1,7)):
    n=prime**h
    assert (3%n==0)==(prime==3 and h==1)
    assert n//gcd(3,n)==prime**(h-(prime==3))
    if n<=4096: assert len({3*z%n for z in range(n)})==n//gcd(3,n)
    if prime==3 and h>1:
        assert len({(3*z*prime**(h-2))%n for z in range(prime)})==3
    depths+=1
print(f"{covered} covered positive-T guards; {uncovered} uncovered sharp endpoint guards")
print("Literal original six-column source identity verified without division")
print(f"{depths} primitive paid layer/unit controls")
print("No finite control is used as a realization of W or a native mixed rank.")
