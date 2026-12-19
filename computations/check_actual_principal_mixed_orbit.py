#!/usr/bin/env python3
"""Independent actual F4 example, and mod-4 linked old foreign control (stdlib)."""
from itertools import product

# Z/4[z]/(z^2+z+1)[tau]/tau^4. A coefficient is (scalar,z).
def add(a,b,m=4):return ((a[0]+b[0])%m,(a[1]+b[1])%m)
def mul(a,b,m=4):
    x,y=a; u,v=b
    return ((x*u-y*v)%m,(x*v+y*u-y*v)%m)
zero,one,z=(0,0),(1,0),(0,1)
def tmul(a,b):
    c=[zero]*4
    for i,j in product(range(4),repeat=2):
        if i+j<4:c[i+j]=add(c[i+j],mul(a[i],b[j]))
    return tuple(c)
def tpow(a,e):
    y=(one,zero,zero,zero)
    for _ in range(e):y=tmul(a,y)
    return y
def tsub(a,b):
    return tuple(add(x,((-y[0])%4,(-y[1])%4)) for x,y in zip(a,b))
T=((3,0),one,zero,zero)
three=((3,0),zero,zero,zero)
# Principal overlap at foreign height b=1; tau^4 retains both linked width-two receivers.
f=tsub(tpow(T,3),three)
g=tsub(T,three)
assert tmul(tmul(f,f),tmul(g,g))==(zero,)*4
assert f[0]==zero and f[1]==(3,0) # unit linear factor, not forgetting the lower slot
assert tpow(T,9)==T # reducing X=T*v transports the real ell=2 equation to v^9=1.

def pp(a,b,m):
    c=[zero]*(len(a)+len(b)-1)
    for i,j in product(range(len(a)),range(len(b))):
        c[i+j]=add(c[i+j],mul(a[i],b[j],m),m)
    return c
units=[one,z,mul(z,z)]
assert len(set(units))==3
f=[one]
for k in units:
    f=pp(f,[((-k[0])%4,(-k[1])%4),zero,zero,one],4)
assert f==[(3,0)]+[zero]*8+[one]
ff4=list(product(range(2),repeat=2))
cubes={mul(mul(x,x,2),x,2)for x in ff4}
assert cubes=={zero,one}
assert len({u for u in units if u in cubes})==1 # factors of v^9-1: three linears, two cubics

# Unramified cubic extension: F4[v]/(v^3-z). Do not use any residue orbit enumeration.
def vmul(a,b):
    c=[zero]*3
    for i,j in product(range(3),repeat=2):
        q,r=divmod(i+j,3)
        v=mul(a[i],b[j],2)
        c[r]=add(c[r],mul(v,z,2) if q else v,2)
    return tuple(c)
v=(zero,one,zero); w=(one,zero,zero)
powers=[]
for _ in range(9):powers.append(w);w=vmul(w,v)
assert len(set(powers))==9 and w==powers[0]
assert powers[3]==(z,zero,zero)
assert set(powers[1::3])=={x for x in product(ff4,repeat=3) if vmul(vmul(x,x),x)==powers[3]}
assert 2*3==6 and 2*3*2==12 and 3*(2*1*2)==12

# Distinct mod-4 signs have the same residual map. In their link,
# (x+yq,x-yq) has even difference, so independent writes of (1,0) fail.
for q in (1,3):
    image={( (x+y*q)%4, (x-y*q)%4 ) for x,y in product(range(4),repeat=2)}
    assert image=={(a,b) for a,b in product(range(4),repeat=2) if (a-b)%2==0}
    assert (q,(-q)%4) in image and q!=(-q)%4 and (1,0) not in image
print('Actual F4 principal branch: three degree-1 and two degree-3 factors; split descendants verified.')
print('Mod-4 two-receiver linked specialization, ninth-power coordinate change, and two-sign link checked.')
