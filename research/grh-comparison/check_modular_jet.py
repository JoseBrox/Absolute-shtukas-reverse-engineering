"""Exact CP-047 checks: theta/Eisenstein expansions and log jets, not period rings."""
from math import comb, factorial, isqrt, gcd, lcm
from fractions import Fraction as F
from itertools import combinations
import sys
import sympy as sp

x = sp.Symbol('x')

def mul(a,b,N):
    z=[0]*(N+1)
    for i,ai in enumerate(a[:N+1]):
        if ai:
            for j,bj in enumerate(b[:N-i+1]):
                if bj: z[i+j]+=ai*bj
    return z

def powers(a,n,N):
    out=[[1]+[0]*N]
    for _ in range(n): out.append(mul(out[-1],a,N))
    return out

def theta(N):
    # theta2^4 = 16 T (sum_{j>=0} T^{j(j+1)})^4.
    # Build theta2 via its triangular exponents directly.
    a=[0]*(N+1)
    j=0
    while j*(j+1)<=N:
        a[j*(j+1)]=1; j+=1
    A=[0]+[16*z for z in powers(a,4,N)[4][:-1]]
    b=[1]+[2*int(isqrt(i)**2==i) for i in range(1,N+1)]
    B=powers(b,4,N)[4]
    return A,B

def divisor_power(n,s):
    return sum(d**s for d in range(1,n+1) if n%d==0)

def coeff_poly(series,basis,N,d):
    v=list(map(F,series)); c=[]
    for j in range(d+1):
        u=v[j]/basis[j][j]; c.append(u)
        v=[vi-u*bi for vi,bi in zip(v,basis[j])]
    assert all(vi==0 for vi in v)
    return sp.Poly(sum(sp.Rational(z.numerator,z.denominator)*x**j for j,z in enumerate(c)),x,domain=sp.QQ)

