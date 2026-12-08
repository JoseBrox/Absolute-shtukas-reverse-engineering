#!/usr/bin/env python3
"""Exact tests of A15: cyclic norm witnesses, root corrections and scalar identity.
Finite models corroborate algebraic identities, not actual arithmetic descent.
Standard library only.
"""
from fractions import Fraction as Q
from math import gcd, isqrt


def prime(p):
    return p >= 2 and all(p%d for d in range(2,isqrt(p)+1))


def split_prime(n, lower=1):
    return next(p for p in range(n*((lower-1)//n+1)+1,1000000,n) if prime(p))


def root(n,p):
    ell=next(j for j in range(2,n+1) if n%j==0)
    return next(z for z in range(2,p) if pow(z,n,p)==1 and pow(z,n//ell,p)!=1)


def check_weights():
    cases=0
    for p in (5,7,11):
        for r in range(1,4):
            n=p**r
            for a in range(r+1):
                g=p**a;d=n//g
                # Regroup the n cyclic factors by the effective root order d.
                coeff=[0]*d
                for i in range(n): coeff[i%d]+=i
                assert coeff==[g*j+d*g*(g-1)//2 for j in range(d)]
                # Iterated norm-witness transition weights in the original root labels.
                accum=[0]*n
                for j in range(a):
                    e=n//p**j; lower=e//p
                    for i in range(n):
                        accum[i]+=p**(a-j-1)*((i% e)//lower)
                # At j>0 the lower cyclic factor is a norm of original factors.
                assert accum==[i//d for i in range(n)]
                # d-flat is exactly the normalized cyclic factor at effective order d.
                assert (n-1)//2-d*(g-1)//2==(d-1)//2
                cases+=1
            for k in range(0,r+5):
                order=[p**max(0,r-k+i) for i in range(k+1)]
                for i,d in enumerate(order):
                    for s in range(r+1):
                        # sum theta^(p^s j) has value zero unless d|p^s;
                        # in that case all p^(r-s) terms are 1.
                        count=p**(r-s)
                        val=int(p**s%d==0)
                        prev=int(s>0 and p**(s-1)%d==0)
                        assert val-prev==int(d==p**s)
                        assert n%count==0
                        cases+=1
                    a=k-i
                    if d>1:
                        # Projector times V^a/p^a needs at most n^2 denominator.
                        assert a<r and n*n%(n*p**a)==0
                        assert d*p**a==n
                    else:
                        assert a>=r
    print('weighted transition and projector tests:',cases)


def check_cyclic():
    cases=0;fr=0
    for l,r in ((5,1),(5,2),(5,3),(7,1),(7,2),(11,1)):
        n=l**r;P=split_prime(n,3*n+1);zeta=root(n,P)
        for a in range(r):
            g=l**a;d=n//g;xi=pow(zeta,g,P)
            # Test the finite normalized log derivative in split characteristic != ell.
            for x in range(1,min(P,90)):
                v=(1-pow(x,d,P))%P
                if not v: continue
                Ms=[pow(xi,i,P)*x*pow((1-pow(xi,i,P)*x)%P,-1,P)%P for i in range(n)]
                mu=pow(x,d,P)*pow(v,-1,P)%P
                invn=pow(n,-1,P)
                assert sum(Ms)*invn%P==mu
                vals=[sum((i-(n-1)//2)*Ms[(i+j)%n] for i in range(n))*invn%P for j in range(n)]
                assert sum(vals)%P==0
                assert (vals[1]-vals[0])%P==(Ms[0]-mu)%P
                cases+=1
                # Weighted products are regrouped exactly when the effective order drops.
                D=1;D0=1
                for i in range(d):
                    f=(1-pow(xi,i,P)*x)%P
                    D0=D0*pow(f,i,P)%P
                for i in range(n):
                    D=D*pow((1-pow(xi,i,P)*x)%P,i,P)%P
                assert D==pow(D0,g,P)*pow(v,d*g*(g-1)//2,P)%P
                # Effective transition d -> d/l, including d/l=1.
                e=d//l;fac=1
                for i in range(d):
                    fac=fac*pow((1-pow(xi,i,P)*x)%P,i//e,P)%P
                raised=1
                for i in range(e):
                    raised=raised*pow((1-pow(xi,l*i,P)*pow(x,l,P))%P,i,P)%P
                assert D0==raised*pow(fac,e,P)%P
                # Defect F(d*)/(d*)^l, with (d*)^d=v^((d-1)/2)/D0.
                # Taking dth powers gives the exact equality of the root-free expressions.
                lhs=pow(pow(v,(e-1)//2,P)*pow(raised,-1,P)%P,l,P)
                rhs=pow(pow(v,(d-1)//2,P)*pow(D0,-1,P)%P,l,P)
                assert lhs*pow(rhs,-1,P)%P==pow(fac*pow(v,-((l-1)//2),P)%P,d,P)
                fr+=1
    print('finite cyclic derivative identities:',cases,'effective Frobenius defect checks:',fr)


def hensel(a,n,p,prec,x0=1):
    """Unique lift with x=x0 mod p, exact modular arithmetic."""
    x=x0%p;m=p
    assert (pow(x,n,p)-a)%p==0
    for _ in range(1,prec):
        nxt=m*p
        err=(a-pow(x,n,nxt))%nxt
        assert err%m==0
        x=(x+m*(err//m)*pow(n*pow(x,n-1,p),-1,p))%nxt
        m=nxt
    assert (pow(x,n,m)-a)%m==0
    return x


def check_tame():
    cases=0;trans=0
    for l in (5,7,11):
        N=l*l;n=l
        p=split_prime(N,2*N+1);P=p**3
        Z=hensel(1,N,p,3,root(N,p));z=pow(Z,l,P)
        def cor(d,zz,x,a):
            power=p**a;X=pow(x,power,P);theta=pow(zz,power,P)
            v=(1-pow(x,d,P))%P
            vf=(1-pow(X,d,P))%P
            R=vf*pow(v,-power,P)%P
            omega=1;O=1
            for j in range(d):
                omega=omega*pow((1-pow(zz,j,P)*x)%P,j,P)%P
                O=O*pow((1-pow(theta,j,P)*X)%P,j,P)%P
            ratio=O*pow(omega,-power,P)%P
            assert R%p==ratio%p==1
            return hensel(R,d,p,3),hensel(ratio,d,p,3)
        for x in range(1,min(p,60)):
            if pow(x,N,p)==1: continue
            for a in (0,1,2):
                hy,hz=cor(N,Z,x,a)
                _,hzs=cor(N,Z,Z*x%P,a)
                # Shift equation on the correction relative to the original Teichmuller root.
                power=p**a; X=pow(x,power,P)
                rhs=(1-X)*pow(1-x,-power,P)*pow(hy,-1,P)%P
                assert hzs*pow(hz,-1,P)%P==rhs
                cases+=1
                hyl,hzl=cor(n,z,pow(x,l,P),a)
                D=1;Df=1
                for j in range(N):
                    D=D*pow((1-pow(Z,j,P)*x)%P,j//n,P)%P
                    Df=Df*pow((1-pow(Z,power*j,P)*X)%P,j//n,P)%P
                assert hyl==pow(hy,l,P)
                assert hzl==pow(hz,l,P)*pow(D,power,P)*pow(Df,-1,P)%P
                trans+=1
    print('tame principal root corrections:',cases,'tame tower correction identities:',trans)


def check_line_and_scalar():
    lines=0
    for n in (5,7,25,49):
        for e in (1,5,7,25):
            for j in range(-2*e,2*e+1):
                s=Q(j,e)
                t=s-s.__floor__()
                t2=-s-(-s).__floor__()
                assert t+t2==int(t!=0)
                assert -1< -t <=0
                for delta in (e-1,2*e-1):
                    assert (s+Q(delta,e)).__floor__()-s>=0
                lines+=1
        for k in range(1,20):
            vals=[Q(k*((n-1)//2-i),n) for i in range(n)]
            assert min(vals)==-Q(k*(n-1),2*n)
            assert sum(vals)==0
            lines+=1
    # Distinct poles of the logarithmic derivative test with q=gamma*t^3.
    poles=0
    for k in range(1,12):
        last=Q(0)
        for m in range(1,41):
            rho=Q(m*k,3*m+1);vq=k-3*rho
            assert last<rho<Q(k,3) and vq>0 and m*vq==rho
            assert (m+1)*vq!=rho
            last=rho;poles+=1
    print('line degree and valuation checks:',lines,'scalar pole valuation tests:',poles)


if __name__=='__main__':
    check_weights();check_cyclic();check_tame();check_line_and_scalar()
