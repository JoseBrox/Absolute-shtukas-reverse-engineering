"""Finite exact controls for the specific measured p3 D boundary."""
from itertools import product
from math import gcd
import sympy as sp

s,r,a,z=sp.symbols('s rho a z')
zeta=(-1+r)/2
zeta2=(-1-r)/2
red=lambda x: sp.rem(sp.expand(x),r*r+3,r)
U_num=s-zeta
U_den=s-zeta2
assert red(U_num**3-U_den**3-r**3*s*(s+1))==0
assert red(U_num**3+U_den**3-(2*s+1)*(s*s+s-2))==0
F=a*(2*s+1)*(s*s+s-2)-s*(s+1)
assert sp.Poly(F.subs(s,z+1)+(a*z**3+z*z-1),z,a,modulus=3).is_zero
assert sp.Poly(sp.diff(a*z**3+z*z-1,z)+z,z,a,modulus=3).is_zero
xi=3-z**3
assert sp.rem(sp.expand(xi**2*(xi+24)),(z**3-3)**2*(z-3),z)==0
assert (3-27)**2==576 and 576%9==0 and 576%27!=0

def kind(A,B,C):
    assert A==B+C and 0<abs(A)<=min(abs(B),abs(C)) and gcd(gcd(A,B),C)==1
    assert B%27==0 and (B//27)%3 and A%3 and C%3
    return (B//27)*pow(C,-1,3)%3
assert [kind(*v) for v in [(1,27,-26),(2,27,-25),(-4,27,-31),(23,54,-31)]]==[1,2,2,1]
assert tuple(u%27 for u in (-4,27,-31))==tuple(u%27 for u in (23,54,-31))

def field(mod,pol):
    n=len(pol)
    zero=(0,)*n; one=(1,)+(0,)*(n-1)
    def plus(x,y):return tuple((a+b)%mod for a,b in zip(x,y))
    def neg(x):return tuple(-a%mod for a in x)
    def times(x,y):
        v=[0]*(2*n-1)
        for i,j in product(range(n),repeat=2):v[i+j]+=x[i]*y[j]
        for j in range(2*n-2,n-1,-1):
            for i,c in enumerate(pol):v[i+j-n]-=v[j]*c
        return tuple(a%mod for a in v[:n])
    def power(x,k):
        y=one
        for _ in range(k):y=times(x,y)
        return y
    def inv(x):
        y=power(x,mod**n-2)
        assert times(x,y)==one
        return y
    return zero,one,plus,neg,times,power,inv,list(product(range(mod),repeat=n))

for p in ((1,0),(2,2,0),(1,1,1,1)):
    zero,one,add,neg,mul,powr,inv,Ff=field(3,p)
    roots=lambda c:[x for x in Ff if add(powr(x,3),neg(x))==c]
    square=roots(one)
    assert len(square)==(3 if len(p)==3 else 0)
    if square:
        slopes={x:add(one,neg(inv(x))) for x in square}
        assert len({add(s,neg(powr(s,3))) for s in slopes.values()})==3
        assert all(mul(slopes[x],slopes[add(x,neg(one))])==neg(add(slopes[x],one)) for x in square)
    if len(p)==2:
        c=(0,1)
        ns=roots(c)
        assert set(ns)=={(j,1) for j in range(3)}
        slopes={x:add(one,neg(inv(x))) for x in ns}
        assert len({add(s,neg(powr(s,3))) for s in slopes.values()})==2
        assert all(mul(slopes[x],slopes[add(x,neg(one))])==neg(add(slopes[x],one)) for x in ns)
        # The dual-number lift is X=x−ρ*x² with X inverse x⁻¹+ρ.
        for x in ns:
            x1=neg(powr(x,2))
            assert add(neg(powr(x,2)),neg(x1))==zero
            u0=inv(x)
            assert add(x,mul(x1,u0))==zero
        assert all(add(one,neg(inv(x))) != one for x in ns)

# Modulo 9 unramified nonsquare control for (2,27,-25), a=i/5, i²=-1.
zero,one,add,neg,mul,powr,inv,Ff=field(9,(1,0))
num=lambda n:(n%9,0)
a=(0,pow(5,-1,9))
roots=[]
for s in Ff:
    L=mul(a,mul(add(mul(num(2),s),one),add(add(powr(s,2),s),num(-2))))
    R=mul(s,add(s,one))
    if L==R and any(k%3 for k in add(s,num(-1))):roots.append(s)
assert set(roots)=={(0,8),(4,4),(8,8)}
differences=[add(x,neg((x[0],-x[1]%9))) for x in roots]
assert set(differences)=={(0,7),(0,8)}
for h in range(1,8):
    N=3**h
    assert (576%N==0)==(h<=2)
    assert gcd(576,N)==3**min(2,h)
    for j in range(2,9):
        assert ((-24)**j-576*(-24)**(j-2))%N==0
for u in range(1,81):
    if u%3:
        assert all((3**k*u)%9!=0 for k in (0,1))
        assert (64*(u*pow(64,-1,3**5))-u)%3**5==0
print('Exact boundary cross-ratio, unramified fields, cubic labels, mod9 and width/compensation controls passed.')
