"""Independent exact checks for CB72--83 and the CP-064 refinements.
No external packages; does not execute the prior local Galois/period scripts.
"""
from itertools import product
from math import gcd
U=(-1,2,3,5,7,17,43)
P=(2,3,5,7,17,43,0)
lam,mu=1290,25585

def rank(xs):
    piv={}
    for x in xs:
        while x:
            j=x.bit_length()-1
            if j in piv: x^=piv[j]
            else: piv[j]=x; break
    return len(piv)

def span(xs):
    s={0}
    for x in xs:s|={x^y for y in s}
    return s

def mask(a):
    t=int(a<0); a=abs(a)
    for j,p in enumerate(U[1:],1):
        while a%p==0: a//=p; t^=1<<j
    assert a==1
    return t

def vp(a,p):
    v=0
    while a%p==0:a//=p;v+=1
    return v,a

def leg(a,p):return int(pow(a%p,(p-1)//2,p)==p-1)
def hilbert(a,b,p):
    if p==0:return int(a<0 and b<0)
    u,a=vp(a,p);v,b=vp(b,p)
    if p==2:return (((a-1)//2)*((b-1)//2)+u*((b*b-1)//8)+v*((a*a-1)//8))%2
    return (u*v*((p-1)//2)+v*leg(a,p)+u*leg(b,p))%2

def bits(a,b):
    x=sum(hilbert(a,b,p)<<i for i,p in enumerate(P));assert x.bit_count()%2==0
    return x

def col(a,j):
    if j%2:return 0
    t=bits(-1,a)<<(7*j)
    if j>0:t^=bits(lam,a)<<(7*(j-1))
    if j<4:t^=bits(mu,a)<<(7*(j+1))
    return t
B=[col(a,j) for j in range(5) for a in U]
assert rank(B)==20
assert B[4*7+1]==B[4*7+3]
S=[bits(mu,a)*((1<<14)+(1<<21)) for a in U]+[bits(lam,a)*((1<<7)+(1<<14)) for a in U]
assert rank(B+S)==23
# Membership in the first Bockstein image by a rank test.
def lin(xs,x):
    t=0
    for i,v in enumerate(xs):
        if x>>i&1:t^=v
    return t

def l5(d):return (d>>1).bit_count()%2

def l17(d):return (d&((1<<2)|(1<<3)|(1<<4))).bit_count()%2
I3=[];I4local=[];I4=[]
for d,e in product(range(128),repeat=2):
    x=d|(e<<7)
    good=(l5(d^e)==0 and l17(d)==0 and ((e>>4)^(e>>5))&1==0)
    assert (rank(B+[lin(S,x)])==20)==good
    if good:
        I3.append(x)
        if l17(e)==0:
            I4local.append(x)
            if ((d>>1)^(d>>5)^(d>>6))&1==0:I4.append(x)
assert [len(x) for x in (I3,I4local,I4)]==[2048,1024,512]

def pair(a,b):return mask(a)|(mask(b)<<7)
T=[pair(-1,1),pair(1,-1),pair(mu,1),pair(1,lam),pair(lam,mu)]
N=[pair(1,-1190),pair(-34,1),pair(1,-714),pair(-510,1)]
assert rank(T)==5 and span(T+N)==set(I4)
D=span([mask(-1),mask(2),mask(lam),mask(mu)])
assert len(D)==16
exc={x for x in I4 if x&127 in D and x>>7 in D}
assert exc==span(T+[N[2]])==span(T+[pair(lam,1)])
assert len(exc)==64
# Two independent actual normalized marked digits on the level-32 residual.
def marked(x):
    d,e=x&127,x>>7
    return (((d>>4)^(d>>5))&1,((d^e)>>1^(d^e)>>2)&1)
assert {marked(x) for x in I4}==set(product(range(2),repeat=2))
assert all(marked(x)==(0,0) for x in T)
# E[2] point counts and actual exceptional prime for weight-four Wronskian.
for p,n in [(11,8),(31,32),(13,16)]:
    a=96*pow(215,-1,p)%p
    count=1+sum(sum(y*y%p==x*(x-1)*(x-a)%p for y in range(p)) for x in range(p))
    assert count==n,(p,count,n)
# f=2(P4 Q4'-Q4 P4'), g=f(1-x).
from fractions import Fraction as Q
from math import comb

def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c

def add(a,b):return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))]
def deriv(a):return [i*x for i,x in enumerate(a) if i]
f=[-2,4,-12,10,1];g=[1,-14,24,-14,1]
# Directly derive P4,Q4 from theta/Eisenstein expansions is not needed for this identity check.
p=[1,Q(-3,2),Q(-3,2),1];q=[0,-1,1,-1]
assert add(mul(p,deriv(q)),[-x for x in mul(q,deriv(p))])==[Q(x,2) for x in f]+[0]
assert [sum(f[j]*comb(j,i)*(-1)**i for j in range(i,5)) for i in range(5)]==g
assert add(mul([-161,282,-216,16],f),mul([-79,102,-168,-16],g))==[243]+[0]*7

def form(coeff,a,c):return sum(x*a**i*c**(4-i) for i,x in enumerate(coeff))
count=0
for c in range(2,151):
    for a in range(1,c):
        if gcd(a,c)!=1:continue
        F,G=form(f,a,c),form(g,a,c)
        assert gcd(F,G)==(27 if a*(c-a)*c%3 else 1)
        assert 2*max(abs(F),abs(G))>=c**4
        count+=1
# Verify the sharper coefficient-wise logarithmic denominator bound by compositions.
def compositions(n,k):
    if k==0:
        if n==0:yield ()
    elif k==1:
        if n>=1:yield (n,)
    else:
        for v in range(1,n-k+2):
            for w in compositions(n-v,k-1):yield (v,)+w
cases=0
for p in (2,3,5,7,11):
    for r in range(1,10):
        for j in range(r+1):
            eps=0 if j==r else min(r//p,j//(p-1))
            for i in range(j,r+1):
                for n in range(i-j,i+1):
                    for d in compositions(n,i-j):
                        assert sum(vp(v,p)[0] for v in d)<=eps
                        cases+=1
print('CB72 first Bockstein rank 20; CB73 augmented rank 23; all 16384 odd residuals checked.')
print('Residual dimensions 11,10,9; exceptional division-field subspace dimension 6, torsion dimension 5.')
print('Marked digits have rank 2 on I4, zero on torsion; point counts checked.')
print(f'Weight-four Wronskian Bezout identity, gcd and real lower bound checked on {count} coprime pairs.')
print(f'Coefficient-wise logarithmic denominator bound checked on {cases} compositions.')
# Generalized AP128: exact target coefficient and p-divisibility exponents.
def A(p,a):
    n=a;t=a
    while n:n//=p;t+=n
    return t
cases=0
for p in (2,3,5,7,11):
    for N in range(p,3*p+1):
        for k in range(1,N//p+1):
            for e in range(4):
                a=p**e-1; m=N*a+k
                den=sum((p-1)*(p**i+(p**i-1)//(p-1)) for i in range(e))
                assert den==A(p,m//N)
                B,R,s=1,1,0
                b,r,t=p-1,p,N-p*k
                for i in range(e):
                    assert B>=i+1 and r>b>=1
                    B+=(p-1)*b; R+=(p-1)*r; s+=(p-1)*t
                    b,r,t=p*b-1,p*r,p*t
                assert R==1+p*a and B>=e+1
                assert k*R+s==m
                cases+=1
print(f'Generalized divided-power separator: {cases} exact exponent checks.')
