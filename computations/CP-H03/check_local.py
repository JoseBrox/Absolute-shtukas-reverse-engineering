#!/usr/bin/env python3
"""CP-H03 supplementary exact symbolic, q-series, pole and FW checks."""
from math import gcd
from fractions import Fraction
import sympy as s

def val(n,p):
    assert n
    j=0
    while n%p==0:n//=p;j+=1
    return j

def check_fw():
    a,b=-3125,16;c=a+b;a2=(b-a-1)//4;a4=-a*b//16
    b2=1+4*a2;b4=2*a4;c4=b2*b2-24*b4;c6=-b2**3+36*b2*b4
    D=c4**3-c6*c6;assert D==1728*(a*b*c)**2//256
    p=5;n=val(D,p);assert n==10 and c4%5 and c6%5
    assert (a4%p)==0 # actual multiplicative node (0,0)
    print('depth-divisible control',a,b,c,'minimal',(1,a2,0,a4,0),'p,depth',p,n,'c4,c6',c4,c6)
    residues=[]
    for m in range(5):
        Z=c6-(12*m-b2)*c4
        thick=(-Z*pow(12*c6,-1,p))%p
        reduced=(n*thick)%p
        assert (thick==0)==(m==0) and reduced==0
        residues.append((m,Z%p,thick,reduced))
    print('m,Z mod p,thick residue,reduced residue',residues)
    ds=[]
    for j in range(p):
        Z=c6-(12*(p*j)-b2)*c4
        assert Z%p==0
        delta=((Z-pow(Z,p,p*p))//p)%p
        assert delta==Z//p%p
        ds.append(delta)
    assert len(set(ds))==p
    print('admissible lifts m=5j: delta_p(Z) mod5',ds)

def check_symbolic():
    x,t,M,r=s.symbols('x t M r');F=x*(x-1)*(x-t)
    A=-1/(2*(t-1));B=1/(2*t*(t-1));R=(x-x*x)/(t*(t-1))
    assert s.cancel((A+B*x)*F+s.diff(R,x)*F-R*s.diff(F,x)/2+s.diff(F,t)/2)==0
    Mr=(r-1)*t/(t-r)
    assert s.cancel(-(t+Mr)/(t*(t-1))+1/(t-r))==0
    rr=t*(M+1)/(M+t)
    assert s.cancel((rr-1)*t/(t-rr)-M)==0
    tau,bart,z,barz=s.symbols('tau bart z barz');F1=(tau-bart)*z-1;F2=(bart-tau)*barz-1
    expr=(s.diff(s.log(F1),tau,bart)+s.diff(s.log(F2),tau,bart))/2
    assert s.cancel(expr-(z*z/F1**2+barz*barz/F2**2)/2)==0
    print('Legendre GM, pole substitution and actual Levi identities verified; SymPy',s.__version__)

def check_q(M=64):
    S={k:[0]*M for k in (1,3,5)}
    for k in S:
        for d in range(1,M):
            for i in range(d,M,d):S[k][i]+=d**k
    E2=[1]+[-24*x for x in S[1][1:]];E4=[1]+[240*x for x in S[3][1:]];E6=[1]+[-504*x for x in S[5][1:]]
    def mul(A,B):return [sum(A[j]*B[i-j] for j in range(i+1)) for i in range(M)]
    def sub(A,B):return [a-b for a,b in zip(A,B)]
    def scale(A,k):return [a*k for a in A]
    def d(A):return [i*a for i,a in enumerate(A)]
    assert scale(d(E2),12)==sub(mul(E2,E2),E4)
    assert scale(d(E4),3)==sub(mul(E2,E4),E6)
    assert scale(d(E6),2)==sub(mul(E2,E6),mul(E4,E4))
    C6=scale(E6,-1);Disc=sub(mul(mul(E4,E4),E4),mul(C6,C6))
    assert sub(scale(mul(E4,d(C6)),2),scale(mul(C6,d(E4)),3))==Disc
    assert d(Disc)==mul(E2,Disc)
    assert all((5*a+7*b)%12==0 for a,b in zip(S[3],S[5]))
    assert sub([1]+[0]*(M-1),E2)==scale(S[1],24)
    print('Tate invariants and Ramanujan connection identities exact mod q^'+str(M))

def check_poles(H=160):
    count=0
    for h in range(2,H+1):
        for L in range(1,h):
            R=h-L
            if gcd(L,R)!=1:continue
            for u in range(1,h):
                A=L*(h-u);B=-R*u;C=h*(L-u)
                g=gcd(A,B);gg=gcd(h,u)*gcd(L,u)*gcd(R,h-u)
                assert A+B==C and g==gg and abs(L*C-h*A)==L*R*h
                count+=1
    print('exact primitive pole gcd/intersection checks',count)
    cases=[(1,512,Fraction(1,9)),(243,1805,Fraction(33,128)),(625,2048,Fraction(25,81)),(1,3887,Fraction(25,324)),(23,2025,Fraction(23,128)),(11,3125,Fraction(11,56)),(1,80,Fraction(7,27)),(1024,1377,Fraction(88,343))]
    for L,R,f in cases:
        h=L+R;u=f*h;assert u.denominator==1;u=int(u)
        A=L*(h-u);B=-R*u;C=h*(L-u);g=gcd(A,B)
        print('pole',L,R,h,'u',u,'g',g,'r',Fraction(A,C),'intersection',L*R*h//g,'pole height numerator',max(abs(A),abs(B),abs(C))//g)

if __name__=='__main__':
    check_fw();check_symbolic();check_q();check_poles()
