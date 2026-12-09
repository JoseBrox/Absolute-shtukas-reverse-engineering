"""CP-065: exact algebra and finite p-adic calibration; no period-stack computation.
Python 3.13, SymPy 1.14 (polynomial gcd only, also used for jet identities).
"""
from fractions import Fraction as Q
from math import comb
from itertools import product
import sympy as S

PRIMES = (2,3,5,7,11,13,17,19,23,29,31)
x = S.Symbol('x')
a = S.Poly(x*(1-x), x)

def vp(z,p):
    if z == 0: return float('inf')
    z=abs(z); v=0
    while z%p==0: z//=p; v+=1
    return v

def modq(z,p,N):
    z=Q(z); m=p**N
    assert z.denominator%p!=0
    return z.numerator*pow(z.denominator,-1,m)%m

def poly_power_mod(b,n,g):
    out=S.Poly(1,x,domain=S.QQ)
    while n:
        if n&1: out=(out*b).rem(g)
        n//=2
        if n: b=(b*b).rem(g)
    return out

def strict_and_jets():
    gcds=jets=0
    for p in PRIMES:
        X=S.Poly(x,x,domain=S.QQ); Y=1-X
        g=(1-X**p-Y**p).monic()
        u,v=poly_power_mod(X,p,g),poly_power_mod(Y,p,g)
        for _ in range(p+1):
            u=poly_power_mod(u,p,g); v=poly_power_mod(v,p,g)
            h=g.gcd(1-u-v).monic()
            if h==g: break
            g=h;u=u.rem(g);v=v.rem(g)
        e=0 if p in (2,3) else 2 if p%6==1 else 1
        expect=S.Poly(x*(x-1)*(x*x-x+1)**e,x,domain=S.QQ)
        assert g==expect,(p,g,expect)
        gcds+=1
        for r in range(1,4):
            n=p**r
            if n>1000: continue
            P=S.Poly(x,x); Y=1-P
            F=1-P**n-Y**n
            D=lambda f:a*f.diff()
            U=P**n+Y**n-n*a*(P**(n-2)+Y**(n-2))
            assert D(D(F))==n*a*U
            assert all(int(c)%p==0 for c in (U-1).all_coeffs())
            jets+=1
    print('strict p-saturated quotient gcds:',gcds,'; prime-power jet identities:',jets)

def split(z,p):
    z=Q(z); d=vp(z.numerator,p)-vp(z.denominator,p)
    return d,z/(Q(p)**d)

