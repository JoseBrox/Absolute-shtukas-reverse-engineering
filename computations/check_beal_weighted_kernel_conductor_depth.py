#!/usr/bin/env python3
"""Exact checks for dyadic Q_2 slopes, sharp anchors and lower-jet depth."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product


def pair(a,b,M):
    return ((a[0]+b[0])%M,(a[1]+b[1])%M)


def neg(a,M):
    return (-a[0]%M,-a[1]%M)


def mul(a,b,M):
    x,y=a
    u,v=b
    return ((x*u-y*v)%M,(x*v+y*u-y*v)%M)


def inv(a,M):
    x,y=a
    D=(x*x-x*y+y*y)%M
    N=pow(D,-1,M)
    return ((x-y)*N%M,-y*N%M)


def lift(n,start,f):
    x=start
    for k in range(1,n):
        p=1<<k
        M=p*2
        xs=[(x[0]+i*p,x[1]+j*p) for i,j in product(range(2),repeat=2)]
        sol=[t for t in xs if f(t,M)==(0,0)]
        assert len(sol)==1
        x=sol[0]
    return x


def vp(a,p):
    if not a: return float("inf")
    m=0
    while a%p==0:
        m+=1
        a//=p
    return m


@lru_cache(None)
def source_s(c,n):
    B=1<<(2*c-2)
    D=B+5
    M=1<<n
    # q=2^(c-1)*(1+2t), t(t+1)=(1/D-1)/4.
    def eq_t(t,N):
        rhs=(-((B+4)//4)*pow(D,-1,N))%N
        return pair(pair(t,mul(t,t,N),N),(-rhs%N,0),N)
    t=lift(n,(0,1),eq_t)
    r=(((1+2*t[0])<<(c-1))%M,(2*t[1]<<(c-1))%M)
    assert mul(r,r,M)==(B*pow(D,-1,M)%M,0)
    X=mul(pair((1,0),r,M),inv(pair((1,0),neg(r,M),M),M),M)
    def eq_u(u,N):
        return pair(mul(mul(u,u,N),u,N),neg(X,N),N)
    U=lift(n,(1,0),eq_u)
    den=pair((0,1),neg(mul((-1,-1),U,M),M),M)
    s=mul(pair((1,0),neg(U,M),M),inv(den,M),M)
    assert s[1]==0 and vp(s[0],2)==c
    assert ((U[0]-U[1])%M,-U[1]%M)==inv(U,M)
    return s[0]


contacts={3,4,5,11,23,31}
anchor_controls=0
for n in range(1,4):
    C=n+1
    m=4*(C+n+1)
    E=m*(1<<n)
    cs=[E+C-1,E+C]
    bs=[source_s(c,c+3) for c in cs]
    assert vp(bs[0]-bs[1],2)==E+C-1
    for c,b in zip(cs,bs):
        # Earlier normalized block and normalized RHS are zero in common link.
        assert E-m-1-2 >= 2*(n-1)
        assert all(E-m*(1<<i)-2>=C for i in range(1,n))
        W=1<<C
        link_ratio=(b//(1<<E))%W
        generated={link_ratio*j%W for j in range(W)}
        assert len(generated)== (2 if c==cs[0] else 1)
        assert (1<<(c-1-E))%W not in generated
        assert (1<<(c-E))%W in generated
        anchor_controls+=1
for c in contacts:
    source_s(c,c+6)


def polyadd(a,b):
    C=[Q(0)]*max(len(a),len(b))
    for i,v in enumerate(a): C[i]+=v
    for i,v in enumerate(b): C[i]+=v
    return C


def polymul(a,b):
    C=[Q(0)]*(len(a)+len(b)-1)
    for i,v in enumerate(a):
        if v:
            for j,w in enumerate(b):
                if w: C[i+j]+=v*w
    return C


def rem(a,b):
    a=list(a)
    while len(a)>=len(b):
        v=a[-1]
        i=len(a)-len(b)
        if v:
            for j,w in enumerate(b): a[i+j]-=v*w
        a.pop()
    return a


def f(d,p):
    return [-p]+[0]*(d-1)+[1]


def precision(v,p):
    return max((vp(x.denominator,p)-vp(x.numerator,p) for x in v if x),default=0)


tails=0
for p,n in ((2,1),(2,2),(2,3),(2,4),(2,5),(3,1),(3,2),(3,3),(5,1),(5,2)):
    d0=p**n
    f0=f(d0,p)
    jet=polymul(f0,f0)
    factors=[]
    for i in range(1,n+1):
        di=p**(n-i)
        step=p**i
        f_i=f(di,p)
        G=[0]*(d0-di+1)
        for j in range(step): G[di*(step-1-j)]=p**j
        C=p-p**step
        linear=polyadd([Q(1,C)],[-Q(v,C*C) for v in f0])
        inv_i=rem(polymul(G,linear),jet)
        assert rem(polymul(f_i,inv_i),jet)==[1]+[0]*(len(rem(polymul(f_i,inv_i),jet))-1)
        factors.append(inv_i)
    for selection in product((0,1),repeat=n):
        if not any(selection): continue
        F_inv=[Q(1)]
        for yes,g in zip(selection,factors):
            if yes: F_inv=rem(polymul(F_inv,g),jet)
        assert precision(rem(F_inv,f0),p)==1
        assert precision(F_inv,p)==2
        tails+=1

# Direct finite kernel graph stability checks with arbitrary integral errors
# at the predicted e+C depth. A=[p^e,0] is a Smith row of full generic rank.
pivot_controls=0
for p,e,C in product((2,3,5),range(4),range(1,5)):
    for a,b in product(range(-4,5),repeat=2):
        D=p**e+p**(e+C)*a
        W=p**(e+C)*b
        assert D and vp(D,p)==e
        g=Q(-W,D)
        assert g.denominator%p and (not g or vp(g.numerator,p)>=C)
        pivot_controls+=1
# In Q_p[Y]/(Y^(p^n)-p^(-1)), independently reduce S_n^p-S_n.
# The omitted cross terms must have nonnegative valuation in its unique
# Eisenstein inverse-power basis. The exact residual is p^(-1)-Y mod O.
prefix_controls=0
for p,n in product((2,3,5),range(1,5)):
    degree = p**n
    S=[Q(0)]*(1+p**(n-1))
    for i in range(1,n+1):
        S[p**(n-i)]=1
    P=[Q(1)]
    mod=[-Q(1,p)]+[0]*(degree-1)+[1]
    for i in range(p):
        P=rem(polymul(P,S),mod)
    error=polyadd(polyadd(P,[-x for x in S]),[-Q(1,p),1])
    assert all(vp(v.numerator,p)-vp(v.denominator,p)-Q(i,degree)>=0
               for i,v in enumerate(error) if v)
    prefix_controls+=1
print(f"{len(contacts)+anchor_controls} exact Q2 source slopes; {anchor_controls} sharp anchor controls; "
      f"{tails} monic inverse depth checks at 2/3/5; {pivot_controls} kernel graph checks; {prefix_controls} exact prefix congruences")
