#!/usr/bin/env python3
"""Exact B6 tests: finite differences, Hasse residues, Riccati and cubic frames."""
from fractions import Fraction as Q
from math import comb, factorial, gcd
import sympy as S


def mul(a,b,N):
    z=[Q(0)]*N
    for i,x in enumerate(a[:N]):
        if x:
            for j,y in enumerate(b[:N-i]):
                if y: z[i+j]+=x*y
    return z


def inv(a,N):
    assert a[0]
    z=[1/a[0]]+[Q(0)]*(N-1)
    for i in range(1,N):
        z[i]=-sum((a[j]*z[i-j] for j in range(1,min(i+1,len(a)))),Q(0))/a[0]
    return z


def compose(a,b,N):
    assert b[0]==0
    z=[Q(0)]*N
    for x in reversed(a[:N]):
        z=mul(z,b,N);z[0]+=x
    return z


def scale(a,c): return [c*x for x in a]


def mirror(N):
    F=[Q(comb(2*n,n)**2,16**n) for n in range(N)]
    A=inv(mul([Q(1),Q(-1)],mul(F,F,N),N),N)
    J=[Q(1)]
    for n in range(1,N):
        J.append(sum((A[j]*J[n-j] for j in range(1,n+1)),Q(0))/n)
    assert all(x.denominator & (x.denominator-1)==0 for x in J)
    return F,A,J


def check_finite_differences():
    # Use truncated s-series with a second, formal relative increment d.
    # P_i(s,d)=(1+i*d)J(s(1+i*d))/J(s). Multiply powers in d modulo d^(j+1).
    N=12; F,A,J=mirror(N); unit=inv(J,N)
    one=[[Q(1)]+[Q(0)]*(N-1)]
    count=0
    for j in range(1,6):
        def dm(P,R):
            T=[[Q(0)]*N for _ in range(j+1)]
            for k,row in enumerate(P[:j+1]):
                for l,row2 in enumerate(R[:j+1-k]):
                    T[k+l]=[x+y for x,y in zip(T[k+l],mul(row,row2,N))]
            return T
        def di(P):
            # constant d-coefficient is one; inverse geometric series.
            X=[[Q(0)]*N]+P[1:]; Z=one; term=one
            for k in range(1,j+1):
                term=dm(term,X)
                Z=[[(Z[i][n] if i<len(Z) else 0)+(-1)**k*term[i][n]
                    for n in range(N)] for i in range(j+1)]
            return Z
        out=one
        for i in range(j+1):
            # coefficient d^k of (1+i*d)J(s(1+i*d))
            P=[mul([J[n]*comb(n+1,k)*i**k if k<=n+1 else Q(0)
                      for n in range(N)],unit,N) for k in range(j+1)]
            assert P[0]==one[0]
            e=(-1)**(j-i)*comb(j,i)
            if e<0: P=di(P)
            for _ in range(abs(e)): out=dm(out,P)
        assert out[0]==one[0]
        assert all(not x for row in out[1:j] for x in row)
        # s^j d^j L/ds^j, with L=log(s)+sum A_n s^n/n.
        expected=[Q((-1)**(j-1)*factorial(j-1))]+[
            A[n]*prod_range(n-j+1,n-1) if n>=j else Q(0)
            for n in range(1,N)]
        assert out[j]==expected,(j,out[j],expected)
        count+=(j+1)*N
    print('finite-difference exact series coefficients:',count)


def prod_range(a,b):
    x=1
    for n in range(a,b+1): x*=n
    return x


def check_hasse_symbols():
    # R_{j+1}=s R_j' + (s H'/mH-j)R_j, R_1=1/(1-s).
    # Work in truncated power series over GF(p), verify leading symbol is nonzero.
    checks=0
    for p in (5,7,11,13,17,19,23,29,31):
        m=(p-1)//2; N=p+1
        H=[comb(m,i)**2%p for i in range(m+1)]
        H0=[Q(x) for x in H]
        # modular power series inverse
        hi=[1]+[0]*(N-1)
        for n in range(1,N):
            hi[n]=-sum(H[i]*hi[n-i] for i in range(1,min(n+1,len(H))))%p
        dH=[(i+1)*H[i+1]%p for i in range(len(H)-1)]
        D=[int(x)%p*pow(m,-1,p)%p for x in mul(dH,hi,N)]
        R=[1]*N
        for j in range(1,p):
            assert R[0]==(-1)**(j-1)*factorial(j-1)%p and R[0]!=0
            T=[int(x)%p for x in mul(R,D,N)]
            R=[((n-j)*R[n]+(T[n-1] if n else 0))%p for n in range(N)]
            checks+=1
    print('nonzero Hasse derivative symbol checks:',checks)


