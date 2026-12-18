#!/usr/bin/env python3
from itertools import product
from sympy import Matrix, Poly, ZZ, symbols
from sympy.matrices.normalforms import smith_normal_form

x,t = symbols("x t")
def A(m,g):
    c,i=g
    return c,m*i
def V(n,g):
    c,i=g
    return (n*c,i//n) if c and i%n==0 else (0,0)
for i,m,n in product(range(1,65),(2,4,8),(3,9,27)):
    g=1,i
    assert A(m,A(n,g))==A(n,A(m,g))==A(m*n,g)
    assert V(n,A(m,g))==((0,0) if i%n else A(m,V(n,g)))
    assert V(m,A(n,g))==((0,0) if i%m else A(n,V(m,g)))
    assert V(m,A(m,g))==(m,i)
    assert V(n,A(n,g))==(n,i)

for m,n,w in product((2,4,8),(3,9,27),range(1,12)):
    assert sorted(w*(a+m*b) for a in range(m) for b in range(n))==list(range(0,w*m*n,w))
    assert sorted(w*(a+n*b) for a in range(n) for b in range(m))==list(range(0,w*m*n,w))

for s in range(19):
    modulus=2**(s+1)
    f=1 if s==0 else 2**max(1,s-1)
    assert pow(3,f,modulus)==1
    assert f==1 or pow(3,f//2,modulus)!=1
    assert (3**f-1)%modulus==0

def vp(a,p):
    assert a
    a=abs(int(a))
    v=0
    while a%p==0:
        a//=p
        v+=1
    return v
def root_mod(p,n,b,initial,depth):
    y=initial
    mod=p
    for i in range(1,depth):
        nxt=mod*p
        cand=[y+j*mod for j in range(p) if (pow(y+j*mod,n,nxt)-b)%nxt==0]
        assert len(cand)==1
        y=cand[0]
        mod=nxt
    return y
for s in range(1,12):
    mod=2**16
    a=root_mod(2,3**s,3,1,16)
    b=root_mod(2,3**(s-1),3,1,16)
    assert pow(a,3,mod)==b
    assert [vp(a-1,2),vp(a+1,2),vp(b-a,2)]==[1,2,3]
    delta=b-a
    M=Matrix([[delta**2,0],[-2*delta,delta**2]])
    D=smith_normal_form(M,domain=ZZ)
    assert [vp(D[i,i],2) for i in range(2)]==[4,8]

for h in range(1,5):
    d=3**(h-1)
    p=Poly(t**(3*d)-3,t)
    u=Poly(t**d-3,t)
    R=(p**2).rem(u**2)
    assert R==576+1296*u
    assert [vp(smith_normal_form(Matrix([[576,0],[1296,576]]),domain=ZZ)[i,i],2)
            for i in range(2)]==[4,8]
    for c in range(4):
        e_squared_coefficient=2**c
        assert (e_squared_coefficient%2==1)==(c==0)

for p,r,s in product((2,3),(2,3),range(7)):
    if p==r:
        continue
    m=p**12
    b=pow(r,1-p,m)
    c=root_mod(p,r**s,b,1,12)
    new=root_mod(p,r**(s+1),b,1,12)
    assert pow(new,r,m)==c and pow(c,r**s,m)==b
    for j in range(m%41+3):
        lhs=(pow(c*pow(j,p,m),r**s,m)-r)%m
        rhs=b*(pow(pow(j,r**s,m),p,m)-pow(r,p,m))%m
        assert lhs==rhs and c*pow(j,p,p)%p==pow(j,p,p)

# A literal full-coefficient Frobenius lift is already impossible on source torsion marks:
# i^2=-1, Norm(±i+1)=2; zeta^2+zeta+1=0, Norm(zeta^j−1)=3 for j=1,2.
for img in (x,-x):
    assert Poly((img+1)*(img.subs(x,-x)+1),x).rem(Poly(x*x+1,x))==Poly(2,x)
for j in (1,2):
    assert Poly((x**j-1)*(x**(3-j)-1),x).rem(Poly(x*x+x+1,x))==Poly(3,x)
print("576 cross-ghost controls; 99 cyclotomic endpoints; 19 residue orders; 11 collided root pairs; 4 full CRT controls; 14 foreign carry lifts; exact i/zeta norms")