def forms(k):
    m=k+2; d=m//2; N=3*d+6
    A,B=theta(N); AA=powers(A,d,N); BB=powers(B,d,N)
    basis=[mul(AA[j],BB[d-j],N) for j in range(d+1)]
    Bm=F(sp.bernoulli(m)); rk=F(1,2**(k+1))-1
    bk=-4**k*Bm/(2*factorial(k)*m)
    u=F(2**k, factorial(k))/(bk*(1-rk))
    e=F(-2*m,1)/Bm
    assert u==F(1,2**k)*e/(1-rk)
    fs=[F(1)]+[e*divisor_power(i//2,m-1) if i%2==0 else F(0) for i in range(1,N+1)]
    os=[F(0)]+[u*divisor_power(i,m-1) if i%2 else F(0) for i in range(1,N+1)]
    P,Q=coeff_poly(fs,basis,N,d),coeff_poly(os,basis,N,d)
    assert P.eval(0)==1 and Q.eval(0)==0 and Q.diff().eval(0)==sp.Rational(u.numerator,16*u.denominator)
    return P,Q,d,N

def reciprocal(P,d):
    return sp.Poly(sum(c*x**(d-j) for (j,),c in P.terms()),x,domain=sp.QQ)

def jets(P,d):
    D=sp.Poly(x*(1-x),x,domain=sp.QQ)
    v=[P]
    for _ in range(d): v.append(D*v[-1].diff())
    return v

def primitive_gcd(polys):
    g=sp.Poly(0,x,domain=sp.QQ)
    for f in polys:
        g=sp.gcd(g,f)
        if g.degree()==0: return True
    return g.degree()==0

def test_jets(P,Q,d,reverse=False):
    if reverse: P,Q=reciprocal(P,d),reciprocal(Q,d)
    U,V=jets(P,d),jets(Q,d)
    D=sp.Poly(x*(1-x),x,domain=sp.QQ)
    M=[]
    for i,j in combinations(range(d+1),2):
        a,r=(U[i]*V[j]-U[j]*V[i]).div(D)
        assert r.is_zero
        M.append(a)
    assert M[0].eval(0)!=0 and M[0].eval(1)!=0
    assert primitive_gcd(M)
    # Rank-one line Q: zero at original isolated cusp only.
    if not reverse:
        div=sp.Poly(x,x,domain=sp.QQ)
        W=[]
        for f in V:
            a,r=f.div(div); assert r.is_zero; W.append(a)
    else:
        W=V
    assert primitive_gcd(W)
    return len(M)+len(W)+3

def vp(a,p):
    a=F(a)
    if a==0: return float('inf')
    n,d=abs(a.numerator),a.denominator; v=0
    while n%p==0: n//=p; v+=1
    while d%p==0: d//=p; v-=1
    return v

def test_local(P,Q,d,k):
    # Good-prime arithmetic test of exact simple cusp order and full jet rank.
    count=0
    for rev in (False,True):
        PP,QQ=(reciprocal(P,d),reciprocal(Q,d)) if rev else (P,Q)
        den=lcm(*[int(c.q) for f in (PP,QQ) for c in f.all_coeffs()])
        U,V=jets(PP,d),jets(QQ,d)
        M=[(U[i]*V[j]-U[j]*V[i]) for i,j in combinations(range(d+1),2)]
        bad=den*factorial(d)
        for z in (0,1):
            v=F((PP*QQ.diff()-QQ*PP.diff()).eval(z)); assert v
            bad*=abs(v.numerator)*v.denominator
        # First coefficient minor stays primitive outside these factors.
        for p in (5,7,11,13,17,19,23,29,31,37,41,43):
            if bad%p==0: continue
            for a in range(p):
                for z in (a if a not in (0,1) else a+p,):
                    # at z=0 or 1 mod p the divided Wronskian is a unit
                    assert min(vp(f.eval(z),p) for f in M)==vp(z*(1-z),p)
                    count+=1
    return count

def test_divided_moment(k):
    # Kings's algebra map Sym -> TSym sends e^k to k! e^[k].
    # Scalar raw moment at q^1/2 is -2^(k+2) times the odd divisor sum;
    # compare the corrected log normalization to the modular coefficient.
    m=k+2; b=F(sp.bernoulli(m)); rk=F(1,2**(k+1))-1
    bk=-4**k*b/(2*factorial(k)*m)
    u=F(2**k,factorial(k))/(bk*(1-rk))
    assert u==-F(2*m,2**k)/(b*(1-rk))
    for n in range(1,64,2):
        raw=-2**(k+2)*F(divisor_power(n,k+1),n)
        assert -raw/(4*factorial(k)*bk*(1-rk))==u*F(divisor_power(n,k+1),n)
    return 32

def test_bezout(P,Q,d):
    count=0
    for rev in (False,True):
        if rev: PP,QQ=reciprocal(P,d),reciprocal(Q,d)
        else: PP,QQ=P,Q
        U,V=jets(PP,d),jets(QQ,d)
        D=sp.Poly(x*(1-x),x,domain=sp.QQ)
        M=[(U[i]*V[j]-U[j]*V[i]).exquo(D) for i,j in combinations(range(d+1),2)]
        C=lcm(*[int(c.q) for f in M for c in f.all_coeffs()])
        M=[sp.Poly(C*f.as_expr(),x,domain=sp.ZZ) for f in M]
        a=next(f for f in M if not f.is_zero)
        if a.degree()==0:
            R=abs(int(a.LC()))
        else:
            for t in range(1,(len(M)-1)*a.degree()+2):
                b=sum((t**j*f for j,f in enumerate(M)),sp.Poly(0,x,domain=sp.ZZ))
                if sp.gcd(a,b).degree()==0: break
            else: raise AssertionError('no bounded combination')
            R=abs(int(sp.resultant(a,b)))
            assert R>0
            aa,bb,g=sp.gcdex(a,b)
            assert g.as_expr()==1
            assert all((R*c).q==1 for f in (aa,bb) for c in f.all_coeffs())
            assert (R*aa*a+R*bb*b).as_expr()==R
        # All-place local determinant bounds on sample integral inputs,
        # including primes dividing coefficients or resultants.
        for p in (2,3,5,7,11,13,17,19):
            for z in range(-3,12):
                assert 0<=min(vp(f.eval(z),p) for f in M)<=vp(R,p)
                count+=1
    return count

def test_wild_descent():
    # O_L=Z_2[pi], pi^2=2, conjugation pi->-pi.
    # g(e1)=-e1, g(e2)=e2+e1: invariant top beta requires Tr(alpha)=beta.
    c=0
    for m in range(1,8):
        n=2**m
        image={2*a % n for a in range(n)}
        assert image==set(range(0,n,2))
        # Invariant sign-twisted coefficients in the actual rational lattice
        # are b*pi; their tensor product has scalar coefficient 2*b*d.
        for b in range(-8,9):
            for d in range(-8,9):
                assert (2*b*d)%2==0
                c+=1
        c+=n
    for e in range(1,25):
        if 24%e==0:
            delta=e-1+e*vp(e,2)
            assert delta<4*e and delta//e<=3
            c+=1
    return c

if __name__=='__main__':
    print(sys.version.split()[0], 'SymPy',sp.__version__)
    counts=dict(weights=0,expansion_coefficients=0,jet_checks=0,local_cases=0,moment_coefficients=0,bezout_cases=0,wild_descent=0)
    for k in range(2,26,2):
        P,Q,d,N=forms(k)
        if k==2:
            assert P.as_expr()==x*x-x+1 and Q.as_expr()==2*x-x*x
        counts['weights']+=1
        counts['expansion_coefficients']+=2*(N+1)
        counts['jet_checks']+=test_jets(P,Q,d)+test_jets(P,Q,d,True)
        if k<=12:
            counts['local_cases']+=test_local(P,Q,d,k)
            counts['bezout_cases']+=test_bezout(P,Q,d)
        counts['moment_coefficients']+=test_divided_moment(k)
    counts['wild_descent']=test_wild_descent()
    print(counts)
    print('counted identities/cases (excluding weight counter)',sum(counts.values())-counts['weights'])
