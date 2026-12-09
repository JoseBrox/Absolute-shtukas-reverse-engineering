"""Exact finite tests for RA149--156. No global Selmer/prismatic computation."""
from fractions import Fraction
from itertools import product
from math import comb, factorial, gcd, prod
import sympy as sp


def vp(a, p):
    if not a:
        return 10**9
    a = abs(a); n = 0
    while a % p == 0:
        a //= p; n += 1
    return n


def primes_to(n):
    s = bytearray(b'\x01')*(n+1); s[:2] = b'\x00\x00'
    for i in range(2, int(n**.5)+1):
        if s[i]:
            s[i*i::i] = b'\x00'*((n-i*i)//i+1)
    return [i for i in range(n+1) if s[i]]


def digit(q, p):
    if p == q:
        return 0
    if p == 2:
        return ((q*q-1)//8) % 2
    return -((pow(q,p-1,p*p)-1)//p) % p


def frame_and_marks():
    ps = primes_to(100000)
    # Two positive integers sharing a prime of exponent one.
    assert all(digit(2,p) or (digit(2,p)+digit(3,p))%p for p in ps)
    n = 0
    b0, r = Fraction(-4,189), Fraction(-31,32)
    beta, alpha = 1/(b0*(1+2*r)), 1/(b0*(1-r))
    assert (beta,alpha) == (Fraction(252,5),-24)
    for c in range(33,241):
        for a in range(2,(c+1)//2):
            b = c-a
            if gcd(a,b)!=1: continue
            v=(a,b,-c)
            for i in range(3):
                row=[b0*((1-r)*int(i==j)+r) for j in range(3)]
                R=(beta*sum(row),alpha*sum(t*z for t,z in zip(row,v)))
                assert R==(1,v[i])
                assert R[0]*alpha*v[i]-R[1]*beta==(alpha-beta)*v[i]!=0
                assert R[0]*v[i]-R[1]==0
                n+=1
    return len(ps),n


def comps(n,r):
    if r==1:
        yield (n,); return
    for a in range(n+1):
        for b in comps(n-a,r-1): yield (a,)+b


def gradients():
    n=0
    for k in range(1,9):
        for r in range(2,5):
            tors=[]
            for a in comps(k+1,r):
                s=[i for i,t in enumerate(a) if t]
                # Gradient column, and curl equations on its disjoint block.
                rows=[]
                for i in s:
                    for j in s:
                        if i>=j: continue
                        rows.append([a[j]*int(t==i)-a[i]*int(t==j) for t in s])
                rank=sp.Matrix(rows).rank() if rows else 0
                assert rank==len(s)-1
                d=gcd(*a); assert (k+1)%d==0
                tors.append(d)
                if a[-1]==1: assert d==1
                n+=1
            if k==4: assert sorted(d for d in tors if d>1)==[5]*r
    # Connecting class via multiplication by the common bottom.
    nc=0
    for k in range(1,7):
        for a0 in range(k+1):
            ar=k-a0
            def P(z):
                a,e0,er,eU=z; return eU*e0**a0*er**ar
            for cg,ch,s,t in product((1,2,3),repeat=4):
                z=(2,3,5,7)
                def act(z,c,b):
                    a,e0,er,eU=z
                    return (c*a,e0+b*a,er+(b-1)*a,eU+(b+2)*a)
                def D(z,c,b): return (P(act(z,c,b))-P(z))//z[0]
                gz=act(z,cg,s); ghz=act(gz,ch,t)
                assert (P(ghz)-P(z))//z[0]==D(z,cg,s)+cg*D(gz,ch,t)
                nc+=1
    return n,nc


def mulpoly(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return c


def divided_chart():
    ncheck=nsupport=ndigit=0
    for p in (2,3,5,7,11,13):
        m=p-1
        def den(d):
            q=d//m; return p**q*factorial(q)
        # B(X)=(1-(1-X)^p)/X, with integer coefficients.
        B=[(-1)**j*comb(p,j+1) for j in range(p)]
        Bn=[1]
        for n in range(1,41):
            Bn=mulpoly(Bn,B)
            c0=den(p*n)//den(n)
            assert den(p*n)%den(n)**p==0
            powcoef=den(p*n)//den(n)**p
            assert (c0-powcoef)%p==0
            for j,b in enumerate(Bn):
                assert (b*den(n+j))%den(n)==0
                c1=b*den(n+j)//den(n)
                assert (c1-(c0 if n+j==p*n else 0))%p==0
                ncheck+=1
        for q in range(1,151):
            t=q; j=0; v=0
            while t:
                t,d=divmod(t,p)
                v+=d*((p**(j+1)-1)//(p-1)); j+=1
            assert v==q+vp(factorial(q),p)
            ndigit+=1
        for d in range(2 if p==2 else 1,7):
            for u in range(1,20):
                if u%p==0: continue
                x=p**d*u
                f0=x**p; f1=1-(1-x)**p
                assert vp(f0,p)==p*d and vp(f1,p)==d+1
                for N in (1,2,4,12,24):
                    assert vp(f0**N,p)-vp(f1**N,p)==N*((p-1)*d-1)
                    nsupport+=1
    return ncheck,ndigit,nsupport


def dyadic_scaled_chart():
    ncheck=nsupport=0
    Bn=[1]
    for n in range(1,81):
        Bn=mulpoly(Bn,[2,-16])
        # e_n=z^n/n!, phi_0(z)=16z^2, phi_1(z)=2z-16z^2.
        assert (16**n*factorial(2*n)//factorial(n))%2==0
        assert (factorial(2*n)//factorial(n)**2)%2==0
        for j,b in enumerate(Bn):
            assert (b*factorial(n+j))%factorial(n)==0
            assert (b*factorial(n+j)//factorial(n))%2==0
            ncheck+=1
    for d in range(5,15):
        for u in range(1,20,2):
            z=2**(d-4)*u
            f0=16*z*z; f1=2*z-16*z*z
            assert vp(f0,2)==2*d-4 and vp(f1,2)==d-3
            for N in (1,2,4,12,24):
                assert vp(f0**N,2)-vp(f1**N,2)==N*(d-1)
                nsupport+=1
    return ncheck,nsupport


def sym(A,k):
    a,b,c,d=map(int,list(A)); M=sp.zeros(k+1)
    for j in range(k+1):
        for i in range(k-j+1):
            for l in range(j+1):
                M[i+l,j]+=comb(k-j,i)*a**(k-j-i)*c**i*comb(j,l)*b**(j-l)*d**l
    return M


def cusp_cohomology():
    U=sp.Matrix([[1,2],[0,1]]); V=sp.Matrix([[1,0],[-2,1]])
    ans=[]
    for k in (2,4,6,8,10):
        A,B=sym(U,k),sym(V,k); C=(A*B).inv(); I=sp.eye(k+1)
        X=(A-I).col_join(B-I)
        rows=[(M-I).T.nullspace() for M in (A,B,C)]
        assert all(len(r)==1 for r in rows)
        ra,rb,rc=(r[0].T for r in rows)
        z=sp.zeros(1,k+1)
        R=ra.row_join(z).col_join(z.row_join(rb)).col_join((-rc*C).row_join(-rc*C*A))
        assert R*X==sp.zeros(3,k+1) and R.rank()==3 and X.rank()==k+1
        ans.append((k,k+1,k-2))
    return ans


def squarefree_family():
    N=100000
    ok=bytearray(b'\x01')*(2*N+2)
    for p in primes_to(int((2*N+1)**.5)):
        q=p*p
        ok[q::q]=b'\x00'*((2*N+1)//q)
    xs=[n for n in range(17,N+1) if ok[n] and ok[n+1] and ok[2*n+1]]
    return len(xs),xs[-1]

if __name__=='__main__':
    print('primes, marked inertia rows:',frame_and_marks())
    print('gradient blocks, cocycle identities:',gradients())
    print('Frobenius coefficients, digit denominators, support lengths:',divided_chart())
    print('scaled dyadic coefficients, support lengths:',dyadic_scaled_chart())
    print('weight, H1 dimension, parabolic dimension:',cusp_cohomology())
    print('squarefree triples through 100000:',squarefree_family())
