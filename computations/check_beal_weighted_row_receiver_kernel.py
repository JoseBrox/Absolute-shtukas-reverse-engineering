#!/usr/bin/env python3
"""Exact arithmetic of the source short flag at U=9 and its weighted-row links."""
from fractions import Fraction as F
from itertools import product

z=(0,0)
one=(1,0)


def pairadd(a,b,m):
    return tuple((u+v)%m for u,v in zip(a,b))


def pairneg(a,m):
    return tuple(-u%m for u in a)


def pairmul(a,b,m):
    x,y=a
    u,v=b
    return ((x*u-y*v)%m,(x*v+y*u-y*v)%m)


def pairs(m):
    return list(product(range(m),repeat=2))


def pairinv(a,m):
    return next(b for b in pairs(m) if pairmul(a,b,m)==one)


def scal(k,a,m):
    return tuple(k*x%m for x in a)


def frob(a,m):
    x,y=a
    return ((x-y)%m,(-y)%m)


def line(g,m):
    return {tuple(pairmul(a,x,m) for x in g) for a in pairs(m)}


def diff(a,b,m):
    return pairadd(a,pairneg(b,m),m)


def slope_unit(m):
    # -1/(zeta-9*zeta^2)=-1/(9+10*zeta).
    return pairneg(pairinv((9%m,10%m),m),m)


def polynomial_add(a,b):
    out=[0]*max(len(a),len(b))
    for i,x in enumerate(a): out[i]+=x
    for i,x in enumerate(b): out[i]+=x
    return out


def polynomial_mult(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return out


def rem(a,b):
    out=list(a)
    while len(out)>=len(b):
        t=out[-1]
        i=len(out)-len(b)
        for j,x in enumerate(b):
            out[i+j]-=t*x
        out.pop()
    return out+[0]*(len(b)-1-len(out))


def det(A):
    if not A: return 1
    return sum((-1)**j*x*det([r[:j]+r[j+1:] for r in A[1:]])
               for j,x in enumerate(A[0]) if x)


U=9
r=F(U**3-1,U**3+1)
A,B,C=-729,364**2,-365**2
assert A==B+C and r*r==F(-B,C) and (1+r)/(1-r)==U**3
assert B%16==0 and B%32!=0 and abs(A)<=min(abs(B),abs(C))

# True unramified unit and Frobenius, plus adversarial all units with its residue.
m=4
actual_u=slope_unit(m)
assert actual_u in {(1,0),(1,2),(3,0),(3,2)}
ladder=0
for u0,u1 in product([(1,0),(1,2),(3,0),(3,2)],repeat=2):
    t=(2,0)
    for h in (1,2,4):  # a=X^h, tau=h/4.
        if h==1: b0= scal(2, diff(scal(4,u0,m),pairmul(scal(2,u0,m),t,m),m),m)
        if h==2: b0= diff(scal(4,u0,m),pairmul(scal(2,u0,m),t,m),m)
        if h==4: b0= pairmul(scal(2,u0,m),diff(one,t,m),m)
        g0=(pairneg(b0,m),one)
        if h<=2: g1=(pairneg(scal(8//(2**h),u1,m),m),one)
        else: g1=(one,pairneg(scal(2,pairinv(u1,m),m),m))
        same=len(line(g0,m)&line(g1,m))
        assert m*m//same=={1:1,2:4,4:16}[h]
        ladder+=1

# Order-two upper link: verify the wedge is a unit even with first-order terms.
def jetmul(a,b,m):
    u,v=a
    s,t=b
    return (pairmul(u,s,m),pairadd(pairmul(u,t,m),pairmul(v,s,m),m))

jet_checks=0
for r0 in (1,2):
    m=2**r0
    for u0,u1 in product([a for a in pairs(m) if a[0]%2==1 and a[1]%2==0],repeat=2):
        inv1=pairinv(u1,m)
        B0=(scal(-2,u0,m),scal(-8,u0,m))  # 2u0*(1-(2+4eta)).
        A1=(scal(2,inv1,m),scal(4,inv1,m))
        determinant=diff(jetmul(B0,A1,m)[0],one,m)
        assert pairmul(determinant,pairinv(determinant,m),m)==one
        jet_checks+=1

# High deletion link in the actual three-slot example, O/8.
m=8
u0=slope_unit(m)
u1=frob(u0,m)
u2=frob(u1,m)
assert u0==u2
g01=(scal(52,u0,m),(2,0))  # -2*B0(2)=52u0.
g11=((4,0),scal(-8,pairinv(u1,m),m))
g2=(one,scal(-32,pairinv(u2,m),m))
image01={tuple(pairadd(pairmul(q,x,m),pairmul(s,y,m),m)
                 for x,y in zip(g01,g11)) for q,s in product(pairs(m),repeat=2)}
assert image01=={(a,b) for a,b in product(pairs(m),repeat=2)
                if all(x%4==0 for x in a) and all(y%2==0 for y in b)}
assert len(image01)//len(image01 & line(g2,m))==16  # O/4.

# Middle link: represent O[x1], x1^2=2, as pairs with O entries.
# The quotient by 4(x1-2) also contains 8O[x1], since
# (x1-2)(x1+2)=-2. Work exactly modulo 8 first.
def rootmul(a,b,m):
    u,v=a
    s,t=b
    return (pairadd(pairmul(u,s,m),scal(2,pairmul(v,t,m),m),m),
            pairadd(pairmul(u,t,m),pairmul(v,s,m),m))


elements=list(product(pairs(m),repeat=2))
cut={rootmul((((-8)%m,0),(4,0)),a,m) for a in elements}
conductor={rootmul((((-2)%m,0),one),a,m) for a in elements}
assert cut<=conductor
assert len(conductor)//len(cut)==256   # O[x1]/4, rank 2 over O.
assert (scal(4,diff(scal(2,pairinv(u1,m),m),scal(32,pairinv(u2,m),m),m),m),z) in cut
assert len({rootmul((((-2)%m,0),one),a,m) for a in elements})==len(conductor)

# Direct quotient: f0^2 acting on the monic cubic quotient by f1*f2.
f0=[-2,0,0,0,1]
f1=[-2,0,1]
f2=[-2,1]
q=polynomial_mult(f1,f2)
H=polynomial_mult(f0,f0)
assert rem(H,q)==[-188,0,96]  # 4+96 f1.
assert rem(polynomial_mult(H,f1),q)==[-392,0,196]
cols=[rem([0]*i+H,q) for i in range(3)]
assert all(x%4==0 for col in cols for x in col)
scaled=[list(v) for v in zip(*[[x//4 for x in col] for col in cols])]
assert det(scaled)%2==1
print(f"{ladder} pair ladder cases; {jet_checks} order-two determinant controls; "
      "4096 high and 4096 middle link evaluations; direct Smith (4,4,4)")