def principal_log(z,p,N):
    # z represents u-1, with u principal (1+4 Z_2 at two).
    m=p**N; assert z%p==0 and (p!=2 or z%4==0)
    ans=0
    for j in range(1,2*N+2):
        e=vp(j,p); q=p**e
        num=pow(z,j,m*q)
        assert num%q==0
        ans+=(1 if j%2 else -1)*(num//q)*pow(j//q,-1,m)
    return ans%m

def log_unit(u,p,N):
    m=p**N; u=modq(u,p,N)
    assert u%p
    if p==2:
        return principal_log((u if u%4==1 else -u)-1,p,N)
    return principal_log(pow(u,p-1,m)-1,p,N)*pow(p-1,-1,m)%m

def nome(p,lam,N):
    # lambda=16*t*prod((1+t^(2j))/(1+t^(2j-1)))^8.
    d,u=split(Q(lam)/16,p); assert d>0
    m=p**N; u=modq(u,p,N); z=u
    def f(t):
        v=1
        for j in range(1,(N//d+2)//2+2):
            if (2*j-1)*d>=N: break
            v=v*(1+pow(t,2*j,m))*pow(1+pow(t,2*j-1,m),-1,m)%m
        return v
    for _ in range(N+2):
        v=u*pow(f(p**d*z%m),-8,m)%m
        if v==z: return d,z
        z=v
    raise AssertionError('nome inversion did not stabilize')

def mismatch(p,lam,N):
    # D = d0 log(t1) - d1 log(t0), with t the half-nome.
    lam=Q(lam); d,u=split(lam,p)
    b=lam**p; c=1-(1-lam)**p
    d0,t0=nome(p,b,N); d1,t1=nome(p,c,N)
    assert (d0,d1)==((p*d,d+1) if p!=2 else (2*d-4,d-3))
    m=p**N; L=log_unit(16,p,N) if p!=2 else 0
    D=(d0*log_unit(t1,p,N)-d1*log_unit(t0,p,N))%m
    z=log_unit(u,p,N)
    lead=(-p*z-((p-1)*d-1)*L) if p!=2 else 2*z
    assert (D-lead)%p**min(N,d+1 if p!=2 else d)==0
    return D

def matching_tests():
    cases=0
    for p,ds,m in [(3,range(1,6),3),(5,range(1,7),3),(7,(1,2,6,7),3),(11,(1,2,10,11),2),(2,(5,6,7,10),5)]:
        N=m+1
        for d in ds:
            roots=[];L=log_unit(16,p,N) if p!=2 else 0
            for u in range(1,p**m):
                if u%p==0: continue
                if mismatch(p,p**d*u,N)==0: roots.append(u)
                cases+=1
            if p==2: assert sorted(u%4 for u in roots)==[1,3],(d,roots)
            else:
                expect=list(range(1,p)) if (((p-1)*d-1)*L)%p**2==0 else []
                assert sorted(u%p for u in roots)==expect,(p,d,roots)
    # At Wieferich primes, lift two residue branches by a single Newton digit.
    rare=0
    for p in (1093,3511):
        assert log_unit(16,p,3)%p**2==0
        for u in (1,p-1):
            for k in (1,2):
                D=mismatch(p,p*u,k+2)
                assert D%p**(k+1)==0
                u+=p**k*((D//p**(k+1))*u%p)
            assert mismatch(p,p*u,4)==0
            rare+=1
    marks=((2,Q(96,215)),(3,Q(96,215)),(5,Q(215,96)),(7,Q(119,215)),(17,Q(119,215)),(43,Q(215,96)))
    result=[]
    for p,t in marks:
        D=mismatch(p,t,7); result.append((p,vp(D,p)))
    assert result==[(2,3),(3,1),(5,1),(7,1),(17,1),(43,1)]
    print('Tate half-nome unit cases:',cases,'; Wieferich branches:',rare,'; marked mismatch valuations:',result)

def mm(A,B):return [[sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
def taylor_tests():
    N=6; cases=0
    for p in (3,5,7,11,13):
        m=p**N
        for X in range(2,p):
            for lift in (0,p):
                t=X+lift;y=t**p;delta=1-(1-t)**p-y
                s=vp(delta,p)
                coeff=[]
                for n in range(2*N):
                    A=Q((-1)**n,2*(y-1)**(n+1)); B=Q((-1)**n,2*y**(n+1))
                    coeff.append([[-A,-A],[A-B,A]])
                T=[[[Q(1),Q(0)],[Q(0),Q(1)]]]
                for n in range(2*N):
                    terms=[mm(T[j],coeff[n-j]) for j in range(n+1)]
                    T.append([[sum(M[i][k] for M in terms)/(n+1) for k in range(2)] for i in range(2)])
                M=[[sum(modq(A[i][j]*delta**n,p,N) for n,A in enumerate(T))%m for j in range(2)] for i in range(2)]
                assert (M[0][0]*M[1][1]-M[0][1]*M[1][0])%m==1
                assert min(vp(M[1][0],p),N)==min(s,N)
                if s<N: assert (M[1][0]//p**s-modq(Q(delta//p**s,2*y*(y-1)),p,1))%p==0
                cases+=1
    # Filtration leakage: all monomial crossings through grade j.
    checks=0
    for p,s in product((2,3,5,7,11),(1,2,4)):
        for r in range(1,65):
            for i in range(1,r+1):
                for j in range(r-i+1,r+1):
                    assert vp(comb(r,i),p)+i*s>=vp(j,p)+s
                    checks+=1
    print('good-chart Taylor matrices:',cases,'; symmetric Hodge leakage inequalities:',checks)

def finite_real_and_galois():
    from math import gcd,prod
    # CB72 character signatures in the order (-1,mu,lambda).
    for p,sig in [(19,(1,0,0)),(61,(0,1,0))]:
        assert S.isprime(p)
        assert tuple(int(pow(q%p,(p-1)//2,p)==p-1) for q in (-1,25585,1290))==sig
    # All lifts mod 8 of the specified two mod-four matrices have this commutator.
    A=[[3,0],[0,1]]; B=[[1,2],[0,1]]
    for av,bv in product(product(range(2),repeat=4),repeat=2):
        aa=[[A[i][j]+4*av[2*i+j] for j in range(2)] for i in range(2)]
        bb=[[B[i][j]+4*bv[2*i+j] for j in range(2)] for i in range(2)]
        ab=mm(aa,bb);ba=mm(bb,aa);target=mm([[1,4],[0,1]],ba)
        assert all((ab[i][j]-target[i][j])%8==0 for i in range(2) for j in range(2))
    count=0
    for c in range(2,151):
        for A in range(1,c):
            B=c-A
            if gcd(A,B)>1:continue
            # Hessian on true relation and the integral unit-ball index.
            q=Q(1,A*B*c)
            for u,v in [(1,0),(0,1),(3,-2),(A,B)]:
                lhs=Q(u*u,A)+Q(v*v,B)-Q((u+v)**2,c)
                assert lhs==(B*u-A*v)**2*q
            fac=S.factorint(A*B*c)
            J=prod(p**((d+1)//2) for p,d in fac.items())
            Rodd=prod(p for p,d in fac.items() if d%2)
            assert J*J==A*B*c*Rodd
            count+=1
    print('noncommuting Frobenius lift pairs:',256,'; primitive Hessian tests:',count)

if __name__=='__main__':
    strict_and_jets();matching_tests();taylor_tests();finite_real_and_galois()
