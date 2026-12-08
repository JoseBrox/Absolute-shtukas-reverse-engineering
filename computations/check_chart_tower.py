#!/usr/bin/env python3
"""Exact chart-phase, tower, and first-stage split correction checks.
Finite tests of identities, not a proof of arithmetic positivity.
"""
from fractions import Fraction as Q
from math import gcd, isqrt


def prime(p):
    return p >= 2 and all(p%d for d in range(2,isqrt(p)+1))


def root(n,p):
    ell=next(d for d in range(2,n+1) if n%d==0)
    return next(z for z in range(2,p) if pow(z,n,p)==1 and pow(z,n//ell,p)!=1)


def frames(n,p,zeta):
    zs=[pow(zeta,i,p) for i in range(n)]
    def omega(x):
        ans=1
        for i in range(1,n): ans=ans*pow((1-zs[i]*x)%p,i,p)%p
        return ans
    C=omega(1)*pow((-1)**((n-1)//2)*n,-((n-1)//2),p)%p
    def H(x,y):
        term=total=1
        yi=pow(y,-1,p)
        for z in zs[:-1]:
            term=term*(1-z*x)*yi%p
            total=(total+term)%p
        return (1-y)*total%p
    def J(x):
        ans=pow(-1,(n-1)//2,p)*pow(x,-((n-1)//2),p)%p
        for z in zs[1:]: ans=ans*(1-z*x)%p
        return ans
    def R(v,phase=1):
        x,y,w=v
        return y,x,phase*C*pow(x,n,p)*pow(H(x,y)*w,-1,p)%p
    def I(v):
        x,y,w=v
        return pow(x,-1,p),-y*pow(x,-1,p)%p,J(x)*pow(w,-1,p)%p
    return C,H,J,R,I


def chart_checks():
    cases=towers=constants=0
    for n,ell in ((5,5),(25,5),(7,7),(11,11)):
        N=n*ell
        p=next(p for p in range(30*N*N+1,60*N*N,N) if prime(p))
        Z=root(N,p); z=pow(Z,ell,p)
        C,H,J,R,I=frames(n,p,z)
        C2,H2,J2,R2,I2=frames(N,p,Z)
        def D(x):
            out=1
            for i in range(N):
                j=i//n
                if j: out=out*pow((1-pow(Z,i,p)*x)%p,j,p)%p
            return out
        assert pow(C2,ell,p)==C*D(1)%p
        for m,zz,cc in ((n,z,C),(N,Z,C2)):
            G=sum(pow(zz,i*(i-1)//2,p) for i in range(m))%p
            lam=pow(cc,3,p)*pow(m*G,-1,p)%p
            assert lam==pow(zz,pow(8,-1,m),p)
            constants+=1
        mu=pow(z,-pow(24,-1,n),p); mu2=pow(Z,-pow(24,-1,N),p)
        assert pow(mu2,ell,p)==mu
        def restrict(v):
            x,y,w=v
            return pow(x,ell,p),pow(y,ell,p),pow(w,ell,p)*pow(D(x),-1,p)%p
        # Precompute one representative per Nth power and sample actual Fermat points.
        roots={}
        for x in range(1,p): roots.setdefault(pow(x,N,p),x)
        pairs=[(x,roots[(1-u)%p]) for u,x in roots.items() if (1-u)%p in roots]
        assert pairs, (N,p)
        for x,y in pairs[:24]:
            for k in (0,1,N-1):
                v=(x*pow(Z,k,p)%p,y,7%p)
                assert R(restrict(v))==restrict(R2(v))
                assert I(restrict(v))==restrict(I2(v))
                assert R(restrict(v),mu)==restrict(R2(v,mu2))
                towers+=3
                for m,rr,ii,vv,mm,zz in ((n,R,I,restrict(v),mu,z),(N,R2,I2,v,mu2,Z)):
                    assert rr(rr(vv,mm),mm)==vv and ii(ii(vv))==vv
                    a=vv
                    for _ in range(3): a=rr(ii(a))
                    assert a[:2]==vv[:2] and a[2]==vv[2]*pow(zz,pow(8,-1,m),p)%p
                    a=vv
                    for _ in range(3): a=rr(ii(a),mm)
                    assert a==vv
                    cases+=1
    print('Gauss/phase constant checks:',constants,'tower commutations:',towers,'chart group cases:',cases)


def carrying_checks():
    # Exact rank and normalized length arithmetic; split first-stage graph
    # C/p = F_p[T]/T^e, ordinary Frobenius image tested on its monomial basis.
    ranks=graphs=0
    for p in (5,7,11):
        for r in range(1,5):
            n=p**r
            for k in range(r,r+9):
                dims=[1]+[p**i-p**(i-1) for i in range(1,k+1)]
                collapsed=sum(dims[:k-r+1])
                assert Q(collapsed,sum(dims))==Q(1,n)
                assert Q(r*collapsed,sum(dims))==Q(r,n)
                # A51 determinant index on P/ker D; carrying quotient <= that.
                loss=sum(Q(dims[i],p**(r-k+i)-p**(r-k+i-1))
                         for i in range(k-r+1,k+1))
                assert loss/p**k==Q(r,n)
                ranks+=1
        for e in range(1,41):
            img={j*p for j in range(e) if j*p<e}
            assert len(img)==(e+p-1)//p
            # In split central model F(P)/pC = image of residue Frobenius.
            assert Q(len(img),p*e)<=Q(1,p)
            graphs+=1
    print('collapsed-ghost rank/index tests:',ranks,'split first-stage Frobenius image tests:',graphs)


if __name__=='__main__':
    chart_checks(); carrying_checks()
