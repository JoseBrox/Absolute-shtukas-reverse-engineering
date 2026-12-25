from fractions import Fraction as Q
from itertools import product

s0=Q(1)
eps=s0/48000000
r=eps/4
Delta=eps*1000
a0=Q(43,100)
u0=Q(67,100)
t0=Q(97,100)-Delta/2
assert Q(7,44)>Q(39,100)**2   # pi<22/7 implies phi(0)>.39
assert Q(1,2)+Q(39,100)*(Q(9,10)-Q(9,10)**3/6)>Q(4,5)
assert Q(19,20)-Delta/2-9*r>Q(9,10)
assert r/24+Q(23,60)*3*r/2==Q(37,60)*r<2*r*Q(17,30)
assert Q(17,30)*3*r/2-r/24==Q(97,120)*r
assert 3*r/2+r/24==Q(37,24)*r<9*r/5
radius_min=Q(97,46)*r
assert (Q(97,120)*r)/Q(23,60)==radius_min
assert radius_min>2*r+r/128
assert 9*r<7*eps

def endpoints(ids,a,u,t,th):
    tau=-r+th
    return (min(a[i] for i in ids)-tau,max(a[i] for i in ids)+tau,
            min(u[i] for i in ids)-tau,max(u[i] for i in ids)+tau,
            min(t[i] for i in ids)-tau,max(t[i] for i in ids)+tau)

guards={1:0,2:0}
centers=product((Q(43,100),Q(44,100)),(Q(66,100),Q(68,100)),(Q(96,100),Q(98,100)))
for (a0,u0,tm),case,th in product(centers,(1,2),(-r/256,0,r/256)):
    t0=tm-Delta/2
    xc=(a0-3*r,a0-2*r); pc=(u0+4*r,u0+5*r); wc=(t0+10*r,t0+11*r)
    zm=(u0-r/4,u0+r/4); zt=(t0-r/4,t0+r/4)
    ae=(a0-r/8,a0,a0+r/8)
    if case==1:
        points=[(ul,ur,t0-3*r/2,t0+3*r/2) for ul,ur in product((u0-2*r,u0+2*r),repeat=2)]
    else:
        points=[(u0-3*r/2,u0+3*r/2,tl,tr)
                for tl,tr in product((t0-9*r,t0-radius_min),(t0+radius_min,t0+9*r))]
    for ul,ur,tl,tr in points:
        ue=(ul,u0,ur); te=(tl,t0,tr)
        for ids in ((0,),(1,),(2,),(0,1),(1,2),(0,2),(0,1,2)):
            a,b,c,d,e,f=endpoints(ids,ae,ue,te,th)
            assert b<a and max(a,b)<min(c,d) and max(c,d)<min(e,f)
            assert xc[1]<min(a,b) and pc[0]>d and wc[0]>f
        # The independent exact old \theta brackets and both actual former selectors.
        a,b,c,d,e,f=endpoints((0,1),ae,ue,te,th)
        assert f<zt[0]
        if case==1: assert f<e
        else: assert e<f and d<c and d<zm[0]
        a,b,c,d,e,f=endpoints((1,2),ae,ue,te,th)
        assert zt[1]<min(e,f)
        if case==1: assert f<e
        else:
            assert e<f and d<c and zm[1]<min(c,d)
            assert b<zm[0] and zm[1]<min(e,f)
        a,b,c,d,e,f=endpoints((0,1,2),ae,ue,te,th)
        assert e<zt[0]<zt[1]<f
        if case==2: assert c<zm[0]<zm[1]<d
        assert endpoints((0,2),ae,ue,te,th)[4:]==(e,f)
        if case==2: assert endpoints((0,2),ae,ue,te,th)[2:4]==(c,d)
        guards[case]+=1

# Independent formal coefficients x,p,w,zm,zP,zR (z_t=zP+zR).
def lin(*vals): return tuple(vals)
def add(*v): return tuple(sum(t) for t in zip(*v))
def mul(c,v): return tuple(c*t for t in v)
I=tuple(tuple(int(i==j) for j in range(6)) for i in range(6))
x,p,w,m,P,R=I
T=add(P,R)
Z=(0,)*6
pic=(
  (mul(-3,x),Z,mul(6,x),add(mul(3,m),p),mul(-2,x),add(mul(3,T),w)),
  (add(mul(-3,x),mul(3,P)),add(mul(-2,m),mul(-1,R)),
   add(mul(6,x),mul(3,m),mul(-6,P)),p,add(mul(-2,x),mul(-1,m),mul(3,P),R),w))
def synth(M):
    A,B,C,D,E,F=M
    return tuple(add(*v) for v in ((A,B,C,E),(mul(2,A),C,D),(C,mul(3,E),F)))
target=(x,add(mul(3,m),p),add(mul(3,T),w))
assert all(synth(M)==target for M in pic)
assert all(tuple(z%3 for z in v)==tuple(z%3 for z in w0)
           for v,w0 in zip(synth((Z,Z,Z,p,x,w)),target))

# First digit and paid layer behavior on a primitive one-coordinate grade.
depths=0
for p0,h in product((2,3,5,7,11),range(1,7)):
    n=p0**h
    assert (3%n==0)==(p0==3 and h==1)
    if p0==3:
        if h>1:
            assert p0**(h-1)==n//3
            assert len({3*z%n for z in range(n)})==n//3
    else:
        assert len({3*z%n for z in range(n)})==n
    depths+=1
print(f"{guards[1]} occupied-terminal-pair endpoint corners; {guards[2]} simultaneous-hole endpoint corners")
print("2 literal six-column syntheses and first-3 whole-family source verified")
print(f"{depths} primitive paid/unit depth controls")
print("No native mixed rank or finite W realization inferred.")