def check_cubic():
    z,s=S.symbols('z s'); f=z*(z+2)**3/(1+2*z)**3;g=z**3*(z+2)/(1+2*z);m=1+2*z
    P=(1-2*s)/(s*(1-s));Q0=-1/(4*s*(1-s))
    def eq(r):
        return S.factor(P.subs(s,r)*S.diff(r,z)-S.diff(r,z,2)/S.diff(r,z)),S.factor(Q0.subs(s,r)*S.diff(r,z)**2)
    Pf,Qf=eq(f);Pg,Qg=eq(g)
    assert S.cancel(Pf-Pg+2*S.diff(m,z)/m)==0
    assert S.cancel(Qf-Qg+Pg*S.diff(m,z)/m-2*(S.diff(m,z)/m)**2+S.diff(m,z,2)/m)==0
    Bf=S.cancel(f*(1-f)/S.diff(f,z));Bg=S.cancel(g*(1-g)/S.diff(g,z))
    assert S.cancel(Bg/(Bf*m*m)-S.Rational(1,3))==0
    assert S.cancel(Bf*S.diff(m,z)+z*(z-1)*(z+1)*(z+2)/(1+2*z)**2)==0
    assert S.cancel(Bf*m/Bg-3/(1+2*z))==0
    N=22; F,A,J=mirror(N)
    def ser(r): return [Q(S.expand(S.series(r,z,0,N).removeO()).coeff(z,i)) for i in range(N)]
    # Expand once instead of repeatedly using the helper.
    fpoly=S.series(f,z,0,N).removeO().expand();gpoly=S.series(g,z,0,N).removeO().expand()
    fs=[Q(fpoly.coeff(z,i)) for i in range(N)];gs=[Q(gpoly.coeff(z,i)) for i in range(N)]
    assert compose(F,fs,N)==mul([Q(1),Q(2)],compose(F,gs,N),N)
    q=[Q(0)]+J[:-1]; qf=compose(q,fs,N); qg=compose(q,gs,N)
    assert mul(mul(qf,qf,N),qf,N)==scale(qg,256)
    b,p,log2=S.symbols('b p log2'); KL=S.Matrix([[1,8*log2/3],[0,S.Rational(1,3)]]);KP=S.Matrix([[1,b],[0,p]])
    assert (KL*KP-KP*KL).subs(b,-4*(p-1)*log2).applyfunc(S.simplify)==S.zeros(2)
    print('cubic ODE, gauge, normalization identities and period/mirror coefficients:',2*N)


def check_riccati():
    a,b,c,d,p,q,h,r=S.symbols('a b c d p q h r',nonzero=True)
    W=d-b*r
    # h denotes tau'/q(tau).  C'=A C-h C E_12-(tau'/4) C E_21.
    db=d/q-a*h;dd=b/4-c*h;dr=S.Rational(1,4)-r*r/q
    actual=dd-db*r-b*dr
    pred=W*W/(b*q)+(-d/(b*q)-a*h/b)*W+p*h/b
    assert S.factor(actual-pred).subs(p,a*d-b*c).simplify()==0
    # Distinct signed powers give four distinct Laurent exponents.
    checks=0
    for n in range(-10,11):
        for m in range(-10,11):
            if not n or not m or abs(n)==abs(m): continue
            g=gcd(abs(n),abs(m));assert len({m//g,-m//g,n//g,-n//g})==4
            checks+=1
    print('Riccati identity and distinct-power checks:',checks)


def check_collar_bound():
    # Rational valuation inequalities used for the explicit 3-adic collar.
    eps=Q(1,32)
    assert -1+2*eps<0 and -1+2*eps<-3*eps
    assert -1+5*eps<-3*eps and -1+8*eps<Q(-1,2)
    print('exact strict collar exponent inequalities: 4')


if __name__=='__main__':
    check_finite_differences();check_hasse_symbols();check_cubic();check_riccati();check_collar_bound()
