#!/usr/bin/env python3
"""CP-H11 exact diagnostic checks, not a proof by exhaustive enumeration.
Python 3.13.5, SymPy 1.14.0. No huge factorization or stable field computation.
"""
from fractions import Fraction as F
from math import gcd, prod, comb
from itertools import product, permutations
import sympy as sp


def val(n,p):
    n=abs(int(n)); assert n
    v=0
    while n%p==0:n//=p;v+=1
    return v


def ceil(q):
    return -((-q.numerator)//q.denominator)


def check_dyadic():
    X,Y,a,b=sp.symbols('X Y a b');A=b-a
    P=3*X**4+4*A*X**3-6*a*b*X**2-a*a*b*b
    assert sp.expand(P-3*(X*X-a*b)**2-4*A*X**3+4*a*a*b*b)==0
    cases=0
    # The ten actual AHE34 residue classes, with many odd perturbations.
    for k in (1,2,3):
        mod=8 if k<3 else 16
        for a0 in range(3,mod,4):
            for b0 in range(1,mod):
                if val(b0,2)!=k:continue
                for A0,B0 in product(range(-2,3),repeat=2):
                    aa=a0+mod*A0;bb=b0+mod*B0
                    if aa==0 or bb==0:continue
                    coeff=sp.Poly(P.subs({a:aa,b:bb}),X)
                    # Single Newton segment with root valuation k/2.
                    assert val(coeff.nth(0),2)==2*k and val(coeff.nth(4),2)==0
                    assert all(val(coeff.nth(i),2)>F(2*k)-F(k*i,2) for i in (2,3))
                    lam=F(k+2,3)
                    if k%2:
                        v=1+F(3*k,4)
                        assert v.denominator==4 and 2*lam>v
                    else:
                        Q=sp.Poly(sp.cancel(coeff.as_expr().subs(X,2*(Y+1))/16),Y)
                        assert val(Q.nth(0),2)==1 and val(Q.nth(4),2)==0
                        assert all(Q.nth(i)%2==0 for i in (1,2,3))
                        assert lam-1>F(1,4)
                    cases+=1
    print('dyadic quartic disk / translated Newton polygon cases',cases)
    # Construct one actual rational quartic tensor in each low-dyadic class.
    # Use a signed reference triple a=-1, b=-2^k, c=a+b.
    # Coefficients approximate monic P(-X)/3 at 2; at odd primes use full-depth
    # congruence to the prescribed raw node coefficient polynomial.
    for k in (1,2,3):
        aa,bb=-1,-2**k;cc=aa+bb
        # use the actual reference representative a0,b0 modulo 8 or 16
        mod=8 if k<3 else 16;a0=aa%mod;b0=bb%mod
        ref=sp.Poly(sp.cancel(P.subs({X:-X,a:a0,b:b0})/3),X)
        two=2**ceil(4*F(k+2,3))
        primes=sorted(set(sp.factorint(abs(aa*bb*cc)))-{2})
        coeffs=[]
        for i in range(4):
            c=F(ref.nth(i));r=c.numerator*pow(c.denominator,-1,two)%two;M=two
            for p in primes:
                rp=0 if aa*bb%p==0 else -aa
                s=sp.Poly((X-rp)**4,X).nth(i);mp=p**4
                r+=M*((int(s)-r)*pow(M,-1,mp)%mp);M*=mp
            coeffs.append(r)
        f=sp.Poly(X**4+sum(c*X**i for i,c in enumerate(coeffs)),X)
        assert all((F(f.nth(i))-F(ref.nth(i))).numerator%two==0 for i in range(4))
        for p in primes:
            rp=0 if aa*bb%p==0 else -aa
            g=sp.Poly(f.as_expr().subs(X,X+rp),X)
            assert all(g.nth(i)%p**4==0 for i in range(4))
        assert f.is_irreducible
        print('rational quartic coefficient CRT, k=',k,'coefficients',f.all_coeffs(),'odd support',primes)


def principal_log(q,mod):
    # Bounded exact discrete log for diagnostic moduli, base 4.
    n=mod//3;r=1
    for j in range(n):
        if r==q%mod:return j
        r=r*4%mod
    raise AssertionError('not a principal unit')


def check_prescribed_depth():
    count=0
    for k,q1 in [(1,7),(2,13),(3,73),(5,97)]:
        qs=[q1]+[q for q in (7,13,19,31,37,43) if q!=q1][:3]
        assert len(set(qs))==4 and all(q%3==1 and sp.isprime(q) for q in qs)
        for n in range(2,9):
            mod=3**n;M=mod//3;D=2**(k+1)
            logs=[principal_log(q,mod) for q in qs]
            pivot=next(i for i,l in enumerate(logs) if gcd(l,M)==1)
            rows=[];v=[0]*4;v[pivot]=M;rows.append(v)
            for i,l in enumerate(logs):
                if i==pivot:continue
                v=[0]*4;v[i]=1;v[pivot]=-l*pow(logs[pivot],-1,M)%M;rows.append(v)
            B=sp.Matrix(rows);assert abs(B.det())==M
            C=B.lll();assert abs(C.det())==M
            assert all(sum(int(C[i,j])*logs[j] for j in range(4))%M==0 for i in range(4))
            base=sp.Matrix([[M,0,0,0]]);rat=base*C.inv()
            t=base-D*sp.Matrix([[round(F(c)/D) for c in rat]])*C
            u=[int(i) for i in t]
            assert all(t[i]==u[i] for i in range(4))
            assert (u[0]-M)%D==0 and all(i%D==0 for i in u[1:])
            assert sum(i*l for i,l in zip(u,logs))%M==0
            A=prod(p**max(0,i) for p,i in zip(qs,u));B0=prod(p**max(0,-i) for p,i in zip(qs,u))
            H,L=max(A,B0),min(A,B0);R=H-L
            assert gcd(A,B0)==1 and R>0 and val(R,2)==k and val(R,3)>=n
            count+=1
            if n==8:print('prescribed depth',k,'n',n,'vector',u,'H bit length',H.bit_length(),'v3(R)',val(R,3))
    print('actual principal-unit kernel / dyadic class checks',count)


def check_newton_perturbations():
    count=0
    for k in (3,5,7,11):
        for m in range(2,65):
            for j in range(1,m):
                t=F(j,m)
                if t>1-F(1,k):continue
                c=ceil(k*t);assert 1<=c<k and gcd(c,k)==1
                for i in range(1,k):
                    d=ceil(F(i*c,k));assert d>=ceil(i*t) and d<=i
                    assert F(d)>F(i*c,k)
                    if i==1:assert d==ceil(t)==1
                assert c+1<=k
                count+=1
    print('prime-degree Newton modification valuation / precision cases',count)


def check_output():
    z,x,E,O=sp.symbols('z x E O')
    f=z**3+3*x*x*z;g=3*z*z+x*x
    assert sp.expand(27*f*f-(g-x*x)*(g+8*x*x)**2)==0
    assert sp.cancel(3*f/(g+8*x*x)-z)==0
    count=0
    for m in range(2,50):
        for j in range(1,m):
            c2=ceil(F(2*j,m));c3=ceil(F(3*j,m))
            d=min(2*c3,3*c2);assert d>=2 and d<=6
            if 3*j>2*m:assert d==6
            # constant a belongs to the actual degree-one reduced ideal.
            assert c2<=2 and c3<=3
            count+=1
    print('cubic divided-output elimination identity and conductor tests',count)
    f4=z**4+6*x*x*z*z+x**4;g4=4*z*(z*z+x*x)
    C=f4+24*x**4;A=g4*g4+64*x*x*(f4-x**4)
    assert sp.expand(A-16*C*z*z)==0
    assert sp.expand(A*A+96*x*x*C*A-256*C*C*(f4-x**4))==0
    assert sp.cancel(g4/(4*(A/(16*C)+x*x))-z)==0
    count=0
    for m in range(2,50):
        for j in range(1,m):
            c3=ceil(F(3*j,m));c4=ceil(F(4*j,m))
            mu=min(2*c3,2+c4);d=min(2*mu,3*c4)
            assert d>=3 and d<=12 and 2+c4+mu>=2*mu
            if 4*j>3*m:assert d==12
            count+=1
    print('quartic divided-output elimination identity and conductor tests',count)


def check_pressure():
    weights=sorted({F(j,m) for m in range(2,9) for j in range(1,m)})
    count=0
    for k in range(1,6):
        for i,t1 in enumerate(weights):
            x=[(l-ceil(l*t1),l) for l in range(k+1)]
            for t2 in weights[i:]:
                y=[(l-ceil(l*t2),l) for l in range(k+1)]
                assert all(y[l][0]<=x[l][0] and y[l][1]==x[l][1] for l in range(k+1))
                clear=max(x[l][0]-y[l][0] for l in range(k+1))
                # exact reverse matching with common clearing via exhaustive permutations
                best=min(max(0,max(max(x[p[l]][j]-y[l][j] for j in (0,1)) for l in range(k+1))) for p in permutations(range(k+1)))
                assert best==clear
                count+=1
    print('actual aligned Hodge weight / exact common clearing comparisons',count)


def check_rational_control():
    # Pinned exact CP-H09 intervals, not a new AGM run.
    N=53130;Slo,Shi=F('0.004606597446'),F('0.004606597447')
    xlo,xhi=F('0.069034591018'),F('0.069034591019')
    assert 6*Shi<xlo
    # S_3 >= sqrt(3) S. Perturb pure cube by N^2 w^3.
    # Ratio <= 1+(S^2+S^4/3)/2+x^3/(N*S), since sqrt(3)>1.
    excess=(Shi**2+Shi**4/3)/2+xhi**3/(N*Slo)
    assert excess<F(13,10**6)
    assert sp.factorint(N)=={2:1,3:1,5:1,7:1,11:1,23:1}
    X=sp.symbols('X');f=sp.Poly(X**3-N*N,X);g=sp.Poly(X**3-N,X)
    assert f.is_irreducible and g.is_irreducible
    # Independent exact maximal-order computation in this small cubic.
    from sympy.polys.numberfields import round_two
    _,disc=round_two(g)
    assert disc==-27*N*N and sp.discriminant(f)==disc*N*N
    print('CP-H09 cubic control: ratio < 1.000013, field discriminant',disc,
          'extracted polynomial discriminant',sp.discriminant(f),'index',N)

if __name__=='__main__':
    check_dyadic();check_prescribed_depth();check_newton_perturbations();check_output();check_pressure();check_rational_control()
