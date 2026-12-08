"""Exact checks for C01 audit, local periods and two-channel descent."""
from fractions import Fraction as Q
from math import gcd,isqrt

def vp(x,p):
    x=Q(x)
    if not x:return float('inf')
    def v(n):
        n=abs(n);k=0
        while n%p==0:n//=p;k+=1
        return k
    return v(x.numerator)-v(x.denominator)

def vlog(x,p):
    x=Q(x); x/=Q(p)**vp(x,p)
    d=2 if p==2 else p-1
    return vp(x**d-1,p)-vp(d,p)-1

def factors(n):
    p=2
    while p*p<=n:
        if n%p==0:
            yield p
            while n%p==0:n//=p
        p+=1
    if n>1:yield n

def rad(n):
    r=1
    for p in factors(n):r*=p
    return r

def egcd(a,b):
    if not b:return a,1,0
    g,x,y=egcd(b,a%b);return g,y,x-a//b*y

def check():
    primes=[p for p in range(2,101) if all(p%d for d in range(2,isqrt(p)+1))]
    triples=local=dyad1=dyad2=crt=basis=0
    for a in range(1,51):
        for b in range(1,51):
            if gcd(a,b)!=1:continue
            c=a+b;u=Q(a,c);v=Q(b,c);R=rad(a*b*c);W0=Q(c,R)
            triples+=1
            for p in primes:
                k=vp(a*b*c,p);I=int(k>0)
                # logarithmic values normalized by 1/p, including the dyadic case.
                vals=(vlog(v,p)-vp(u,p),vlog(u,p)-vp(v,p),vlog(1-1/u,p))
                assert min(vals)>=vp(W0,p)
                if p!=2 and I:
                    assert min(vals)==vp(W0,p)
                if p==2:
                    dyad1+=int(k==1);dyad2+=int(k>=2)
                    assert min(vals)>=vp(W0,p)+int(k==1)
                    if k>=2:assert min(vals)==vp(W0,p)
                if not I:
                    assert min(vals)==min(vlog(u,p),vlog(v,p))
                local+=1
            for p in factors(a*b*c):
                if p==2 and vp(a*b*c,p)==1:continue
                # Frobenius approximation to the active local channel. At a bad
                # prime the logarithm can be computed on 1-t, with v_p(t)>0.
                z=Q(a,c) if a%p==0 else Q(b,c) if b%p==0 else Q(c,a)
                d=2 if p==2 else p-1
                ell=((1-z)**d-1)/(p*d)
                # (p-1)-power quotient agrees with log/p in leading valuation.
                W=(-ell/z if a%p==0 else ell/z if b%p==0 else -ell)
                ratio=W/W0
                expected=Q(R//p, c) if a%p==0 else -Q(R//p,c) if b%p==0 else Q(R//p,a)
                assert vp(ratio-expected,p)>=1
                assert vp(ratio,p)==0
                crt+=1
            qa,qb,qc=(n//rad(n) for n in (a,b,c))
            # s=qb*x, t=qa*y, qb*x=qa*y mod qc.
            # x=q_c U + z*y, z=qa/qb mod qc; if qc=1 use z=0.
            z=(qa*pow(qb,-1,qc))%qc if qc>1 else 0
            B=[(qb*qc,0),(qb*z,qa)]
            assert all(s%qb==0 and t%qa==0 and (s-t)%qc==0 for s,t in B)
            determinant=abs(B[0][0]*B[1][1]-B[0][1]*B[1][0]);assert determinant==qa*qb*qc
            M=[(-Q(t,1)/u,Q(s,1)/v) for s,t in B]
            det=abs(M[0][0]*M[1][1]-M[0][1]*M[1][0]);assert det==Q(c**3,R)
            for s,t in B:assert abs(s-t)<=max(abs(Q(t)/u),abs(Q(s)/v))
            basis+=1
            q=a*a+a*b+b*b; J=Q(256*q**3,a*a*b*b*c*c)
            assert gcd(q,a*b*c)==1 and 64*max(J.numerator,J.denominator)>=27*c**6
            assert max(J.numerator,J.denominator)<=256*c**6
    print('primitive triples:',triples,'local period/J checks:',local,'dyadic depth one:',dyad1,'deeper:',dyad2,'active residue checks:',crt,'two-channel lattice bases:',basis)
if __name__=='__main__':check()
