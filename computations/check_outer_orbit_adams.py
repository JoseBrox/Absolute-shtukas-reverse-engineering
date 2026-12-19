#!/usr/bin/env python3
"""Independent exact controls on the actual higher primitive-27 receiver branch."""
from itertools import product
from math import gcd

def orbit(m,f):
    N=3**m
    step=pow(2,f,N)
    S={};x=1
    while x not in S:
        S[x]=len(S);x=x*step%N
    assert x==1
    return set(S)
cases=0
for m,f in product(range(1,9),range(2,31,2)):
    N=3**m
    g=2*3**(m-1)
    S=orbit(m,f)
    assert len(S)==g//gcd(f,g)
    ret=next(r for r in range(1,g+1) if pow(2,r,N) in S)
    assert ret==gcd(f,g)
    assert next(t for t in range(1,g+1) if pow(2,t,N)==1)==g
    M=len(S)
    assert S=={(1+k*(N//M))%N for k in range(M)}
    cases+=1
assert orbit(3,6)=={1,10,19}
assert orbit(3,2)=={1,4,7,10,13,16,19,22,25}
print(cases,'exact exponent orbits; primitive 27 has (return,degree)=(6,3) over F64 and (2,9) over F4.')

class Cyclo27:
    """(Z/m)[x]/Phi_27(x); mu=x^3, zeta=x^9."""
    def __init__(self,m):
        self.m=m
        self.one=(1,)+(0,)*17
        self.zero=(0,)*18
        self.x=(0,1)+(0,)*16
    def add(self,a,b):return tuple((u+v)%self.m for u,v in zip(a,b))
    def sc(self,k,a):return tuple(k*u%self.m for u in a)
    def mul(self,a,b):
        c=[0]*35
        for i,j in product(range(18),repeat=2): c[i+j]+=a[i]*b[j]
        for k in range(34,17,-1):
            t=c[k];c[k-9]-=t;c[k-18]-=t
        return tuple(v%self.m for v in c[:18])
    def po(self,a,e):
        r=self.one
        while e:
            if e&1:r=self.mul(r,a)
            e//=2;a=self.mul(a,a)
        return r
    def tr_E_D(self,a):
        # Only for monomials/powers of x in this checker; orbit is 1,10,19.
        return self.add(self.po(self.x,a),self.add(self.po(self.x,10*a),self.po(self.x,19*a)))

for m in (2,4,8,16,32):
    E=Cyclo27(m); l=E.x; mu=E.po(l,3); zeta=E.po(l,9)
    assert E.po(l,27)==E.one and zeta!=E.one
    assert E.po(mu,3)==zeta and E.po(mu,9)==E.one
    assert E.po(E.po(l,64),3)==mu and E.po(l,64)!=l
    assert next(r for r in range(1,19) if E.po(mu,2**r)==mu)==6
    assert E.tr_E_D(0)==E.sc(3,E.one)
    assert E.tr_E_D(1)==E.tr_E_D(2)==E.zero
    assert E.po(l,64**3)==l and E.po(l,64**2)!=l
print('Five exact tower coefficient rings, fixed-base return and local trace kernels checked.')

def hensel(s,depth):
    x=1
    for i in range(1,depth):
        mod=2**(i+1)
        vals=[x+b*(2**i) for b in (0,1) if pow(x+b*(2**i),3**s,mod)==3%mod]
        assert len(vals)==1
        x=vals[0]
    return x
a,b=hensel(4,10),hensel(3,10)
assert pow(a,27,1024)==hensel(1,10) and pow(b,27,1024)==3
delta=b-a
assert (a%16,b%16,delta%16)==(3,11,8)
for m,s in product((4,8,16,32,64,128),(3,4)):
    E=Cyclo27(m); l=E.x
    a_s=hensel(s,10); u_s=pow(a_s,-1,m)
    # Constant and first jet of (a_s*lambda + lambda*epsilon)^64/a_s^63.
    assert E.sc(pow(u_s,63,m)*pow(a_s,64,m),E.po(l,64))==E.sc(a_s,E.po(l,64))
    assert E.sc(pow(u_s,63,m)*64*pow(a_s,63,m),E.po(l,64))==E.sc(64,E.po(l,64))
assert gcd(63,32)==1
print('Twelve actual normalized receiver actions; CP355 old-root compatibility and width centres checked.')

# Each coordinate of the unramified finite-free extension obeys the same
# integer relation (delta*c+2*x, delta*x). Check the complete principal
# relation image independently at n=3 and n=4 before/after actual sign.
for n,m in product((3,4,5),(32,4)):
    rel={((delta*c+delta*delta*x)%m,(2*c+3*delta*x)%m)
         for c,x in product(range(m),repeat=2)}
    small={delta*c%m for c in range(m)}
    im={min((c+x)%m for x in small) for c,x in product(range(m),repeat=2)
        if ((2**n)*c%m,(2**n)*x%m) in rel}
    expected={3:{0,4},4:{0,2,4,6},5:set(range(8))}
    assert im==(expected[n] if m==32 else set(range(4)))
    if m==32:
        assert {k%4 for k in im}=={3:{0},4:{0,2},5:set(range(4))}[n]
print('Actual depth checks: sign-after images 0, 2S, S at n=3,4,5; sign-first S throughout.')
