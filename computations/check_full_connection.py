#!/usr/bin/env python3
"""Exact formal-series and local-domain tests for the full Legendre connection."""
from fractions import Fraction as Q
from math import comb, factorial, gcd


def mul(a,b,N):
    z=[Q(0)]*N
    for i,x in enumerate(a[:N]):
        if x:
            for j,y in enumerate(b[:N-i]):
                if y:
                    z[i+j]+=x*y
    return z


def inv(a,N):
    assert a[0]
    z=[1/a[0]]+[Q(0)]*(N-1)
    for i in range(1,N):
        z[i]=-sum((a[j]*z[i-j] for j in range(1,min(i+1,len(a)))),Q(0))/a[0]
    return z


def compose(a,b,N):
    assert not b[0]
    z=[Q(0)]*N
    for x in reversed(a[:N]):
        z=mul(z,b,N); z[0]+=x
    return z


def log_unit(a,N):
    assert a[0]==1
    der=[(j+1)*a[j+1] for j in range(N-1)]
    v=mul(der,inv(a,N),N-1)
    return [Q(0)]+[v[j-1]/j for j in range(1,N)]


def vp(x,p):
    if not x:
        return float('inf')
    x=Q(x)
    def v(n):
        n=abs(n); k=0
        while n%p==0:
            n//=p; k+=1
        return k
    return v(x.numerator)-v(x.denominator)


def mirror(N):
    F=[Q(comb(2*n,n)**2,16**n) for n in range(N)]
    A=inv(mul([Q(1),Q(-1)],mul(F,F,N),N),N)
    U=[Q(1)]
    for n in range(1,N):
        U.append(sum((A[j]*U[n-j] for j in range(1,n+1)),Q(0))/n)
    assert all(x.denominator & (x.denominator-1)==0 for x in U)
    return F,U


def coords(a,b,N):
    c=a+b; gam=a*b*c; beta=a*a+a*b+b*b
    D=[Q(1),Q(0),Q(-beta),Q(-gam)]
    f=mul([Q(0),Q(0),Q(0),Q(2*gam)],inv(D,N),N)
    g=mul([Q(1),Q(-c)],f,N)
    return f,g


def check_log_obstruction():
    N=64; F,U=mirror(N)
    cases=((1,2),(1,8),(2,3),(3,7),(8,9),(31,32))
    count=0
    for a,b in cases:
        c=a+b; f,g=coords(a,b,N)
        qratio=mul([Q(1),Q(-c)],mul(compose(U,g,N),inv(compose(U,f,N),N),N),N)
        assert qratio[0]==1 and qratio[1]==-c
        assert all(x.denominator & (x.denominator-1)==0 for x in qratio)
        log=log_unit(qratio,N)
        for p in (3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61):
            if c%p:
                assert all(vp(x,p)>=0 for x in log[:p])
                assert vp(log[p],p)==-1
                count+=1
    # p*log(U(s))-log(U(s^p)) has p-integral coefficients divisible by p.
    L=log_unit(U,N); frob=0
    for p in (3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61):
        for n in range(N):
            x=p*L[n]-(L[n//p] if n%p==0 else 0)
            assert vp(x,p)>=1
            frob+=1
    print('dyadic mirror coefficients:',N,'good-prime log obstructions:',count,
          'Frobenius-weighted log checks:',frob)


def mm(A,B):
    return [[sum((x*y for x,y in zip(row,col)),Q(0)) for col in zip(*B)] for row in A]


def mats(B,n):
    # z is the relative change of argument, B=f/(1-f).
    # Connection A(z) = [[0,(1+z)^-1],[B/(4(1-Bz)),B/(1-Bz)]].
    A=[[[Q(0),Q((-1)**i)],[B**(i+1)/4,B**(i+1)]] for i in range(n)]
    P=[[[Q(1),Q(0)],[Q(0),Q(1)]]]
    for j in range(n):
        C=[[Q(0),Q(0)],[Q(0),Q(0)]]
        for i in range(j+1):
            X=mm(A[i],P[j-i])
            for r in range(2):
                for s in range(2):
                    C[r][s]+=X[r][s]
        P.append([[x/(j+1) for x in row] for row in C])
    return P


def check_transport():
    n=18; count=0; normchecks=0
    for B in (Q(0),Q(-1),Q(1,3),Q(2,7),Q(-3,5),Q(5),Q(2,11)):
        P=mats(B,n)
        for j in range(n+1):
            # det P(z)=1/(1-Bz), including the pole endpoint B=-1.
            det=sum((P[i][0][0]*P[j-i][1][1]-P[i][0][1]*P[j-i][1][0]
                     for i in range(j+1)),Q(0))
            assert det==B**j
            count+=1
            for p in (3,5,7,11,13):
                loss=max(0,-vp(B,p))
                bound=-j*loss-vp(factorial(j),p)
                assert all(vp(x,p)>=bound for row in P[j] for x in row)
                normchecks+=1
    print('matrix determinant coefficients:',count,'Taylor coefficient norm tests:',normchecks)


def check_tubes():
    # For p|c, k>=2, the relative transport conditions are exactly
    # |t|<p^(k-1) and |t-alpha_i|>p^(-(2k-1)) on the two unit root discs.
    # Use H=1-beta*t^2-3*abc*t^3; at |t|=1 the root-distance test is v(H)<2k-1.
    count=extra=commonpoles=0
    for p in (3,5,7,11):
        for k in range(2,9):
            c=p**k
            for a in (1,2,p+1):
                if a>=c or gcd(a,c)!=1:
                    continue
                b=c-a; gamma=a*b*c; beta=a*a+a*b+b*b
                pts={Q(0),Q(-1,a),Q(-1,b),Q(1,c)}
                for j in range(-k-1,k+3):
                    pts.add(Q(p)**j); pts.add(-Q(p)**j)
                # Lift the two simple unit roots of H to p^(2k+1).
                roots=[]
                for r in range(1,p):
                    if (1-beta*r*r-3*gamma*r**3)%p:
                        continue
                    for j in range(1,2*k+1):
                        mod=p**j
                        r=next(r+i*mod for i in range(p)
                               if (1-beta*(r+i*mod)**2-3*gamma*(r+i*mod)**3)%(mod*p)==0)
                    roots.append(r)
                    pts.add(Q(r))
                    for j in range(1,2*k+2):
                        pts.add(Q(r)+Q(p)**j); pts.add(Q(r)-Q(p)**j)
                assert len(roots)==2
                for t in pts:
                    H=1-beta*t*t-3*gamma*t**3
                    D=1-beta*t*t-gamma*t**3
                    direct=(not t or (bool(H) and vp(c*t,p)>1 and
                              vp(c*t*2*gamma*t**3/H,p)>1))
                    root_domain=(not t or (vp(t,p)>-(k-1) and
                                            all(vp(t-r,p)<2*k-1 for r in roots)))
                    assert direct==root_domain,(a,b,p,t,k,direct,root_domain)
                    if direct and t:
                        # Compare with original individual-argument disk domain.
                        if not D:
                            commonpoles+=1
                        if not D or vp(2*gamma*t**3/D,p)<=0:
                            extra+=1
                    count+=1
                # Parallel-resistance capacity exponent, greater than k/3 for k>=3.
                radius=1/(Q(1,k-1)+Q(2,2*k-1))
                assert radius==Q((k-1)*(2*k-1),4*k-3)
                assert (radius>Q(k,3))==(k>=3)
    print('relative open-domain checks:',count,'points beyond individual domains:',extra,
          'common poles included:',commonpoles)


if __name__=='__main__':
    check_log_obstruction()
    check_transport()
    check_tubes()
