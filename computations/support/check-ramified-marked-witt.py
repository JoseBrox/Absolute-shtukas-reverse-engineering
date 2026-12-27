#!/usr/bin/env python3
"""Replay the literal 16-word Witt pair on the e=5 ramified caps."""
from fractions import Fraction
from itertools import product, permutations

N = 16
one = (1,)*N
def delta_raise(v, mask):
    out = [0]*N
    for i, t in enumerate(v):
        if not (i & mask):
            out[i | mask] += t
    return tuple(out)
def add(*a):
    return tuple(map(sum, zip(*a)))
def inner(v,a,b,c):
    out = list(add(delta_raise(v,a),delta_raise(v,b),delta_raise(v,a|b)))
    for s in (0,c):
        pair = (0,a,b,a|b)
        odd = sum(w*(v[s|i]+v[s|i|8]) for w,i in zip((4,-3,-3,2),pair))
        out[s|a|b] += odd
        out[s|a|b|8] -= odd
    return tuple(out)
def first(a,b,c):
    x=[one]
    for _ in range(7):
        y=x[-1]
        z=delta_raise(y,c)
        x.append(add(inner(y,a,b,c),z,inner(z,a,b,c)))
    return x
def mean(v):
    return tuple(Fraction(v[i]+v[i|8],2) for i in range(8))
def mob(v):
    ans=list(v)
    for k in (1,2,4):
        for i in range(8):
            if i&k: ans[i]-=ans[i^k]
    return ans
def p_read(v, k):
    return Fraction(v[k]-v[k|8],2)
def rho(v,k):
    odd=mob([p_read(v,i) for i in range(8)])
    return (odd[7]-3*odd[k])/32
def ll(v):
    z=mob(mean(v))
    return z[2]-z[3]-z[6]+(z[5]+z[7])/2
def det(M):
    return sum((-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
               *prod(a[p[i]] for i,a in enumerate(M)) for p in permutations(range(len(M))))
def prod(xs):
    a=1
    for x in xs: a*=x
    return a
L,R = first(1,2,4),first(2,4,1)
mmm=lambda i: int(i&7==7)
assert [mean(z) for z in L]==[mean(z) for z in R]
assert all(L[j]==R[j] for j in (0,1,2,4,5,6,7))
for C,k in ((L,3),(R,6)):
    assert all(not any(C[j]) for j in (5,6,7))
    assert C[3]==tuple(6*mmm(i)+8*(-1 if i&8 else 1)*int(i&k==k)+24*(-1 if i&8 else 1)*mmm(i) for i in range(16))
    assert C[4]==tuple(32*(-1 if i&8 else 1)*mmm(i) for i in range(16))
    assert [rho(x,k) for x in C[:5]]==[0,0,0,0,1]
    assert [ll(x) for x in C[:5]]==[0,0,0,3,0]
    low=[mob(mean(z)) for z in C[:3]]+[[0,0,0,0,0,0,0,1]]
    assert det([[u[j] for j in (0,1,3,7)] for u in low])%3
Y,Z=tuple(3*x for x in L[3]),tuple(3*x for x in R[3])
assert (p_read(Y,3),p_read(Z,3),p_read(Y,6),p_read(Z,6))==(24,0,0,24)
assert ll(Y)/9==ll(Z)/9==1
assert all(x%3==0 for x in Y+Z) and rho(Y,3)==rho(Z,6)==0
coords=tuple(product(range(2),repeat=4))
chi=lambda w:(1-2*w[0])*(1-2*w[3])
pfs=((2,2,2,1),(2,0,2,0),(0,2,2,0),(0,0,2,1))
for lev,expect in ((1,[0]),(2,[])):
    seen=[]
    for i,pp in enumerate(pfs):
        pairs={(tuple(v for v,k in zip(w,pp) if k>=lev),chi(w)) for w in coords}
        if len(pairs)==len({a for a,_ in pairs}):seen.append(i)
    assert seen==expect

def mods(k):
    return tuple(3**max(0,(k-i+4)//5) for i in range(5))
def mul(a,b,k):
    s=[0]*5
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            d=i+j
            s[d%5]+=x*y*(3 if d>=5 else 1)
    return tuple(x%m for x,m in zip(s,mods(k)))
def sc(a,t,k):
    return tuple(x*t%m for x,m in zip(a,mods(k)))
def ad(a,b,k):
    return tuple((x+y)%m for x,y,m in zip(a,b,mods(k)))
def pw(a,n,k):
    ans=(1,0,0,0,0)
    for _ in range(n): ans=mul(ans,a,k)
    return ans
z=(0,)*5
one5=(1,0,0,0,0)
pi=(0,1,0,0,0)
assert pw(pi,5,10)==(3,0,0,0,0) and pw(pi,10,10)==z and pw(pi,9,10)!=z
assert mods(5)==(3,)*5 and mods(10)==(9,)*5
R0=list(product(range(3),repeat=5))
basis_graded={sc(a,3,10) for a in R0}
assert len(basis_graded)==3**5 and (3,0,0,0,0) in basis_graded
for a in R0:
    assert all(sc(a,xi,5)==sc(a,xi%3,5) for xi in (4,8,24,32))
    assert (sc(a,24,10)==z)==(a==z)
print("literal probes modulo 9: (6,0) and (0,6); both divided reads 1; ordinary coefficient order 9")
caps=[]
for k in range(5,11):
    n=0
    for lam in R0:
        # The full actual raw difference on the held fresh generator,
        # with shared ordinary lift added on the same d4, not on proxies.
        vals=[sc(lam,a-b,k) for a,b in zip(Y,Z)]
        agree=all(v==z for v in vals)
        lo=k-5
        assert agree==(lam[:lo]==(0,)*lo)
        n+=agree
    caps.append(n)
assert caps==[243,81,27,9,3,1]
print("raw cap pi^5..pi^10 common normalized residues:",caps)

# Independent two-Witt-digit control on B0=F3[u]/u^5.
def rm(a,b):return mul(a,b,5)
def ra(a,b):return ad(a,b,5)
def rpow(a,k):return pw(a,k,5)
def wmul(x,y):
    a,b=x; c,d=y
    return rm(a,c),ra(rm(rpow(a,3),d),rm(rpow(c,3),b))
def wadd(x,y):
    a,b=x; c,d=y
    return ra(a,c),ra(ra(b,d),sc(rm(rm(a,c),ra(a,c)),-1,5))
three=wadd(wadd((one5,z),(one5,z)),(one5,z))
assert three==(z,one5)
cases=0
for a in R0:
    if rpow(a,5)!=z: continue
    for b in R0:
        v=(a,b)
        v2=wmul(v,v)
        v4=wmul(v2,v2)
        assert wmul(v4,v)==(z,z) and wmul(v4,v)!=three
        cases+=1
assert cases==81*243
print(f"{cases} exhaustive nilpotent-head two-Witt-digit cases; no fifth root of 3")

killed=0
for a in R0:
    for b in (z,one5,pi):
        w=(a,b)
        assert wadd(wadd(w,w),w)==(z,rpow(a,3))
    killed+=rpow(a,3)==z
    assert (rpow(a,3)==z)==(a[:2]==(0,0))
assert killed==27
p2=pw(pi,2,10)
assert sc(p2,3,10)!=z and sc(p2,24,10)!=z and rpow(pw(pi,2,5),3)==z
print("fixed-first-digit additive gate: 729 triple-sum checks; 27/243 normalized coefficients erased")
