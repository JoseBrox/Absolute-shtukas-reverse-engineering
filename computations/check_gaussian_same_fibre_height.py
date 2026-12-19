"""Exact Gaussian witnesses, caps and CRT overflow on the marked Q=2 fibre."""
from fractions import Fraction as F
from itertools import combinations
from math import isqrt, prod

Z=(0,0); O=(1,0); i=(0,1)
w=(1,1); pi=(2,1); pib=(2,-1)
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def sc(c,a): return (c*a[0],c*a[1])
def sub(a,b): return add(a,sc(-1,b))
def conj(a): return (a[0],-a[1])
def N(a): return a[0]*a[0]+a[1]*a[1]
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def pw(a,k):
    b=O
    for _ in range(k):
        b=mul(b,a)
    return b
def div_exact(a,b):
    v=mul(a,conj(b)); n=N(b)
    if any(t%n for t in v):
        return None
    return (v[0]//n,v[1]//n)
def rem(a,b):
    v=mul(a,conj(b)); n=N(b)
    q=tuple(round(F(t,n)) for t in v)
    return sub(a,mul(q,b))
def inv_mod(a,b):
    x,y=a,b; s,t=O,Z
    while y!=Z:
        v=mul(x,conj(y)); n=N(y)
        q=tuple(round(F(j,n)) for j in v)
        x,y=y,sub(x,mul(q,y))
        s,t=t,sub(s,mul(q,t))
    assert N(x)==1
    return rem(mul(s,conj(x)),b)
def vp(a,p):
    assert a!=Z
    e=0
    while (b:=div_exact(a,p)) is not None:
        a=b; e+=1
    return e
def prime_factors(n):
    p=2
    while p*p<=n:
        if n%p==0:
            while n%p==0:
                n//=p
            yield p
        p=3 if p==2 else p+2
    if n>1:
        yield n
def factors(a):
    out={}
    for p in prime_factors(N(a)):
        if p==2:
            P=(w,)
        elif p%4==3:
            P=((p,0),)
        else:
            t=next((x,y) for x in range(isqrt(p),0,-1)
                   if (y:=isqrt(p-x*x))>0 and x*x+y*y==p)
            P=(t,conj(t))
        for t in P:
            v=vp(a,t)
            if v:
                out[t]=v
    assert prod(N(p)**j for p,j in out.items())==N(a)
    return out
def parts(a): return (a,add(a,O),add(sc(2,a),O))
def x(a):
    a,b,c=parts(a)
    return (c,sc(-2,mul(a,b)),mul(a,c),sc(-1,b))
def congr(a,b,p): return div_exact(sub(a,b),p) is not None
def ink(a,k):
    return congr(a,i,pw(w,2)) and congr(a,O,pib) and         congr(a,O if k==0 else pw(pi,k),pw(pi,k+1))
def check(a,k):
    assert ink(a,k)
    b,c=parts(a)[1:]; D=mul(a,mul(b,c)); V=factors(D)
    assert not any(p!=pi and r>=2 for p,r in V.items())
    assert V.get(w)==1 and V.get(pi,0)==k and pib not in V
    X=x(a); Y=X[1:]
    assert all(any(sum(v[j] for v in group)!=0 for j in range(2))
               for l in (1,2,3) for group in combinations(X,l))
    assert tuple(sum(v[j] for v in X) for j in range(2))==Z
    assert mul(X[0],X[1])==sc(-2,D) and mul(X[2],X[3])==sc(-1,D)
    assert sub(X[0],sc(2,b))==sc(-1,O)
    v=(a,b,a); q=(O,Z,sc(-2,a))
    cross=(sub(mul(v[1],q[2]),mul(v[2],q[1])),
           sub(mul(v[2],q[0]),mul(v[0],q[2])),
           sub(mul(v[0],q[1]),mul(v[1],q[0])))
    assert cross==Y
    H2=4*N(a)*N(b)
    assert max(map(N,X))==max(map(N,Y))==H2 and N(b)>N(a)
    assert N(sc(2,a))>=N(b)
    S={p:2*j+2*(p==w) for p,j in V.items()}
    for p,s in S.items():
        assert s==sum(vp(t,p) for t in X)
    assert S.get(pi,0)==2*k and min(3,S.get(pi,0))==(0,2,3)[k]
    E=prod(N(p)**min(3,s) for p,s in S.items())
    C=prod(N(p)**max(0,s-3) for p,s in S.items())
    assert C==2*5**max(0,2*k-3) and E*C==4*N(D)**2
    A2=F(N(c)**2,16*N(a)*N(b))
    assert F(E*C,H2**3)==A2
    assert (E*C>=H2**3)==(a[1]<=a[0])

good={(0,True):(6,5),(0,False):(6,15),(1,True):(28,19),
      (1,False):(8,59),(2,True):(68,49),(2,False):(18,149)}
for (k,lower),a in good.items():
    assert (a[1]<=a[0])==lower
    check(a,k)
print('Exact admitted points by (baseline k, lower wedge):',good)

gamma=(3,2); lam=(4,1)
for k in range(3):
    a0=good[k,True]
    J=mul(pw(w,5),mul(pw(pi,k+4),mul(pw(pib,4),pw(gamma,5))))
    for j in (2,4,7):
        M=pw(lam,j+1)
        z=rem(mul(sub(pw(lam,j),a0),inv_mod(J,M)),M)
        a=add(a0,mul(J,z))
        P=N(mul(J,M))
        a=add(a,sc(1+(abs(a[0])+abs(a[1]))//P,(2*P,P)))
        assert a[0]>=a[1]>=1 and ink(a,k) and vp(a,lam)==j
        assert vp(mul(parts(a)[1],parts(a)[2]),lam)==0
        assert sum(vp(t,lam) for t in x(a))==2*j
        for p in (w,pi,pib,gamma):
            for x0,x1 in zip(x(a0),x(a)):
                v=vp(x0,p)
                assert vp(x1,p)==v
                assert congr(div_exact(x1,pw(p,v)),div_exact(x0,pw(p,v)),pw(p,2))
print('Nine Gaussian CRT overflow probes preserve all tested marked reads.')
