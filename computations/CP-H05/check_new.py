#!/usr/bin/env python3
"""CP-H05 exact arithmetic/symbolic checks; uses pinned CP-H04 cert_scan.py."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys
import sympy as sp
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'CP-H04'))
from cert_scan import eff, intervals, S, I, PI

def prime_factors(n):
    p=2
    while p*p<=n:
        if n%p==0:
            yield p
            while n%p==0:n//=p
        p+=1
    if n>1:yield n

def signed(L,R):
    H=L+R
    if L%2==0:a,b=R,L
    elif R%2==0:a,b=L,R
    else:a,b=-L,H
    if a%4!=3:a,b=-a,-b
    return a,b,a+b

def invariants(a1,a2,a3,a4,a6):
    b2=a1*a1+4*a2;b4=a1*a3+2*a4;b6=a3*a3+4*a6
    b8=a1*a1*a6+4*a2*a6-a1*a3*a4+a2*a3*a3-a4*a4
    c4=b2*b2-24*b4;c6=-b2**3+36*b2*b4-216*b6
    Delta=-b2*b2*b8-8*b4**3-27*b6**2+9*b2*b4*b6
    assert c4**3-c6*c6==1728*Delta
    return c4,c6,Delta

def min_crt(a2,a4,a6,A,B,rt,ut,N):
    # actual target minimal-frame node congruences, verified independently
    R=0;mod=1
    for p in prime_factors(N):
        if p==2:X=Y=0
        else:
            rawnode=A%p if B%p==0 else 0
            assert B%p==0 or (A*A-4*B)%p==0
            X=(rawnode-rt)*pow(ut*ut,-1,p)%p
            Y=-X*pow(2,-1,p)%p
        assert (Y*Y+X*Y-X**3-a2*X*X-a4*X-a6)%p==0
        assert (Y-3*X*X-2*a2*X-a4)%p==0 and (2*Y+X)%p==0
        R+=mod*(((-X-R)*pow(mod,-1,p))%p);mod*=p
    assert mod==N
    return ut*ut*R-rt,ut*ut*N

def closest(alpha,r,M):
    # interval minimization certified by strict half-step inequality
    mid=F(alpha.lo+alpha.hi,2*S)
    j=round((-mid-r)/M);m=r+M*j;d=(alpha+m).abs()
    assert 2*d.hi < M*S
    return m,d

def overlap(a,b):return max(a.lo,b.lo)<=min(a.hi,b.hi)

def check_isogeny_scan(path):
    counts={'colliding same':0,'colliding complement':0,'noncolliding same':0,'noncolliding parity jump':0,'noncolliding jump to >1':0}
    records=[]
    for i,line in enumerate(Path(path).read_text().splitlines()[3:-2]):
        row=line.split();L,R,H=map(int,row[:3]);u0=F(row[3])*H;assert u0.denominator==1
        u0=u0.numerator;a,b,c=signed(L,R);k=(abs(b)&-abs(b)).bit_length()-1
        assert k>=4 and a%4==3
        e3,e2,e1=sorted((0,a,-b));u=u0 if e2-e3==L else H-u0
        ff,scale=intervals(L,R);f=ff if e2-e3==L else 1-ff
        alpha=e3+H*f; m=-u-e3;M=eff(L)*eff(R)*eff(H);N=M//4
        d=(alpha+m).abs();assert 2*d.hi<M*S and m%(8 if k>4 else 4)==0
        source=scale*d/H;assert source.hi<S
        vals=[]
        for r in (0,-b,a):
            A=3*r+b-a;B=3*r*r+2*(b-a)*r-a*b
            if r==a:
                ut=4;rt=0;assert A==2*a+b and B==a*(a+b)
                assert (-2*A-4)%16==0 and b*b%256==0
                a2=(-2*A-4)//16;a4=b*b//256;a6=0
            else:
                ut=2;rt=A;assert A%4==1 and B%16==0
                a2=(A-1)//4;a4=-B//4;a6=-A*B//16
            C4,C6,Delta=invariants(1,a2,0,a4,a6)
            assert C4*ut**4==16*(A*A+12*B)
            assert Delta*ut**12==256*B*(A*A-4*B)**2
            assert C4%2 and gcd(C4,Delta)==1 or C4%2 and gcd(C4,N)==1
            # discriminant support exactly N; factoring Delta through known factors
            rem=abs(Delta)
            for p in prime_factors(N):
                assert rem%p==0 and C4%p
                while rem%p==0:rem//=p
            assert rem==1
            Rm,Mt=min_crt(a2,a4,a6,A,B,rt,ut,N)
            al1=2*alpha+A-2*r; mt=2*m-A+2*r
            actual,dist=closest(al1,Rm,Mt)
            target=scale*dist/(2*H)
            if r!=a:
                assert Mt==M and (mt-Rm)%Mt==0
                if 4*d.hi<M*S:
                    assert actual==mt and overlap(dist,2*d)
                    counts['colliding same']+=1
                else:
                    assert 4*d.lo>M*S and overlap(dist,M-2*d)
                    counts['colliding complement']+=1
            else:
                assert Mt==4*M
                eligible=m%(16 if k>4 else 8)==0
                assert eligible==((mt-Rm)%Mt==0)
                if eligible:
                    assert actual==mt and overlap(dist,2*d)
                    counts['noncolliding same']+=1
                else:
                    assert (mt+2*M-Rm)%Mt==0 and overlap(dist,2*(M-d))
                    counts['noncolliding parity jump']+=1
                    if target.lo>S:counts['noncolliding jump to >1']+=1
                    assert target.lo>S or target.hi<S
            vals.append((r, target.report(),(1,a2,0,a4,a6)))
        if i==0 or (vals[-1][1]!=source.report() and len(records)<5):records.append((L,R,H,m,source.report(),vals))
    print('three isogenies of all 267 subunit minima:',counts)
    for row in records:print('actual isogeny test',row)

def check_grid(path):
    n=secondary_double=0;selected=[]
    for line in Path(path).read_text().splitlines():
        if line.startswith('#'):continue
        L,R,H,j,D,dl,dr,dh=map(int,line.split());u=dh*j;M=dl*dr*dh
        K=L*L-6*L*H+H*H;J=4*u-H-L
        assert (J*J-K)%(dl*dh)==0 and (J*J+K)%dr==0 and J!=0
        J2=L*H+3*u*u-2*L*u-2*H*u
        assert J2%(2*M)==0
        secondary_double+=J2%(2*M*M)==0
        if (L,R,H) in [(1,512,513),(80000,453871,533871)]:
            f,scale=intervals(L,R);d=scale*(f-F(u,H)).abs()
            gamma=F(abs(J2),2*H*H)*scale*scale
            selected.append((L,R,H,u,M,J2//2,J2//(2*M),d.report(),gamma.report()))
        n+=1
    print('CM invariant and secondary conductor congruences',n,'double-conductor secondary lifts',secondary_double)
    for row in selected:print('actual secondary tensor',row)
    assert pow(2,10,121)!=1 and len({pow(2,k,121) for k in range(110)})==110
    # fixed shadow 3/11 on L=3^n,R=2^m; nonempty congruence classes modulo 121
    sols=[m for m in range(110) if (pow(2,m,121)+3)%121==0]
    assert len(sols)==1
    print('Q=11 fixed shadow example: m mod110',sols[0],'n mod110 1')

def check_symbolic():
    x,t=sp.symbols('x t');F0=x*(x-1)*(x-t)
    a=-1/(2*(t-1));b=1/(2*(t-1));R=(x-x*x)/(t-1)
    assert sp.cancel((a+b*x)*F0+sp.diff(R,x)*F0-R*sp.diff(F0,x)/2+x*sp.diff(F0,t)/2)==0
    s=sp.symbols('s');C=sp.Rational(1,2)+(s-t)**2/(2*t*(1-t));J2=t+3*s*s-2*t*s-2*s
    assert sp.cancel(C-s*(1-s)/(t*(1-t))-J2/(2*t*(1-t)))==0
    L,u,H=sp.symbols('L u H');J=L*H+3*u*u-2*L*u-2*H*u
    assert sp.expand(J.subs({L:H-L,u:H-u},simultaneous=True)-J)==0
    rt=sp.sqrt(2)-1;t0=rt**2;f0=(1+t0)/4
    assert sp.simplify((1-rt)**2/(1+rt)**2-t0)==0
    assert sp.simplify((2*(1-f0)-(1-t0))/(1+rt)**2-f0)==0
    print('second GM column, second fundamental form, reflection and CM Landen identities verified')
    # AKS38 actual algebraic geometric-series commutator identity for every basis monomial.
    a,b,V=sp.symbols('a b V');count=0
    for M in (5,25):
        G=sum((b*V)**k for k in range(M));f=V**M-a
        assert sp.expand((1-b*V)*G-(1-b**M*a-b**M*f))==0
        for i in range(M):
            original=V**(i+1)*G
            reduced=sum(b**k*(V**(i+1+k) if i+1+k<M else a*V**(i+1+k-M)) for k in range(M))
            corr=f*sum(b**k*V**(i+1+k-M) for k in range(M-i-1,M))
            assert sp.expand(original-reduced-corr)==0;count+=1
    print('AKS38 derivative geometric-series identities',count)
    for n in (1,2):
        M=5**n;table=[]
        for v,g in [(1,0),(5,1),(2,0)]:
            def ceil(q):return -((-q.numerator)//q.denominator)
            ht=max(0,n-g,ceil(F(2*n-g)-F(v,M)))
            he=min(v,max(n,ceil(F(2*n)-F(v,M))))
            hh=max(0,n-g,ceil(F(2*n-g+v)-F(v,M)))
            table.append((v,g,ht,he,hh))
        print('p=5 M',M,'(v,g,tangent,exceptional,horizontal monomial section)',table)

if __name__=='__main__':
    root=Path(__file__).resolve().parents[1]/'CP-H04'
    check_symbolic();check_grid(root/'candidates1048576.txt');check_isogeny_scan(root/'certificate-output.txt')
