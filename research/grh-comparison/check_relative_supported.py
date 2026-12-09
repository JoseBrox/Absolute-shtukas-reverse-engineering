"""CP-066 exact finite algebra checks. No stack or cohomology computation.
Standard library only. Proofs of all universal claims are in the checkpoint notes.
"""
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, gcd


def vp(a,p):
    if a==0:return float('inf')
    a=Q(a);x,y=a.numerator,a.denominator; v=0
    while x%p==0:x//=p;v+=1
    while y%p==0:y//=p;v-=1
    return v

def A(a,p):
    n=a;t=a
    while n:n//=p;t+=n
    return t

# Exact rational recurrence from p delta(a_i)=c_i a_i^p. In the formal
# delta-ring with alpha^p divisible by p the c_i are rational p-units.
for p in (2,3,5,7,11):
    c=Q(p**(p-1)-1)
    for i in range(3):
        assert vp(c,p)==0
        dc=(c-c**p)/p
        # This is the polynomial substitution after the delta product rule,
        # not cancellation of p in an arbitrary torsion delta ring.
        first=p**(p-1)*sum(Q(comb(p,j))*c**j for j in range(1,p+1))
        second=dc*(p*(1+c)/c)**p
        nxt=first+second-1+p**(p-1)
        assert nxt==p**(p-1)*(1+c)**p*c**(1-p)-1
        assert vp(nxt,p)==0
        c=nxt
print('delta recurrence identities: 15')

