"""Exact controls for the same-fibre cap and height calculation."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod

def fac(n):
    out={}; d=2
    while d*d<=n:
        while n%d==0:
            out[d]=out.get(d,0)+1; n//=d
        d+=1
    if n>1:
        out[n]=1
    return out

def crt(a,M,b,N):
    return a+M*((b-a)*pow(M,-1,N)%N),M*N

def fixture(Q,u):
    g=gcd(u+1,Q-1)
    b,c=(u+1)//g,(Q*u+1)//g
    return (c,-Q*u*b,u*c,-b),g,b,c

checked=admitted=0
for p,k in product((2,3,5,7,11,13,17),range(3)):
    Q=5 if p==2 else p+1
    e=fac(Q-1)[p]
    if k==0:
        u,M,g0=1,(4 if p==2 else p),(2 if p==2 else 1)
    else:
        u,M,g0=p**(e+k)-1,p**(e+k+1),p**e
    fq=fac(Q)
    for l in fq:
        u,M=crt(u,M,1,l*l)
    for l in (2,3,5,7,11,13,17,19,23,29,31):
        if l!=p:
            assert sum(a*(a+1)*(Q*a+1)%(l*l)==0 for a in range(l*l))==(2 if l in fq else 3)
    count=0
    for a in range(u,u+60*M,M):
        x,g,b,c=fixture(Q,a); y=x[1:]; H=Q*a*b; D=a*b*c
        assert g==g0 and c>a and gcd(a,b)==gcd(a,c)==gcd(b,c)==gcd(c,Q)==1
        assert gcd(*x)==gcd(*y)==1 and sum(x)==0 and max(map(abs,y))==max(map(abs,x))==H
        assert all(sum(ss) for j in (1,2,3) for ss in combinations(x,j))
        assert (x[0]*x[1],x[2]*x[3])==(-Q*D,-D)
        z=(-b,-b,a) if Q>=3 and g==Q-1 else (a,a+1,a)
        assert sum(t*j for t,j in zip(y,z))==0
        fd=fac(a); fd.update(fac(b)); fd.update(fac(c)); assert fd.get(p,0)==k
        C=prod(l**min(3,2*fd.get(l,0)+fq.get(l,0)) for l in fd.keys()|fq.keys())
        W=prod(l**(2*v-3) for l,v in fd.items() if v>=2)
        E=prod(l**(1 if fd.get(l)==1 else 0 if fd.get(l,0)>=2 else min(3,v)) for l,v in fq.items())
        assert C*W==D*D*E
        checked+=1
        if all(l==p or v==1 for l,v in fd.items()):
            count+=1
            E0=prod(l**(1 if l==2 else min(3,v)) for l,v in fq.items())
            L=F(E0,Q*g*p**max(0,2*k-3)); assert E==E0
            assert F(C,H**3)==L*F((Q*a+1)**2,Q*Q*a*(a+1))
            assert abs(F(C,H**3)/L-1)<=F(1,a)
    assert count
    admitted+=count
for Q,a in product(range(2,20),range(1,9)):
    x,g,b,c=fixture(Q,a); y=x[1:]
    rho=a if (g==Q-1 and Q>=3) else a+1
    z=(-b,-b,a) if rho==a else (a,a+1,a)
    assert sum(t*j for t,j in zip(y,z))==0 and max(map(abs,z))==rho
    assert all(not any(z) or sum(t*j for t,j in zip(y,z))!=0 for z in product(range(1-rho,rho),repeat=3))
# Congruence adversary in the fixed Q=2 fibre, all three control points.
for u0,J in product((1,5,25),range(2,8)):
    M=2**7*3**6*5**7
    a,_=crt(u0,M,13**J,13**(J+1))
    x,_,b,c=fixture(2,a); x0,*_=fixture(2,u0)
    assert all((v-w)%M==0 for v,w in zip(x,x0))
    assert a%(13**(J+1))==13**J and (b*c)%13!=0
    assert F(x[0]*x[1],x[2]*x[3])==2
print(checked, "exact fibre controls,", admitted, "squarefree-off-prime; sharp relation boxes and CRT carry tests passed.")
