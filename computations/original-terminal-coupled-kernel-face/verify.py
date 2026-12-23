#!/usr/bin/env python3
"""BM exact AV constants, native same-terminal kernel and inherited Gram controls."""
from fractions import Fraction as Q
from itertools import product

b=Q(1,48000)
eps=b/1000
beta=Q(9,10**13)
width=min(b/25,2*eps)
theta=width/4
assert width==b/500 and theta< Q(1,256)
# Original AV seed margins (Mills numerical rational bounds).
assert Q(4,17*3*3**8)>Q(119,10**7)
assert Q(1,2**23*12)<Q(1,10**8)
assert Q(1,2**50*20)<Q(1,10**15)
assert (Q(119,10**7)-Q(1,10**8))**2/69-Q(1,2**50*20)>beta
# W terminal t_m in (.96,.98), earlier center in (.43,.44).
B0,B1=Q(96,100)+b/50,Q(98,100)+b/50
U0,U1=Q(43,100)+eps,Q(44,100)+eps
assert Q(1,2)<B0-U1<B1-U0<Q(3,5)
assert Q(2,3)<(B0+U0)/2<(B1+U1)/2<Q(3,4)
lamlo=Q(1,30)
lamhi=Q(6,35)
mulo=Q(49,50)
assert 1-lamhi**2>mulo**2
assert (lamhi+Q(3,4))/mulo<1
assert (6*lamhi-Q(2,3))/mulo<1
assert 2*Q(22,7)*3<36
assert lamlo/Q(6)>Q(1,200)
assert Q(15)-Q(7,2)+2*theta<16
assert (beta*theta/16)*(theta/2)/200>=beta*width**2/256000
assert 2*eps<Q(9,200)*b and (b/100+b/50)<Q(9,200)*b
print("exact marked AV source/receiver separation, independent-sort seed constants and relay margins passed")

R=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
def add(x,y): return tuple(a+b for a,b in zip(x,y))
def sc(k,x): return tuple(k*a for a in x)
def dot(x): return sum(a*a for a in x)
def flat(x): return sum(x,())
def plus(x,y): return tuple(add(a,b) for a,b in zip(x,y))
def mul(k,x): return tuple(sc(k,a) for a in x)
def out(v):
    return tuple(tuple(sum(R[k][i]*v[k][j] for k in range(6))
                 for j in range(len(v[0]))) for i in range(3))
def vp(x,p):
    x=abs(x)
    if not x:return 10000
    v=0
    while x%p==0:x//=p;v+=1
    return v

cases=0
vis=0
for k,m in product(range(-8,9),repeat=2):
    # Finite native marked block, H=U1⊕U3 in original grade coordinates.
    # B_T is the U2 graph over actual grade e3. J retains U3 grade e2.
    u=(k,m,1)
    z=sc(-1,u)+u
    zero=(0,)*6
    p0=sc(-1,u)+(k,0,0)
    p1=sc(-1,u)+(k,m,0)
    j=add(p1,sc(-1,p0))
    def C(p): return sc(-3,p),add(z,sc(-1,p)),sc(6,p),zero,sc(-2,p),sc(3,z)
    D=zero,zero,zero,zero,z,zero
    C0,C1=C(p0),C(p1)
    K0,K1=plus(C0,mul(-1,D)),plus(C1,mul(-1,D))
    H=sc(-3,j),sc(-1,j),sc(6,j),zero,sc(-2,j),zero
    assert out(C0)==out(C1)==out(D)==(z,zero,sc(3,z))
    assert plus(K1,mul(-1,K0))==H and out(H)==(zero,zero,zero)
    assert (K0[1][-2],K0[-1],K1[1][-2],K1[-1])==(m,sc(3,z),0,sc(3,z))
    assert (H[1][-2],H[0][-2],H[-1])==(-m,-3*m,zero)
    assert K0[1][-1]==K1[1][-1]==1 and H[1][-1]==0
    vz=dot(z)
    q0,q1=dot(flat(C0)),dot(flat(C1))
    assert q0==48*dot(p0)+10*vz and q1-q0==48*m*m
    assert 10*vz<=q0<=q1<=58*vz and dot(flat(D))==vz
    # Ratio of the two absolute-excess path volume exponentials is q1/q0.
    extra=Q(q1,q0)
    singular_sq=Q(m*m,vz)
    assert 1+Q(24,29)*singular_sq<=extra<=1+Q(24,5)*singular_sq
    spill_sq=dot(add(z,(0,0,0,0,0,-1)))
    assert spill_sq+1==vz
    if m: assert extra>=1+Q(24,29*(1+spill_sq))
    if m%3: assert extra>1
    for p,h in product((2,3,7),range(1,5)):
        l=max(h-vp(m,p),0)
        paid=max(h-vp(3*m,p),0)
        assert paid==max(h-(p==3)-vp(m,p),0)
        if p==3 and h==1: assert paid==0 and l==(m%3!=0)
        if p==3 and h==2: assert paid==(m%3!=0)
        vis+=1
    cases+=1
print(f"{cases} exact native terminal-face/Gram controls and {vis} raw/paid depth controls passed")

detcases=0
for a,b0,c,d0 in product(range(-2,3),repeat=4):
    # Two-coordinate ordinary graph control: Jg=A and g*g=I+2 A^t A.
    d=a*d0-b0*c
    if not d:continue
    tr=a*a+b0*b0+c*c+d0*d0
    det_metric=(2+2*(a*a+c*c))*(2+2*(b0*b0+d0*d0))-4*(a*b0+c*d0)**2
    assert det_metric>0
    actual_det=Q(d*d,det_metric)
    kappa2upper=2+2*tr
    assert actual_det>=Q(1,(1+kappa2upper)**2)
    if d%3: assert abs(d)>=1
    detcases+=1
print(f"{detcases} exact integral graph determinant/conditional singular-lower controls passed")
