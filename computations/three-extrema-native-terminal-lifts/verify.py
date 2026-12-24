#!/usr/bin/env python3
"""BQ exact extrema/score margins, fresh three-pair repair, and named middle controls."""
from fractions import Fraction as Q
from itertools import product

b=Q(1,48000)
d=b
mu=Q(9,10**13)/256000*(b/500)**2
s=mu/100
zeta=s/100
assert (Q(1,3)-2*b)/(Q(5,2)+2*b)>Q(1,8)
assert (Q(1,3)+2*b)/(Q(47,20)-2*b)<Q(1,6)
assert (Q(2,3)-2*b)/(Q(5,2)+2*b)>Q(1,4)
assert (Q(2,3)+2*b)/(Q(47,20)-2*b)<Q(1,3)
assert 2*d/5*Q(32,100) > d/6*Q(68,100)
assert 2*d/5*Q(35,100) < d/4*Q(65,100)
assert Q(8,45)*d < d/5
assert d/5*Q(1,8)-d/100*Q(1,3)==13*d/600
assert 13*d/600 > zeta/3+d/500
assert d/12-d/50>5*s/4 and 3*s-zeta/3>5*s/4
assert 18*s*Q(2,5)<mu
assert Q(1,4)<Q(96,100)-Q(69,100)<Q(98,100)+b/50-Q(66,100)<Q(1,3)
assert Q(4,5)<(Q(96,100)+Q(66,100))/2
assert (Q(98,100)+b/50+Q(69,100))/2<Q(7,8)
assert 1-Q(2,21)**2>Q(99,100)**2
assert (Q(2,21)+Q(7,8))/Q(99,100)<1
assert Q(1,60)/6>Q(1,400)
assert Q(1,16)/2/400/16>Q(1,256000)
print("exact distinct-extrema true score, AV middle-band and primitive-trim margins passed")

R=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
def vec(x):
    return tuple(sum(c[j]*v for v,c in zip(x,R)) for j in range(3))
def modv(x,m):
    return tuple(v%m for v in x)
def allowed(a,u,t,x,tau=1):
    return (x+a>=tau,-x-a>=tau,x+u>=tau,-x-u>=tau,x+t>=tau,-x-t>=tau)
def common(domains):
    return tuple(all(d[i] for d in domains) for i in range(6))
def images(space,mod):
    return {modv(vec(x),mod) for x in product(*(range(mod) if ok else (0,) for ok in space))}
# Thin finite grade controls: named domains are true threshold domains in this
# finite test. This is not a continuous Gaussian or a cryptographic model.
meshes=0
for mod in (2,3,4,9):
    for x in range(-34,1):
        for a,b0,c in product(range(2),repeat=3):
            reads=((8+a,20,30+c),(12,19+b0,31),(10,22,32),
                   (11,21,29),(8,20,33-c))
            domains=[allowed(*r,x) for r in reads]
            pairs=[]
            for j in range(3):
                lo=min(range(len(reads)),key=lambda i:reads[i][j])
                hi=max(range(len(reads)),key=lambda i:reads[i][j])
                pairs.append(images(common((domains[lo],domains[hi])),mod))
            assert set.intersection(*pairs)==images(common(domains),mod)
            meshes+=1
# Exact example where fresh separate pair solutions require a nonzero δ:
# active x=-10, terminal pair both a=8, earlier pair a=8 and12.
for m in (3,9,27):
    tau=m//3
    ET=(0,tau,0,0,0,0)
    EA=(0,0,0,0,tau,0)
    assert modv(vec(ET),m)==modv(vec(EA),m)==(tau,0,0)
    assert 0<tau<m and 3*tau%m==0
    assert allowed(8,20,30,-10)[1] and not allowed(12,21,31,-10)[1]
    assert allowed(8,20,30,-10)[4] and allowed(12,21,31,-10)[4]
print(f"{meshes} exact three-separate-pair finite threshold controls and 3 nonzero torsion repairs passed")

def add(x,y):return tuple(a+b for a,b in zip(x,y))
def sc(k,x):return tuple(k*a for a in x)
def out(v):
    return tuple(tuple(sum(R[k][i]*v[k][j] for k in range(6))
                 for j in range(len(v[0]))) for i in range(3))
fixtures=0
depths=0
for k,l,z0,w0 in product(range(-2,3),repeat=4):
    # Terminal U2 graph in original U1⊕U3 counting. The changed middle cut
    # gains original U3 coordinate 1 (zero-indexed); the terminal remains late.
    u=(k*z0,l*z0,z0)
    z=sc(-1,u)+u
    zero=(0,)*6
    w=(0,0,-w0,0,0,w0)
    p0=sc(-1,u)+(u[0],0,0)
    p1=sc(-1,u)+(u[0],u[1],0)
    r0,r1=add(z,sc(-1,p0)),add(z,sc(-1,p1))
    d=add(p1,sc(-1,p0))
    def L(p,r):
        return zero,sc(2,r),sc(3,p),sc(3,r),sc(-1,p),w
    t=(sc(2,z),sc(3,z),w)
    assert out(L(p0,r0))==out(L(p1,r1))==t
    hybrid=(zero,sc(2,r0),sc(3,p0),sc(3,r1),sc(-1,p0),w)
    assert out(hybrid)==(t[0],add(t[1],sc(-3,d)),t[2])
    assert add(L(p1,r1)[4],sc(-1,L(p0,r0)[4]))==sc(-1,d)
    assert out(L(p0,r0))[1][-2]==3*d[-2]
    for p,h in product((2,3,7),range(1,4)):
        mod=p**h
        assert (tuple((a-b)%mod for a,b in zip(out(hybrid)[1],t[1]))==(0,)*6)==(3*d[-2]%mod==0)
        if p==3 and h==1: assert (3*d[-2])%mod==0
        if p==3 and h==2: assert (3*d[-2])%mod!=0 or d[-2]%3==0
        depths+=1
    fixtures+=1
print(f"{fixtures} exact rank-two original marked lift/hybrid and {depths} ordinary/fresh digit controls passed")