cases=0
for p in (2,3,5,7):
    for N in range(2,26):
        for k in range(1,N):
            for e in range(5):
                a=p**e-1;m=N*a+k
                den=(p-1)*sum(p**i+(p**i-1)//(p-1) for i in range(e))
                assert den==A(a,p)==A(m//N,p)
                B,R,s=1,1,0
                for i in range(e):
                    # exact degree and the cumulative p factors in
                    # X^k * product(delta^l Y)^(p-1) on the source
                    B+=1;R=p**(i+1);s=(N-k)*(p**(i+1)-1)
                assert k*R+s==m and B==e+1
                cases+=1
print('all-contraction separator exponent cases:',cases)

# Truncated characteristic-p polynomials over R=F_p[t]/t^e,
# to test the explicit semilinear factorization f(g(z))=z^(p^r).
# Each R element encoded in base p digits; no field approximation.
def ring(p,e,N):
    def digits(a):return [(a//p**i)%p for i in range(e)]
    def pack(a):return sum((a[i]%p)*p**i for i in range(e))
    def plus(a,b):return pack([x+y for x,y in zip(digits(a),digits(b))])
    def times(a,b):
        aa,bb=digits(a),digits(b)
        return pack([sum(aa[j]*bb[i-j] for j in range(i+1)) for i in range(e)])
    def power(a,n):
        r=1
        while n:
            if n&1:r=times(r,a)
            n//=2
            if n:a=times(a,a)
        return r
    def padd(a,b):return [plus(x,y) for x,y in zip(a,b)]
    def pmul(a,b):
        out=[0]*N
        for i,x in enumerate(a):
            if not x:continue
            for j,y in enumerate(b[:N-i]):
                if y:out[i+j]=plus(out[i+j],times(x,y))
        return out
    def compose(a,b):
        out=[0]*N
        for c in reversed(a):
            out=pmul(out,b);out[0]=plus(out[0],c)
        return out
    def pwr(a,r):return [power(x,p**r) for x in a]
    def pinv(a):
        # inverse of a formal change of coordinate, a_1 a unit.
        inv=next(j for j in range(p**e) if times(a[1],j)==1)
        b=[0]*N;b[1]=inv
        for i in range(2,N):
            ci=compose(a,b)[i]
            b[i]=times(inv,power_minus(ci))
        return b
    def power_minus(x):return pack([-j for j in digits(x)])
    return power,compose,pwr,pinv

cases=0
for p in (2,3):
    for e in (1,2,3,4,5):
        N=24
        power,compose,pwr,pinv=ring(p,e,N)
        for s in (1,2):
            if p**s>=N:continue
            for pattern in range(3):
                # Leading unit at p^s in the reduction; nilpotent lower
                # coefficients permitted, only p-multiple exponents.
                a=[0]*N
                for j in range(1,N):
                    if j%p:continue
                    if j%(p**s)==0:
                        a[j]=((j+pattern)%p)+ (p if e>1 else 0)
                    elif e>1:a[j]=p*((j+pattern)%(p**(e-1)))
                a[p**s]=1+(p if e>1 else 0)
                r=s
                while p**r<e:r+=1
                h=[0]*N
                for j in range(1,(N-1)//p**s+1):h[j]=power(a[j*p**s],p**(r-s))
                b0=pinv(h);z=[0]*N
                if p**(r-s)<N:z[p**(r-s)]=1
                b=compose(b0,z)
                target=[0]*N
                if p**r<N:target[p**r]=1
                assert compose(pwr(a,r),b)==target
                cases+=1
print('semilinear thick-chart cases:',cases)

# Exact leakage for the marked rank-three symmetric coefficient.
checks=0
for p in (2,3,5,7,11):
    for s,k in product((1,2,3),range(1,21)):
        for j in range(1,k+1):
            best=10**9
            for b in range(j):
                bound=s+vp(j-b,p)
                local=10**9
                for a in range(j-b,k-b+1):
                    for i in range(a+b-j+1,a+1):
                        v=vp(comb(a,i),p)+s*i
                        assert v>=bound
                        local=min(local,v);checks+=1
                assert local==bound
                best=min(best,local)
            assert best==s
print('marked symmetric filtration crossing coefficients:',checks)

# Exact Tate unit/valuation matrix; independent modular nome iteration.
def split(a,p):
    a=Q(a);d=vp(a,p);return d,a/(Q(p)**d)
def modq(a,p,N):
    a=Q(a);return a.numerator*pow(a.denominator,-1,p**N)%p**N

def principal_log(z,p,N):
    m=p**N; assert z%p==0 and (p!=2 or z%4==0)
    ans=0
    for j in range(1,2*N+2):
        e=vp(j,p);q=p**e;num=pow(z,j,m*q)
        assert num%q==0
        ans+=(1 if j%2 else -1)*(num//q)*pow(j//q,-1,m)
    return ans%m

def log_unit(u,p,N):
    m=p**N;u=modq(u,p,N)
    if p==2:return principal_log((u if u%4==1 else -u)-1,p,N)
    return principal_log(pow(u,p-1,m)-1,p,N)*pow(p-1,-1,m)%m

def nome(p,lam,N):
    d,u=split(Q(lam)/16,p); assert d>0
    m=p**N;u=modq(u,p,N);z=u
    def f(t):
        v=1
        for j in range(1,(N//d+2)//2+2):
            if (2*j-1)*d>=N:break
            v=v*(1+pow(t,2*j,m))*pow(1+pow(t,2*j-1,m),-1,m)%m
        return v
    for _ in range(N+2):
        v=u*pow(f(p**d*z%m),-8,m)%m
        if v==z:return d,z
        z=v
    raise AssertionError('nome inversion did not stabilize')
marks=((2,Q(96,215)),(3,Q(96,215)),(5,Q(215,96)),(7,Q(119,215)),(17,Q(119,215)),(43,Q(215,96)))
for p,x in marks:
    d0,t0=nome(p,x**p,8);d1,t1=nome(p,1-(1-x)**p,8)
    e=2 if p==2 else 1
    assert log_unit(t0,p,8)%p**e==0 and log_unit(t1,p,8)%p**e==0
    l0,l1=log_unit(t0,p,8)//p**e,log_unit(t1,p,8)//p**e
    a=min(vp(d0,p),vp(d1,p),vp(l0,p),vp(l1,p));b=vp(d0*l1-d1*l0,p)-a
    assert (a,b)==((0,1) if p==2 else (0,0))
    if p==2:assert t0%4==t1%4==1 and l1%2==1
    print('half-nome Smith exponents',p,(a,b),'Tate-square exponents',(a+int(p==2),b+int(p==2)))

# Exact Euler totient grouping bound for transfer exponents.
def phi(n):return sum(gcd(j,n)==1 for j in range(1,n+1))
PHI={n:phi(n) for n in range(1,4097)}
cases=0
for w in range(1,128,2):
    ds=[d for d in range(1,w+1) if w%d==0]
    for s in range(6):
        u=(2**s)*w
        divs=sorted(2**j*d for d in ds for j in range(s+1))
        for Y in range(1,u+1,max(1,u//37)):
            direct=sum(PHI[m] for m in divs if m<=Y)
            grouped=sum(PHI[d]*2**min(s,(Y//d).bit_length()-1) for d in ds if d<=Y)
            assert direct==grouped<=Y*len(ds)
            cases+=1
print('totient divisor grouping cases:',cases)
