from fractions import Fraction as Q
from itertools import product
from math import gcd

sigma=Q(1)
eps=sigma/48000000
r=eps/4
Delta=eps*1000
assert (Q(1,3)*2 + Q(23,60)*7)*r == Q(67,20)*r < Q(17,30)*6*r
assert Q(7,44)>Q(39,100)**2   # pi<22/7 implies phi(0)>.39
assert Q(1,2)+Q(39,100)*(Q(9,10)-Q(9,10)**3/6)>Q(4,5)
assert Q(19,20)-Delta/2-7*r>Q(9,10)
assert (Q(2,21)+Q(23,60))/Q(17,30)==Q(201,238)
assert Q(201,238)*Q(7,4)==Q(1407,952)
assert Q(2,5)*max(2*r,6*r,Delta/2+7*r)/sigma < Q(1,48000)

def controls(ids,a,u,t,th):
    tau=-r+th
    return (min(a[i] for i in ids)-tau,max(a[i] for i in ids)+tau,
            min(u[i] for i in ids)-tau,max(u[i] for i in ids)+tau,
            min(t[i] for i in ids)-tau,max(t[i] for i in ids)+tau)

corners=local=0
for a0,uc,tm in product((Q(43,100),Q(44,100)),(Q(66,100),Q(68,100)),(Q(96,100),Q(98,100))):
    t0=tm-Delta/2
    a=tuple(a0+(i-4)*r/2 for i in range(9))
    t=tuple(t0+(i-4)*7*r/4 for i in range(9))
    for slopes,th in product(product((Q(1,5),Q(201,238)),repeat=8),(-r/256,0,r/256)):
        u=[None]*9
        u[4]=uc
        for i in range(4,8): u[i+1]=u[i]+slopes[i]*(t[i+1]-t[i])
        for i in range(3,-1,-1): u[i]=u[i+1]-slopes[i]*(t[i+1]-t[i])
        assert all(abs(q-uc)<6*r for q in u)
        for i in range(8):
            A,B,C,D,E,F=controls((i,i+1),a,u,t,th)
            assert A>B and C>D and E>F
            assert max(A,B)<min(C,D) and max(C,D)<min(E,F)
            local+=1
        A,B,C,D,E,F=controls(range(9),a,u,t,th)
        assert controls((0,8),a,u,t,th)==(A,B,C,D,E,F)
        assert A<B and C<D and E<F
        assert B-A==2*r+2*th and D-C>=Q(4,5)*r+2*th and F-E==12*r+2*th
        for lo,hi in ((A,B),(C,D),(E,F)):
            mid=(lo+hi)/2
            assert lo<mid-r/4<mid+r/4<hi
        assert a0-3*r<A and D<uc+7*r and F<t0+8*r
        corners+=1

# Free coordinates for all split amplitude parts test the literal synthesis.
dim=9
I=tuple(tuple(int(i==j) for j in range(dim)) for i in range(dim))
x,xP,m0,m1,v0,v1,vP,p,w=I
Z=(0,)*dim
def add(*v): return tuple(sum(t) for t in zip(*v))
def m(c,v): return tuple(c*t for t in v)
def synth(C):
    a,b,c,d,e,f=C
    return add(a,b,c,e),add(m(2,a),c,d),add(c,m(3,e),f)
XA=(m(-3,xP),add(x,m(-1,xP)),m(6,xP),Z,m(-2,xP),Z)
MA=(Z,m(-2,m0),m(3,m0),m(3,m1),m(-1,m0),Z)
TA=(m(3,vP),add(vP,m(-1,v0)),m(-6,vP),Z,add(v0,m(2,vP)),m(3,v1))
LA=(Z,Z,Z,p,Z,w)
assert synth(XA)==(x,Z,Z)
assert synth(MA)==(Z,m(3,add(m0,m1)),Z)
assert synth(TA)==(Z,Z,m(3,add(v0,v1)))
assert synth(LA)==(Z,p,w)
assert synth(tuple(add(*i) for i in zip(XA,MA,TA,LA)))==(x,add(p,m(3,m0),m(3,m1)),add(w,m(3,v0),m(3,v1)))

# (4) and the tied head carry: only H-labelled coefficients occur here.
Ca,rhoE,drift,y1,Hz0,Hzt,*_=I
W=add(Ca,m(3,rhoE),m(3,drift))
Y2=Ca                              # H A_a=H D_a=0
assert add(W,m(2,Y2),m(-3,y1))==m(3,add(Ca,rhoE,drift,m(-1,y1)))
assert add(m(3,Hzt),m(-3,add(Hz0,Hzt)))==m(-3,Hz0)

depths=0
for prime,h in product((2,3,5,7,11),range(1,7)):
    n=prime**h
    j=h-(prime==3)
    assert n//gcd(3,n)==prime**j
    if n<=4096: assert len({3*z%n for z in range(n)})==prime**j
    assert (3%n==0)==(prime==3 and h==1)
    if prime==3 and h>1:
        assert len({(3*z*prime**(h-2))%n for z in range(prime)})==prime
    depths+=1
print(f"{corners} exact genuine-cube/path endpoint corners; {local} adjacent overlap guards")
print("Literal original six-column lifts, ambient paid row and retained head cancellation verified")
print(f"{depths} primitive paid-layer and unit-depth controls")
print("No finite control asserts a physical W realization or evaluates a native mixed rank.")
